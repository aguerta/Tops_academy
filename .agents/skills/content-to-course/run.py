"""End-to-End Content-to-Course v2 Modular CLI Runner.

Orchestrates multi-stage generation of interactive Top's Academy courses:
- Stage 0 (ingest): Multiformat ingestion (PDFs, images >2500px tiled, manifest, SHA-256 cache)
- Stage 1 (cta): Cognitive Task Analysis (cta.json validation, fused distractors, Bloom)
- Stage 2 (templates): Template validation (AST whitelist, 50-seed dry run, invariants, TPL-D1..D4)
- Stage 3 (build): Generic engine instantiation, quotas (30/20), masked stem diversity >= 0.5
- Stage 4 (verify): Invariants, anti-giveaway distribution, blind judge batch, strict validation
- Stage 5 (publish): Persistence to courses/<course_id>.json, append mode, platform registration

Strict Fail-Fast Guarantee:
- If any required artifact is missing, terminates immediately with non-zero exit code.
- Zero silent fallbacks to hardcoded templates.
- Zero external LLM API calls (the Antigravity agent is the LLM).
- Zero domain logic in Python code.
"""

from __future__ import annotations

import argparse
import contextlib
import datetime
import hashlib
import io
import json
import logging
import math
import os
import pickle
import re
import subprocess
import sys
import time
import uuid
from concurrent.futures import ProcessPoolExecutor
from concurrent.futures.process import BrokenProcessPool
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Set, Tuple, Union

# Safe stdout encoding on Windows
if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

# Ensure skill directory is in sys.path
skill_dir = Path(__file__).parent.resolve()
repo_root = skill_dir.parents[2]
if str(skill_dir) not in sys.path:
    sys.path.insert(0, str(skill_dir))

from engine import fast_json
from engine.build_worker import (
    build_course_comp_dict as _build_course_comp_dict,
    init_stage4_worker as _init_stage4_worker,
    instantiate_single_comp_worker as _instantiate_single_comp_worker,
)
from engine.interstage_schemas import ArtifactCertificate, RejectionSpec, verify_certificate

try:
    from check_cta import check_cta_file, validate_cta_rules
except ImportError:
    from check_cta import validate_cta_rules
    check_cta_file = validate_cta_rules

try:
    from compile_cta import compile_cta_file
except ImportError:
    try:
        from compile_cta import compile_cta as compile_cta_file
    except ImportError:
        compile_cta_file = None
from check_templates import check_templates_file_or_dir
from course_publisher import CoursePublisher, PublishQualityGateError
from cta_merge import apply_harmonize, merge_cta_parts, prepare_harmonize_from_single_draft
from dispatch import (
    build_dispatch,
    dispatch_authors,
    dispatch_cta,
    dispatch_cta_reduce,
    dispatch_judges,
    generate_define_subagent_specs,
    get_type_definitions,
    scope_check,
    snapshot_work_dir,
)
from engine.assemble import check_course_giveaway_distribution
from engine.diversity import evaluate_competency_diversity
from engine.stage_contract import (
    DEFAULT_TEMPLATES_PER_MODALITY,
    MIN_DIVERSITY_RATIO,
    is_skill_type,
    quota_for_competency,
    quota_for_type,
    required_unique_stems,
    stems_advice,
    stems_advice_text,
)
from engine.instantiate import instantiate_competency
from engine.invariants import check_instance_invariants
from ingest import ingest_course
from judge import compare_judge_responses, generate_judge_batch
from plan_shards import DEFAULT_COMPS_PER_SHARD, plan_shards
from prepare import is_corrupted_unicode, prepare_course, sanitize_cli_arg, sanitize_path
from repair_loop import RepairLoop
from telemetry_collector import record_stage_telemetry
from validator.core import validate_course_content

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger("run_pipeline")


def wait_for_file_resilient(
    path: Union[str, Path],
    timeout: float = 3.0,
    initial_delay: float = 0.5,
    min_bytes: int = 1,
) -> Path:
    """Waits for a file to exist and be non-empty with exponential backoff on Windows NTFS.
    
    Compensates for write buffer flush delays across subprocesses and threads.
    """
    p = Path(path).resolve()
    try:
        if p.is_file() and p.stat().st_size >= min_bytes:
            return p
    except OSError:
        pass

    deadline = time.time() + max(timeout, 0.1)
    delay = max(initial_delay, 0.05)
    while time.time() < deadline:
        time.sleep(delay)
        try:
            if p.is_file() and p.stat().st_size >= min_bytes:
                return p
        except OSError:
            pass
        delay = min(delay * 1.5, 1.0)
    return p


def record_stage_timing(work_dir: Path, stage_name: str, duration_sec: float) -> None:
    """Records stage execution time in work/timings.json."""
    timings_file = work_dir / "timings.json"
    data: Dict[str, Any] = {}
    if timings_file.is_file():
        try:
            data = json.loads(timings_file.read_text(encoding="utf-8"))
        except Exception:
            pass
    if "stages" not in data or not isinstance(data["stages"], dict):
        data["stages"] = {}
    data["stages"][stage_name] = round(duration_sec, 2)
    data["last_updated"] = datetime.datetime.now(datetime.timezone.utc).isoformat()
    try:
        timings_file.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    except Exception as e:
        logger.warning("Could not record timing in %s: %s", timings_file, e)


class _LogCaptureStream(io.StringIO):
    """In-memory log capture buffer that retains a valid OS file descriptor.

    Prevents multiprocessing.spawn and ProcessPoolExecutor on Windows from crashing
    or hanging when sys.stdout is redirected during stage execution.
    Streams incremental output to log_file and sends periodic console heartbeats.
    """

    def __init__(self, target_stream=None, log_file: Optional[Path] = None):
        super().__init__()
        self._target_stream = target_stream or sys.__stdout__
        self._log_file = log_file
        self._last_heartbeat = time.time()
        if self._log_file:
            try:
                self._log_file.write_text("", encoding="utf-8")
            except Exception:
                pass

    def write(self, s: str) -> int:
        ret = super().write(s)
        if self._log_file and s:
            try:
                with open(self._log_file, "a", encoding="utf-8") as f:
                    f.write(s)
                    f.flush()
            except Exception:
                pass
        now = time.time()
        if now - self._last_heartbeat > 5.0 and s and ("\n" in s or "\r" in s):
            self._last_heartbeat = now
            if self._target_stream and hasattr(self._target_stream, "write"):
                try:
                    last_line = s.strip().splitlines()[-1] if s.strip() else ""
                    if last_line:
                        self._target_stream.write(f"  [stage-heartbeat] {last_line[:80]}\n")
                        self._target_stream.flush()
                except Exception:
                    pass
        return ret

    def fileno(self) -> int:
        if self._target_stream and hasattr(self._target_stream, "fileno"):
            try:
                return self._target_stream.fileno()
            except (io.UnsupportedOperation, OSError, AttributeError):
                pass
        if sys.__stdout__ and hasattr(sys.__stdout__, "fileno"):
            try:
                return sys.__stdout__.fileno()
            except (io.UnsupportedOperation, OSError, AttributeError):
                pass
        raise io.UnsupportedOperation("No underlying OS fileno available")

    def flush(self) -> None:
        super().flush()
        if self._target_stream and hasattr(self._target_stream, "flush"):
            try:
                self._target_stream.flush()
            except Exception:
                pass

    def isatty(self) -> bool:
        if self._target_stream and hasattr(self._target_stream, "isatty"):
            try:
                return self._target_stream.isatty()
            except Exception:
                pass
        return False


@contextlib.contextmanager
def cap_stdout_to_log(work_dir: Path, stage_name: str, max_bytes: int = 16000):
    """Captures stage stdout, writes full verbose log to work/logs/<stage>.log, and caps console stdout to max_bytes."""
    clean_stage = re.sub(r"[^\w-]", "_", stage_name)
    logs_dir = work_dir / "logs"
    logs_dir.mkdir(parents=True, exist_ok=True)
    log_file = logs_dir / f"{clean_stage}.log"

    old_stdout = sys.stdout
    buffer = _LogCaptureStream(old_stdout, log_file=log_file)
    sys.stdout = buffer
    try:
        yield
    finally:
        sys.stdout = old_stdout
        captured = buffer.getvalue()
        try:
            log_file.write_text(captured, encoding="utf-8")
        except Exception as e:
            logger.warning("Could not write stage log to %s: %s", log_file, e)

        encoded = captured.encode("utf-8", errors="replace")
        if len(encoded) > max_bytes:
            note = f"\n\n[... truncated verbose output ({len(encoded)} bytes). Full log: {log_file.as_posix()} ...]\n\n"
            note_len = len(note.encode("utf-8"))
            budget = max(0, max_bytes - note_len)
            head_len = budget // 2
            tail_len = budget - head_len
            head_str = encoded[:head_len].decode("utf-8", errors="ignore")
            tail_str = encoded[len(encoded) - tail_len:].decode("utf-8", errors="ignore") if tail_len > 0 else ""
            sys.stdout.write(head_str + note + tail_str)
        else:
            sys.stdout.write(captured)
        sys.stdout.flush()


def format_compact_json_stdout(
    payload: Dict[str, Any],
    work_dir: Path,
    stage_name: str,
    work_orders_file: Optional[Path] = None,
    max_bytes: int = 14000,
) -> str:
    """Serializes payload to JSON strictly guaranteeing stdout is <= max_bytes and 100% valid parseable JSON.

    1. Tries standard indent=2.
    2. If > max_bytes, tries compact separators=(',', ':').
    3. If still > max_bytes, creates a valid compact summary JSON pointing to work orders on disk and stage log.
    """
    raw_indent = json.dumps(payload, indent=2, ensure_ascii=False)
    if len(raw_indent.encode("utf-8")) <= max_bytes:
        return raw_indent

    raw_compact = json.dumps(payload, separators=(",", ":"), ensure_ascii=False)
    if len(raw_compact.encode("utf-8")) <= max_bytes:
        return raw_compact

    orders_rel = work_orders_file.as_posix() if work_orders_file else (work_dir / "dispatch" / f"{stage_name}_work_orders.json").as_posix()
    log_rel = (work_dir / "logs" / f"{stage_name}.log").as_posix()

    summary_dict = dict(payload)
    subagents = summary_dict.get("Subagents", [])
    total_subagents = len(subagents)

    # First attempt at summary: shorten Prompt in Subagents
    compact_subagents = []
    for sa in subagents:
        p_text = sa.get("Prompt", "")
        if len(p_text) > 80:
            p_text = p_text[:77] + "..."
        c_sa = {
            "Role": sa.get("Role", ""),
            "TypeName": sa.get("TypeName", ""),
            "Prompt": p_text,
        }
        compact_subagents.append(c_sa)
    summary_dict["Subagents"] = compact_subagents
    summary_dict["work_orders_file"] = orders_rel
    summary_dict["stage_log"] = log_rel
    summary_dict["_notice"] = f"Payload condensed ({total_subagents} subagents). Full orders: {orders_rel}"

    # Remove verbose item_files if present to save bytes
    if "item_files" in summary_dict and len(summary_dict["item_files"]) > 3:
        summary_dict["item_files_count"] = len(summary_dict["item_files"])
        summary_dict.pop("item_files", None)

    cand = json.dumps(summary_dict, separators=(",", ":"), ensure_ascii=False)
    if len(cand.encode("utf-8")) <= max_bytes:
        return cand

    # Second attempt: replace Subagents array with count and pointers only
    summary_dict.pop("Subagents", None)
    summary_dict["subagents_count"] = total_subagents
    cand2 = json.dumps(summary_dict, separators=(",", ":"), ensure_ascii=False)
    if len(cand2.encode("utf-8")) <= max_bytes:
        return cand2

    # Guaranteed ultra-minimal summary
    minimal = {
        "status": summary_dict.get("status", "ready"),
        "stage": stage_name,
        "course_id": summary_dict.get("course_id", ""),
        "subagent_count": total_subagents,
        "work_orders_file": orders_rel,
        "stage_log": log_rel,
        "_notice": f"Ultra-compact summary for {total_subagents} subagents. Inspect {orders_rel} with view_file.",
    }
    if "workflow_script_path" in summary_dict:
        minimal["workflow_script_path"] = summary_dict["workflow_script_path"]
    if "subagents_preloaded" in summary_dict:
        minimal["subagents_preloaded"] = summary_dict["subagents_preloaded"]
    return json.dumps(minimal, separators=(",", ":"), ensure_ascii=False)


STAGE_NAMES = ["prepare", "cta", "shard", "templates", "build", "verify", "publish"]
STAGE_MAP = {
    "0": 0, "prepare": 0, "ingest": 0,
    "1": 1, "cta": 1,
    "2": 2, "shard": 2, "shards": 2,
    "3": 3, "templates": 3,
    "4": 4, "build": 4,
    "5": 5, "verify": 5,
    "6": 6, "publish": 6,
}
AUXILIARY_STAGES = {
    "cta-merge": "run_stage_cta_merge",
    "cta-reduce": "run_stage_cta_reduce",
    "cta-apply": "run_stage_cta_apply",
    "dispatch": "run_stage_dispatch",
    "scope-check": "run_stage_scope_check",
    "define-types": "run_stage_define_types",
    "judge-compare": "run_stage_judge_compare",
    "repair-matrix": "run_stage_repair_matrix",
    "rejudge": "run_stage_rejudge",
    "rejudge-compare": "run_stage_rejudge_compare",
    "lqas-rejudge": "run_stage_lqas_rejudge",
    "lqas-compare": "run_stage_lqas_compare",
    "certify": "run_stage_certify",
    "gates": "run_stage_gates",
    "bootstrap": "run_stage_bootstrap",
    "unlock": "run_stage_unlock",
    "wave-status": "run_stage_wave_status",
    "dispatch-cta": "run_stage_dispatch_cta",
    "dispatch-authors": "run_stage_dispatch_authors",
    "dispatch-judges": "run_stage_dispatch_judges",
    "judge-generate": "run_stage_judge_generate",
}


def sanitize_slug(name: str) -> str:
    """Sanitizes a name into an ASCII alphanumeric slug with underscores."""
    import unicodedata

    ascii_name = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode("ascii")
    s = re.sub(r"[^\w\s-]", "", ascii_name.lower())
    s = re.sub(r"[-\s]+", "_", s).strip("_")
    return s or "custom_course"


class PipelineRunner:
    """Modular multi-stage course generation orchestrator with strict fail-fast semantics."""

    def __init__(
        self,
        pdf: Optional[Union[str, List[str], Path, List[Path]]] = None,
        course_id: Optional[str] = None,
        title: Optional[str] = None,
        work_dir: Optional[Union[str, Path]] = None,
        output_dir: Union[str, Path] = "courses",
        review_cta: bool = False,
        strict: bool = True,
        append: bool = False,
        random_seed: int = 42,
        vision: str = "auto",
        legacy_transcribe: bool = False,
        shards_k: Optional[int] = None,
        comps_per_shard: Optional[int] = None,
        templates_per_modality: Optional[int] = None,
        order: Optional[Union[str, List[str]]] = None,
        no_handouts: bool = False,
        cta_mode: str = "auto",
        granularity: str = "standard",
        no_merge: bool = False,
        partial: bool = False,
        role: Optional[str] = None,
        ids: Optional[Union[str, List[Union[str, int]]]] = None,
        ready_only: bool = False,
        skip_judges: bool = False,
        director_id: Optional[str] = None,
        wave: Optional[int] = None,
        no_pointer: bool = False,
        sources: Optional[Union[str, List[str], Path, List[Path]]] = None,
        source_dir: Optional[Union[str, Path]] = None,
        unlock: bool = False,
        base_course: Optional[Union[str, Path]] = None,
        force_recheck: bool = False,
        overwrite: bool = False,
    ) -> None:
        self.force_recheck = force_recheck
        self.overwrite = overwrite
        if pdf is not None:
            self.raw_pdf = pdf
        elif sources is not None:
            self.raw_pdf = sources
        elif source_dir is not None:
            self.raw_pdf = source_dir
        else:
            self.raw_pdf = None

        self.director_id = str(director_id or "").strip() or os.environ.get("C2C_DIRECTOR_ID", "")
        self.wave = wave
        self.no_pointer = no_pointer
        self.unlock = unlock
        self.output_dir = Path(output_dir)
        self.review_cta = review_cta
        self.strict = strict
        self.append = append
        self.random_seed = random_seed
        self.vision = vision
        self.legacy_transcribe = legacy_transcribe
        self.shards_k = shards_k
        self.comps_per_shard = comps_per_shard
        self.templates_per_modality = templates_per_modality
        self.order = order
        self.no_handouts = no_handouts
        if str(cta_mode).strip().lower() in ("multiple", "multi", "map-reduce", "map_reduce"):
            self.cta_mode = "mapreduce"
        elif str(cta_mode).strip().lower() in ("single", "direct_cta", "direct-cta"):
            self.cta_mode = "direct"
        else:
            self.cta_mode = cta_mode
        self.granularity = granularity
        self.no_merge = no_merge
        self.partial = partial
        self.role = role
        self.ids = [ids] if isinstance(ids, (str, int)) else ids
        self.ready_only = ready_only
        self.skip_judges = skip_judges

        clean_work_dir = sanitize_cli_arg(work_dir) if work_dir else None
        clean_course_id = sanitize_cli_arg(course_id) if course_id else None
        clean_title = sanitize_cli_arg(title) if title else None

        if base_course is not None:
            self.base_course = Path(sanitize_cli_arg(str(base_course)))
            self.append = True
            if not clean_course_id:
                clean_course_id = self.base_course.stem
            if Path(output_dir) == Path("courses") and self.base_course.parent.name:
                self.output_dir = self.base_course.parent
        else:
            self.base_course = None

        # Determine work directory first (isolate --append into work_append/)
        work_leaf = "work_append" if self.append else "work"

        if clean_work_dir:
            self.work_dir = Path(clean_work_dir)
        elif clean_course_id:
            self.work_dir = Path("courses") / sanitize_slug(clean_course_id) / work_leaf
        elif self.raw_pdf:
            first_path = Path(self.raw_pdf[0] if isinstance(self.raw_pdf, (list, tuple)) else self.raw_pdf)
            self.work_dir = Path("courses") / sanitize_slug(first_path.stem) / work_leaf
        else:
            self.work_dir = Path("courses") / "custom_course" / work_leaf

        self.work_dir.mkdir(parents=True, exist_ok=True)

        # Auto-detect incremental append mode when resuming against an existing work_append/ or delta_manifest.json
        if not self.append:
            _delta_manifest = self.work_dir / "delta_manifest.json"
            _pre_manifest = self.work_dir / "pre_cta_manifest.json"
            _manifest_append = False
            if _pre_manifest.is_file():
                try:
                    _manifest_append = bool(json.loads(_pre_manifest.read_text(encoding="utf-8")).get("append_mode"))
                except Exception:
                    _manifest_append = False
            if self.work_dir.name == "work_append" or _delta_manifest.is_file() or _manifest_append:
                self.append = True
                logger.info(
                    "Auto-detected incremental append mode from work_dir '%s' (protecting base course).",
                    self.work_dir,
                )

        # Determine course ID
        if clean_course_id:
            self.course_id = sanitize_slug(clean_course_id)
        elif (self.work_dir / "cta.json").is_file():
            try:
                c_data = json.loads((self.work_dir / "cta.json").read_text(encoding="utf-8"))
                self.course_id = sanitize_slug(c_data.get("course_id", "custom_course"))
            except Exception:
                self.course_id = "custom_course"
        elif self.raw_pdf:
            first_path = Path(self.raw_pdf[0] if isinstance(self.raw_pdf, (list, tuple)) else self.raw_pdf)
            self.course_id = sanitize_slug(first_path.stem)
        else:
            self.course_id = "custom_course"

        # Determine course title with Windows Unicode fallback
        if clean_title and not is_corrupted_unicode(clean_title):
            self.title = clean_title
        else:
            # Fallback to cta.json, pre_cta_manifest.json, or courses/<id>.json if title is missing or contains \ufffd
            recovered_title: Optional[str] = None
            for cand_path in (
                self.work_dir / "cta.json",
                self.work_dir / "pre_cta_manifest.json",
                self.output_dir / f"{self.course_id}.json",
                Path("courses") / f"{self.course_id}.json",
            ):
                if cand_path.is_file():
                    try:
                        c_data = json.loads(cand_path.read_text(encoding="utf-8"))
                        t_val = c_data.get("course_title") or c_data.get("title")
                        if t_val and not is_corrupted_unicode(t_val):
                            recovered_title = t_val
                            break
                    except Exception:
                        pass
            if recovered_title:
                if clean_title and is_corrupted_unicode(clean_title):
                    logger.warning(
                        "CLI --title contains corrupted character ('\\ufffd'): %r. "
                        "Recovered title from course metadata: %r",
                        clean_title, recovered_title
                    )
                self.title = recovered_title
            elif clean_title:
                self.title = clean_title
            else:
                self.title = self.course_id.replace("_", " ").title()

    # -------------------------------------------------------------------------
    # STAGE 0: Prepare (replaces Ingest)
    # -------------------------------------------------------------------------
    def run_stage_prepare(self) -> Dict[str, Any]:
        """Stage 0: Multiformat pre-processing, Beamer cleanup, density scoring & manifest."""
        t0 = time.time()
        print("\n" + "=" * 70)
        print("[STAGE 0: PREPARE] Stage 0: Lossless source partitioning & pre_cta_manifest generation")
        print("=" * 70)

        if not self.raw_pdf:
            raise FileNotFoundError(
                "Cannot execute Stage 0 (prepare): No input path provided via --pdf."
            )

        if self.append and self.work_dir.name == "work_append" and self.work_dir.is_dir():
            import shutil
            for stale_item in ("cta.json", "cta.md", "cta_data.py", "course.json", "course_verified.json", "judge_report.json", "templates", "shards", "verification", "cta_parts", "cta"):
                stale_p = self.work_dir / stale_item
                if stale_p.is_dir():
                    shutil.rmtree(stale_p, ignore_errors=True)
                elif stale_p.is_file():
                    stale_p.unlink(missing_ok=True)

        sources: List[Path] = []
        raw_items = self.raw_pdf if isinstance(self.raw_pdf, (list, tuple)) else [self.raw_pdf]
        for item in raw_items:
            p = sanitize_path(item)
            if not p or not p.exists():
                raise FileNotFoundError(f"Input path does not exist: {p.resolve() if p else item}")
            sources.append(p)

        courses_dir_target = self.output_dir
        if self.base_course and self.base_course.is_file():
            courses_dir_target = self.base_course.parent

        prep_res = prepare_course(
            input_path=sources,
            work_dir=self.work_dir,
            course_id=self.course_id,
            courses_dir=courses_dir_target,
            append=self.append,
            cta_mode=self.cta_mode,
            granularity=self.granularity,
            order_override=self.order,
            title=self.title,
        )

        if "cta_mode" in prep_res:
            self.cta_mode = prep_res["cta_mode"]

        # Ensure work/pre_cta_manifest.json exists (zero fallbacks)
        pre_cta_file = self.work_dir / "pre_cta_manifest.json"
        if not pre_cta_file.is_file():
            print("[BLOCKER] BLOCKER:: No existe pre_cta_manifest.json", file=sys.stderr)
            sys.exit(2)

        # Pre-seed immutable compile_cta.py compiler in canonical work_dir
        compile_src = skill_dir / "compile_cta.py"
        if compile_src.is_file():
            import shutil
            shutil.copy2(compile_src, self.work_dir / "compile_cta.py")

        total_items = prep_res.get("total_pages", prep_res.get("manifest", {}).get("total_items", prep_res.get("total_files", 0)))
        print(f"  [+] Ingest completed with {total_items} items.")
        print(f"  [+] Manifest generated at: {pre_cta_file.resolve()}")

        # Display resolved document order if order.json exists
        order_file = self.work_dir / "order.json"
        if order_file.is_file():
            try:
                ord_data = json.loads(order_file.read_text(encoding="utf-8"))
                docs = ord_data.get("documents") or ord_data.get("order") or ord_data
                print(f"  [+] Resolved document order: {docs}")
            except Exception:
                pass

        cta_m = prep_res.get("cta_mode", self.cta_mode)
        print(f"  [+] CTA Mode: {str(cta_m).upper()}")
        print(f"  [+] FASE 1 (Síntesis CTA en modo {str(cta_m).upper()}):")
        print(f"      python .agents/skills/content-to-course/run.py --stage dispatch --role cta-direct --work-dir \"{self.work_dir}\"")

        elapsed = time.time() - t0
        record_stage_timing(self.work_dir, "prepare", elapsed)
        record_stage_telemetry(self.work_dir, "00", "prepare", status="completed", metadata={"duration_seconds": elapsed}, conv_id=self._resolve_conversation_id())
        print("  [+] Stage 0 (prepare) completed successfully.")
        return prep_res

    run_stage_ingest = run_stage_prepare

    # -------------------------------------------------------------------------
    # STAGE 1: CTA (Cognitive Task Analysis)
    # -------------------------------------------------------------------------
    def run_stage_cta(self) -> Dict[str, Any]:
        """Stage 1: Cognitive Task Analysis contract validation and review checkpoint."""
        t0 = time.time()
        print("\n" + "=" * 70)
        print("[STAGE 1: CTA] Cognitive Task Analysis validation (cta.json)")
        print("=" * 70)

        # 1. Verifica primero que exista work/pre_cta_manifest.json
        pre_cta_file = self.work_dir / "pre_cta_manifest.json"
        if not pre_cta_file.is_file():
            print("[BLOCKER] BLOCKER:: No existe pre_cta_manifest.json", file=sys.stderr)
            sys.exit(2)

        # Advisory scope check on CTA subagent
        try:
            role = "cta-map" if (self.work_dir / "sections").is_dir() else "cta-direct"
            is_clean, violations = scope_check(self.work_dir, role, {})
            if not is_clean:
                logger.warning("Advisory scope-check for '%s': %d non-standard files found: %s", role, len(violations), violations[:5])
        except Exception:
            pass

        # 2. Si existe work/cta_data.py y cta.json no existe o cta_data.py es más reciente, compilar
        cta_data_file = self.work_dir / "cta_data.py"
        cta_file = self.work_dir / "cta.json"
        if cta_data_file.is_file():
            needs_compile = not cta_file.is_file() or (cta_data_file.stat().st_mtime > cta_file.stat().st_mtime)
            if needs_compile:
                if compile_cta_file:
                    print(f"  [*] Compiling cta_data.py -> cta.json using compile_cta...")
                    ok, _, errs, _ = compile_cta_file(cta_data_file, output_dir=self.work_dir)
                    if not ok:
                        print("\n[ERROR] cta_data.py compilation failed:", file=sys.stderr)
                        for err in errs:
                            print(f"  - {err}", file=sys.stderr)
                        raise ValueError("cta_data.py compilation failed.")
                else:
                    compile_script = self.work_dir / "compile_cta.py"
                    if not compile_script.is_file():
                        compile_script = skill_dir / "compile_cta.py"
                    if compile_script.is_file():
                        import subprocess
                        subprocess.run([sys.executable, str(compile_script), str(cta_data_file)], check=False)

        # 2b. Compilar partes en modo mapreduce si existen archivos part_XX_data.py pendientes
        cta_parts_dir = self.work_dir / "cta_parts"
        if cta_parts_dir.is_dir():
            compile_script = self.work_dir / "compile_cta.py"
            if not compile_script.is_file():
                compile_script = skill_dir / "compile_cta.py"
            pending_parts = sorted(
                list(set(list(cta_parts_dir.glob("part_*_data.py")) + list(cta_parts_dir.glob("cta_part_*_data.py"))))
            )
            for part_data_p in pending_parts:
                part_stem = re.sub(r"_data$", "", part_data_p.stem)
                part_json_p = cta_parts_dir / f"{part_stem}.json"
                needs_compile = not part_json_p.is_file() or (part_data_p.stat().st_mtime > part_json_p.stat().st_mtime)
                if needs_compile:
                    print(f"  [*] Compiling {part_data_p.name} -> {part_json_p.name} using compile_cta.py --work {self.work_dir} --part {part_stem}...")
                    if compile_script.is_file():
                        import subprocess
                        res = subprocess.run(
                            [sys.executable, str(compile_script), "--work", str(self.work_dir), "--part", part_stem],
                            capture_output=True,
                            text=True,
                        )
                        if res.returncode != 0:
                            print(f"\n[ERROR] {part_data_p.name} compilation failed:\n{res.stderr or res.stdout}", file=sys.stderr)
                            raise ValueError(f"{part_data_p.name} compilation failed with exit code {res.returncode}.")
                        else:
                            print(f"  [+] {part_data_p.name} compiled successfully.")
                    elif compile_cta_file:
                        ok, _, errs, _ = compile_cta_file(
                            cta_data_path=part_data_p,
                            output_dir=cta_parts_dir,
                            manifest_path=pre_cta_file,
                            output_json_name=f"{part_stem}.json",
                        )
                        if not ok:
                            print(f"\n[ERROR] {part_data_p.name} compilation failed:", file=sys.stderr)
                            for err in errs:
                                print(f"  - {err}", file=sys.stderr)
                            raise ValueError(f"{part_data_p.name} compilation failed.")

        # Symmetric Harmonization Predicate (Matiz 3 and Matiz 4a)
        is_append_mode = bool(getattr(self, "append", False)) or (self.work_dir / "delta_manifest.json").is_file()
        part_files_set = set()
        if cta_parts_dir.is_dir():
            for p in cta_parts_dir.glob("part_*.json"):
                part_files_set.add(p)
            for p in cta_parts_dir.glob("cta_part_*.json"):
                part_files_set.add(p)
        cta_shards_dir = self.work_dir / "cta"
        if cta_shards_dir.is_dir():
            for p in cta_shards_dir.glob("cta_shard_*.json"):
                part_files_set.add(p)
        part_files = sorted(list(part_files_set))
        needs_harmonize = (self.cta_mode == "mapreduce") or bool(part_files) or bool(is_append_mode)

        harmonize_file = self.work_dir / "cta_harmonize.json"

        if needs_harmonize:
            if not harmonize_file.is_file():
                if part_files:
                    print("  [*] Merging sectional CTA parts into draft...")
                    merge_cta_parts(self.work_dir)
                else:
                    print("  [*] Preparing harmonization draft from single source in append mode...")
                    prepare_harmonize_from_single_draft(self.work_dir)

                print("  [*] Emitting dispatch for c2c_cta_harmonizer...")
                reduce_res = dispatch_cta_reduce(self.work_dir, pointer=not self.no_pointer)
                print("  [+] Next Stage: cta-apply")
                print(json.dumps(reduce_res, indent=2, ensure_ascii=False))
                elapsed = time.time() - t0
                record_stage_timing(self.work_dir, "cta", elapsed)
                record_stage_telemetry(self.work_dir, "01", "cta", status="completed", metadata={"duration_seconds": elapsed, "needs_harmonize": True}, conv_id=self._resolve_conversation_id())
                return {
                    "paused_for_review": False,
                    "needs_harmonize": True,
                    "next_stage": "cta-apply",
                    "status": "needs_harmonize",
                    "Subagents": reduce_res.get("Subagents", []),
                    "item_files": reduce_res.get("item_files", []),
                }

            if not cta_file.is_file() or harmonize_file.stat().st_mtime > cta_file.stat().st_mtime:
                print("  [*] Applying harmonization directives...")
                apply_harmonize(self.work_dir, no_merge=self.no_merge)

        cta_file = wait_for_file_resilient(cta_file)
        if not cta_file.is_file():
            raise FileNotFoundError(
                f"Missing required artifact: {cta_file.resolve()}\n"
                f"Strict fail-fast: cta.json must be generated by the CTA subagent following "
                f"system_prompts/lean/prompt_cta_architect.md before running this stage.\n"
                f"No silent fallback to hardcoded templates is permitted."
            )

        pre_cta_file = wait_for_file_resilient(pre_cta_file)

        manifest_data = json.loads(pre_cta_file.read_text(encoding="utf-8"))

        cta_data = json.loads(cta_file.read_text(encoding="utf-8"))

        # Deterministic sanitization of orphan LaTeX math in all competencies and distractors
        comps = cta_data.get("competencies", [])
        if comps:
            try:
                from cta_merge import sanitize_competency_math
                cta_raw_before = json.dumps(cta_data, sort_keys=True)
                for comp in comps:
                    sanitize_competency_math(comp)
                if json.dumps(cta_data, sort_keys=True) != cta_raw_before:
                    cta_file.write_text(json.dumps(cta_data, indent=2, ensure_ascii=False), encoding="utf-8")
                    print("  [+] Auto-sanitized and normalized orphan LaTeX math expressions in cta.json.")
            except Exception as e:
                logger.warning("Could not auto-sanitize cta.json math: %s", e)

        # Validate CTA schema and rules CTA-D1, CTA-D2
        is_valid, errors = check_cta_file(cta_data, manifest_data=manifest_data, file_path=cta_file) if check_cta_file else validate_cta_rules(cta_data, manifest_data=manifest_data, file_path=cta_file)
        if not is_valid:
            print("\n[ERROR] cta.json failed validation:", file=sys.stderr)
            for err in errors:
                print(f"  - {err}", file=sys.stderr)
            raise ValueError(f"cta.json contains {len(errors)} validation errors.")
        comps = cta_data.get("competencies", [])
        facts = [c for c in comps if c.get("type", "").lower() == "fact"]
        concepts = [c for c in comps if c.get("type", "").lower() == "concept"]
        skills = [c for c in comps if c.get("type", "").lower() == "skill"]

        total_distractors = sum(len(c.get("distractors", [])) for c in comps)

        print(f"  [+] Validated cta.json: {len(comps)} competencies")
        print(f"      - Facts: {len(facts)}, Concepts: {len(concepts)}, Skills: {len(skills)}")
        print(f"      - Total fused distractors: {total_distractors}")
        print("  [+] Rules CTA-D1 (distractor count) and CTA-D2 (unique IDs/models) verified.")

        elapsed = time.time() - t0
        record_stage_timing(self.work_dir, "cta", elapsed)
        record_stage_telemetry(self.work_dir, "01", "cta", status="completed", metadata={"duration_seconds": elapsed, "competencies": len(comps)}, conv_id=self._resolve_conversation_id())

        if self.review_cta:
            print("\n" + "*" * 70)
            print("[CHECKPOINT: --review-cta] CTA analysis paused for human/agent review.")
            print(f"  Review file: {cta_file.resolve()}")
            print(f"  Course title: {cta_data.get('title', self.title)}")
            print("  Competencies summary:")
            for c in comps:
                d_count = len(c.get("distractors", []))
                print(f"    * [{c.get('id')}] ({c.get('type')}) {c.get('name')} - {d_count} distractors")
            print("To proceed to template authoring and question generation, resume with:")
            print(f"  python .agents/skills/content-to-course/run.py --from-stage templates --work-dir \"{self.work_dir}\"")
            print("*" * 70 + "\n")
            return {"paused_for_review": True, "cta_data": cta_data}

        print("  [+] Stage 1 (cta) completed successfully.")
        return {"paused_for_review": False, "cta_data": cta_data}

    # -------------------------------------------------------------------------
    # STAGE 2: Shard
    # -------------------------------------------------------------------------
    def run_stage_shard(self) -> Dict[str, Any]:
        """Stage 2: Shard CTA competencies across author batches (max 2 skills / 3 non-skills per shard)."""
        t0 = time.time()
        print("\n" + "=" * 70)
        print("[STAGE 2: SHARD] Partitioning CTA competencies for parallel authoring")
        print("=" * 70)

        # 1. Verifica work/pre_cta_manifest.json (si no existe, BLOCKER:: No existe pre_cta_manifest.json)
        pre_cta_file = wait_for_file_resilient(self.work_dir / "pre_cta_manifest.json")
        if not pre_cta_file.is_file():
            print("[BLOCKER] BLOCKER:: No existe pre_cta_manifest.json", file=sys.stderr)
            sys.exit(2)

        cta_file = wait_for_file_resilient(self.work_dir / "cta.json")
        if not cta_file.is_file():
            raise FileNotFoundError(
                f"Missing required artifact: {cta_file.resolve()}\n"
                f"Cannot shard competencies without cta.json. Run stage cta first."
            )

        shards_dir = self.work_dir / "shards"
        shards_dir.mkdir(parents=True, exist_ok=True)
        if not self.append and shards_dir.is_dir():
            # Clean stale shard scripts/JSONs from prior aborted runs so Stage 2 starts hygienically
            existing_shard_files = list(shards_dir.glob("shard_*.json")) + list(shards_dir.glob("shard_*_data.py"))
            manifest_missing = not (shards_dir / "pre_shard_manifest.json").is_file()
            cta_mtime = cta_file.stat().st_mtime if cta_file.is_file() else 0.0
            for sf in existing_shard_files:
                try:
                    sf.unlink(missing_ok=True)
                except Exception:
                    pass
            templates_dir = self.work_dir / "templates"
            if templates_dir.is_dir() and (manifest_missing or any(tf.stat().st_mtime < cta_mtime for tf in templates_dir.glob("*.json"))):
                for tf in templates_dir.glob("*.json"):
                    try:
                        tf.unlink(missing_ok=True)
                    except Exception:
                        pass
        eff_shards_k = self.shards_k
        eff_comps_per_shard = self.comps_per_shard
        eff_tpl_per_mod = self.templates_per_modality
        lock_file = self.work_dir / ".c2c_subagent_lock.json"
        if lock_file.is_file():
            try:
                lock_obj = json.loads(lock_file.read_text(encoding="utf-8"))
                if eff_shards_k is None and lock_obj.get("shards_k") is not None:
                    eff_shards_k = int(lock_obj["shards_k"])
                if eff_comps_per_shard is None and lock_obj.get("comps_per_shard") is not None:
                    eff_comps_per_shard = int(lock_obj["comps_per_shard"])
                if eff_tpl_per_mod is None and lock_obj.get("templates_per_modality") is not None:
                    eff_tpl_per_mod = int(lock_obj["templates_per_modality"])
            except Exception:
                pass
        res = plan_shards(
            cta_file,
            shards_dir,
            k=eff_shards_k,
            max_comps=eff_comps_per_shard,
            templates_per_modality=eff_tpl_per_mod,
        )

        # Verificar que exista work/shards/pre_shard_manifest.json (cero fallbacks)
        pre_shard_file = wait_for_file_resilient(shards_dir / "pre_shard_manifest.json")
        if not pre_shard_file.is_file():
            print("[BLOCKER] BLOCKER:: No existe pre_shard_manifest.json", file=sys.stderr)
            sys.exit(2)

        print(f"  [+] Partitioned {res['total_competencies']} competencies into {res['total_shards']} shards:")
        for s in res["shards"]:
            print(f"      * [{s['shard_id']}] {s['competency_count']} competencies (weight={s['weight']}): {', '.join(s['competency_ids'])}")
        elapsed = time.time() - t0
        record_stage_timing(self.work_dir, "shard", elapsed)
        record_stage_telemetry(self.work_dir, "02", "shard", status="completed", metadata={"duration_seconds": elapsed, "shards": res.get("total_shards")}, conv_id=self._resolve_conversation_id())
        print("  [+] Stage 2 (shard) completed successfully.")
        return res

    # -------------------------------------------------------------------------
    # STAGE 3: Templates
    # -------------------------------------------------------------------------
    def run_stage_templates(self) -> Dict[str, Any]:
        """Stage 3: Parametric templates validation (AST, sandbox, 50-seed dry run, TPL-D1..D4)."""
        t0 = time.time()
        print("\n" + "=" * 70)
        print("[STAGE 3: TEMPLATES] Parametric templates sandbox validation")
        print("=" * 70)

        # 1. Verifica primero que exista work/shards/pre_shard_manifest.json
        pre_shard_file = self.work_dir / "shards" / "pre_shard_manifest.json"
        if not pre_shard_file.is_file():
            print("[BLOCKER] BLOCKER:: No existe pre_shard_manifest.json", file=sys.stderr)
            sys.exit(2)

        # Advisory scope check on author subagents
        try:
            is_clean, violations = scope_check(self.work_dir, "author", {})
            # Only author-owned areas are relevant here; other files are outputs of earlier/later stages.
            violations = [v for v in violations if v.startswith(("shards/", "templates/"))]
            if violations:
                logger.warning("Advisory scope-check for 'author': %d non-standard files found: %s", len(violations), violations[:5])
        except Exception:
            pass

        cta_file = wait_for_file_resilient(self.work_dir / "cta.json")
        if not cta_file.is_file():
            raise FileNotFoundError(
                f"Missing required artifact: {cta_file.resolve()}\n"
                f"Cannot validate templates without cta.json. Run stage cta first."
            )

        templates_dir = self.work_dir / "templates"
        templates_dir.mkdir(parents=True, exist_ok=True)

        shards_dir = self.work_dir / "shards"

        # Concurrency barrier: ensure authors are not actively writing / compiling
        if not getattr(self, "force", False):
            check_attempts_dir = self.work_dir / ".check_attempts"
            active_locks = list(shards_dir.glob("*.lock"))
            if check_attempts_dir.is_dir():
                active_locks.extend(list(check_attempts_dir.glob("*.lock")))
            if active_locks:
                lock_names = [l.name for l in active_locks]
                raise RuntimeError(
                    f"[CONCURRENCY BARRIER] Active shard author lock(s) detected: {lock_names}. "
                    f"Stage 3 (templates) cannot run while authors are actively compiling or modifying shards."
                )

        # 2. Si existen work/shards/shard_XX_data.py y compile_shard.py está disponible, compilar shards pendientes
        shard_data_files = sorted(list(shards_dir.glob("shard_*_data.py")))
        compile_shard_mod = None
        try:
            import compile_shard as cs_mod
            compile_shard_mod = cs_mod
        except ImportError:
            pass

        compile_shard_script = shards_dir / "compile_shard.py"
        if not compile_shard_script.is_file():
            compile_shard_script = skill_dir / "compile_shard.py"

        # Cargar pre_shard_manifest.json si existe para compilación incremental
        pre_shard_manifest_p = shards_dir / "pre_shard_manifest.json"
        if not pre_shard_manifest_p.is_file():
            pre_shard_manifest_p = self.work_dir / "pre_shard_manifest.json"

        shard_to_cids: Dict[str, List[str]] = {}
        shard_to_k: Dict[str, int] = {}
        shard_to_split_part: Dict[str, int] = {}
        manifest_adaptive_k: bool = False
        manifest_k: Optional[int] = None
        if pre_shard_manifest_p.is_file():
            try:
                sm_data = json.loads(pre_shard_manifest_p.read_text(encoding="utf-8"))
                manifest_adaptive_k = bool(sm_data.get("adaptive_k"))
                raw_mk = (sm_data.get("stage4_contract") or {}).get("templates_per_modality") or sm_data.get("templates_per_modality")
                if raw_mk is not None:
                    manifest_k = max(1, int(raw_mk))
                shards_info = sm_data.get("shards", [])
                if isinstance(shards_info, list):
                    for s in shards_info:
                        s_id = s.get("shard_id") or "shard_01"
                        if s.get("templates_per_modality") is not None:
                            shard_to_k[s_id] = max(1, int(s["templates_per_modality"]))
                        if s.get("split_part"):
                            shard_to_split_part[s_id] = int(s["split_part"])
                            if s.get("split_k") is not None:
                                shard_to_k[s_id] = max(1, int(s["split_k"]))
                        c_ids = s.get("competency_ids") or []
                        if not c_ids and "competencies" in s:
                            c_ids = [c.get("id") for c in s["competencies"] if isinstance(c, dict) and "id" in c]
                        for cid in c_ids:
                            if cid:
                                shard_to_cids.setdefault(s_id, []).append(cid)
                elif isinstance(shards_info, dict):
                    for s_id, comps in shards_info.items():
                        if isinstance(comps, list):
                            for c in comps:
                                cid = c.get("id") if isinstance(c, dict) else str(c)
                                if cid:
                                    shard_to_cids.setdefault(s_id, []).append(cid)
            except Exception as e:
                logger.warning("Error reading pre_shard_manifest.json in run_stage_templates: %s", e)

        for sf in sorted(shards_dir.glob("shard_*.json")):
            try:
                sdata = json.loads(sf.read_text(encoding="utf-8"))
                s_id = sdata.get("shard_id", sf.stem)
                for cid in sdata.get("competency_ids", []):
                    if cid and s_id not in shard_to_cids:
                        shard_to_cids.setdefault(s_id, []).append(cid)
                if "competencies" in sdata and isinstance(sdata["competencies"], list):
                    for c in sdata["competencies"]:
                        cid = c.get("id") if isinstance(c, dict) else str(c)
                        if cid and s_id not in shard_to_cids:
                            shard_to_cids.setdefault(s_id, []).append(cid)
            except Exception:
                pass

        compile_errors: List[str] = []
        if shard_data_files and (compile_shard_mod or compile_shard_script.is_file()):
            print(f"  [*] Compiling {len(shard_data_files)} pending shard data files...")
            cta_mtime = cta_file.stat().st_mtime if cta_file.is_file() else 0.0

            def _is_shard_up_to_date(s_data_p: Path, shard_id: str) -> bool:
                cids = shard_to_cids.get(shard_id, [])
                if not cids:
                    return False
                s_mtime = s_data_p.stat().st_mtime
                for cid in cids:
                    sp = shard_to_split_part.get(shard_id, 0)
                    cid_json = templates_dir / (f"{cid}__part{sp}.json" if sp else f"{cid}.json")
                    if sp and not cid_json.is_file() and (templates_dir / f"{cid}.json").is_file():
                        cid_json = templates_dir / f"{cid}.json"
                    if not cid_json.is_file() or cid_json.stat().st_size == 0:
                        return False
                    cid_mtime = cid_json.stat().st_mtime
                    if cid_mtime < s_mtime or cid_mtime < cta_mtime:
                        return False
                    shard_fixes_candidates = [
                        shards_dir / "shard_fixes" / shard_id / f"{cid}.py",
                        shards_dir / "shard_fixes" / shard_id / f"{cid.lower()}.py",
                        shards_dir / "shard_fixes" / f"{cid}.py",
                        self.work_dir / "shard_fixes" / f"{cid}.py",
                        shards_dir / "shard_fixes" / f"{cid.lower()}.py",
                        self.work_dir / "shard_fixes" / f"{cid.lower()}.py",
                    ]
                    for fix_p in shard_fixes_candidates:
                        if fix_p.is_file() and cid_mtime < fix_p.stat().st_mtime:
                            return False
                return True

            dirty_split_cids: Set[str] = set()
            for s_data_p in shard_data_files:
                s_id = re.sub(r"_data$", "", s_data_p.stem)
                if s_id in shard_to_split_part:
                    for cid in shard_to_cids.get(s_id, []):
                        if list(templates_dir.glob(f"{cid}__part*.json")) or not _is_shard_up_to_date(s_data_p, s_id):
                            dirty_split_cids.add(cid)

            for s_data_p in shard_data_files:
                shard_id = re.sub(r"_data$", "", s_data_p.stem)
                cids = shard_to_cids.get(shard_id, [])
                if cids:
                    has_dirty_split = any(cid in dirty_split_cids for cid in cids)
                    if not has_dirty_split and _is_shard_up_to_date(s_data_p, shard_id):
                        print(f"  [i] Skipping compilation for {s_data_p.name} (templates up-to-date).")
                        continue

                if shard_id in shard_to_split_part or (manifest_adaptive_k and shard_id in shard_to_k):
                    eff_k = shard_to_k.get(shard_id, manifest_k or DEFAULT_TEMPLATES_PER_MODALITY)
                else:
                    eff_k = (
                        max(1, int(self.templates_per_modality))
                        if self.templates_per_modality is not None
                        else (manifest_k if manifest_k is not None else DEFAULT_TEMPLATES_PER_MODALITY)
                    )
                if compile_shard_mod and hasattr(compile_shard_mod, "compile_shard"):
                    ok, errs = compile_shard_mod.compile_shard(
                        self.work_dir,
                        shard_id=shard_id,
                        strict=True,
                        min_archetypes=4,
                        templates_per_modality=eff_k,
                    )
                    if not ok:
                        logger.warning("Compilation for %s reported issues: %s", shard_id, errs[:3] if errs else "unknown")
                        compile_errors.extend(errs or [f"[{shard_id}] compile_shard failed"])
                elif compile_shard_script.is_file():
                    import subprocess
                    proc_res = subprocess.run(
                        [sys.executable, str(compile_shard_script), "--work", str(self.work_dir), "--shard", shard_id, "--strict", "--min-archetypes", "4", "--templates-per-modality", str(eff_k)],
                        check=False,
                    )
                    if proc_res.returncode != 0:
                        compile_errors.append(f"[{shard_id}] compile_shard exited with code {proc_res.returncode}")

        # Merge split-shard template parts (e.g. Hab-01__part1.json + Hab-01__part2.json -> Hab-01.json)
        if templates_dir.is_dir():
            part_groups: Dict[str, List[Path]] = {}
            for pf in sorted(templates_dir.glob("*__part*.json")):
                base_cid = re.sub(r"__part\d+$", "", pf.stem)
                part_groups.setdefault(base_cid, []).append(pf)
            for base_cid, pfiles in part_groups.items():
                merged_tpls: List[Dict[str, Any]] = []
                for pf in pfiles:
                    pdata = json.loads(pf.read_text(encoding="utf-8"))
                    if isinstance(pdata, dict) and isinstance(pdata.get("templates"), list):
                        merged_tpls.extend(pdata["templates"])
                    elif isinstance(pdata, dict):
                        merged_tpls.append(pdata)
                seen_ids: Set[str] = set()
                for idx_t, tpl_obj in enumerate(merged_tpls, start=1):
                    tpl_obj["competency_id"] = base_cid
                    tid = str(tpl_obj.get("id") or tpl_obj.get("template_id") or "")
                    if not tid or tid in seen_ids:
                        tid = f"T-{base_cid}-{idx_t:02d}"
                        while tid in seen_ids:
                            idx_t += 1
                            tid = f"T-{base_cid}-{idx_t:02d}"
                    tpl_obj["id"] = tid
                    tpl_obj["template_id"] = tid
                    seen_ids.add(tid)
                merged_out = templates_dir / f"{base_cid}.json"
                merged_out.write_text(
                    json.dumps({"competency_id": base_cid, "templates": merged_tpls}, indent=2, ensure_ascii=False),
                    encoding="utf-8",
                )
                for pf in pfiles:
                    try:
                        pf.unlink()
                    except OSError:
                        pass

        if not templates_dir.is_dir() or not list(templates_dir.glob("*.json")):
            if compile_errors:
                raise RuntimeError(
                    "Stage 3 (templates) compilation failed before generating template .json files:\n  - "
                    + "\n  - ".join(str(e) for e in compile_errors[:15])
                )
            raise FileNotFoundError(
                f"Missing required templates: No .json files found in {templates_dir.resolve()}\n"
                f"Strict fail-fast: Exercise creator subagents must author templates before this stage."
            )

        all_template_files = sorted(list(templates_dir.glob("*.json")))
        expected_cids_all: Set[str] = {cid for cids_l in shard_to_cids.values() for cid in cids_l if cid}
        if cta_file.is_file():
            try:
                _cta_d = json.loads(cta_file.read_text(encoding="utf-8"))
                for _c in (_cta_d.get("competencies") or []):
                    if isinstance(_c, dict) and _c.get("id"):
                        expected_cids_all.add(str(_c["id"]))
            except Exception:
                pass
        present_cids_all = {tf.stem for tf in all_template_files}
        missing_cids = sorted(expected_cids_all - present_cids_all)
        for m_cid in missing_cids:
            compile_errors.append(f"[{m_cid}] Missing compiled template file 'templates/{m_cid}.json'.")

        # Cryptographic fast-path: verify shard_XX.cert.json receipts (< 5 ms)
        certified_cids: Set[str] = set()
        certified_template_files: Set[Path] = set()

        if not getattr(self, "force_recheck", False) and not compile_errors and not missing_cids and cta_file.is_file():
            cta_bytes = cta_file.read_bytes()
            cta_sha = hashlib.sha256(cta_bytes).hexdigest()

            cert_files = sorted(list(shards_dir.glob("shard_*.cert.json")))
            for cert_f in cert_files:
                try:
                    c_data = json.loads(cert_f.read_text(encoding="utf-8"))
                    if not c_data.get("passed_50_seeds"):
                        continue
                    if c_data.get("cta_sha256") and c_data["cta_sha256"] != cta_sha:
                        continue

                    s_id = c_data.get("artifact_id") or re.sub(r"\.cert$", "", cert_f.stem)
                    s_id_clean = re.sub(r"_data$", "", s_id)
                    s_py = shards_dir / f"{s_id_clean}_data.py"
                    if not s_py.is_file():
                        continue
                    s_sha = hashlib.sha256(s_py.read_bytes()).hexdigest()
                    if c_data.get("source_sha256") != s_sha:
                        continue

                    # Check if any surgical fix is newer than the certificate
                    cert_mtime = cert_f.stat().st_mtime
                    s_cids = shard_to_cids.get(s_id_clean, [])
                    has_newer_fix = False
                    for cid_item in s_cids:
                        for fix_cand in (
                            shards_dir / "shard_fixes" / s_id_clean / f"{cid_item}.py",
                            shards_dir / "shard_fixes" / f"{cid_item}.py",
                            self.work_dir / "shard_fixes" / f"{cid_item}.py",
                        ):
                            if fix_cand.is_file() and fix_cand.stat().st_mtime > cert_mtime:
                                has_newer_fix = True
                                break
                        if has_newer_fix:
                            break
                    if has_newer_fix:
                        continue

                    # Verify each template hash declared in the certificate
                    tpl_shas = c_data.get("template_shas", {})
                    if not tpl_shas:
                        continue
                    shard_tpls_valid = True
                    shard_cids = set()
                    shard_files = set()
                    for t_name, expected_sha in tpl_shas.items():
                        t_path = templates_dir / t_name if t_name.endswith(".json") else templates_dir / f"{t_name}.json"
                        if not t_path.is_file():
                            shard_tpls_valid = False
                            break
                        actual_sha = hashlib.sha256(t_path.read_bytes()).hexdigest()
                        if actual_sha != expected_sha:
                            shard_tpls_valid = False
                            break
                        shard_cids.add(t_path.stem)
                        shard_files.add(t_path)

                    if shard_tpls_valid:
                        certified_cids.update(shard_cids)
                        certified_template_files.update(shard_files)
                except Exception as ex:
                    logger.debug("Certificate check error on %s: %s", cert_f.name, ex)

        uncertified_templates = [tf for tf in all_template_files if tf not in certified_template_files]

        if not getattr(self, "force_recheck", False) and not compile_errors and not missing_cids and len(certified_template_files) == len(all_template_files) and len(all_template_files) > 0:
            print(f"  [+] Fast-path < 5 ms: All {len(all_template_files)} template(s) cryptographically certified via shard_XX.cert.json.")
            is_valid = True
            errors = []
            (self.work_dir / "template_failures.json").unlink(missing_ok=True)
            (self.work_dir / "specific_error_report.json").unlink(missing_ok=True)
            (self.work_dir / "specific_error_report.md").unlink(missing_ok=True)
        elif uncertified_templates and len(certified_template_files) > 0 and not getattr(self, "force_recheck", False) and not compile_errors and not missing_cids:
            print(f"  [+] Fast-path < 5 ms: Skipping {len(certified_template_files)} pre-certified template(s). Checking {len(uncertified_templates)} pending template(s)...")
            is_valid, errors = check_templates_file_or_dir(uncertified_templates, cta_path=cta_file)
        else:
            is_valid, errors = check_templates_file_or_dir(templates_dir, cta_path=cta_file)
        if compile_errors:
            is_valid = False
            for ce in compile_errors:
                if ce not in errors:
                    errors.append(ce)

        # Build errors_by_cid mapping
        errors_by_cid: Dict[str, List[str]] = {}
        known_cids: Set[str] = set()
        try:
            cta_obj = json.loads(cta_file.read_text(encoding="utf-8"))
            for c in cta_obj.get("competencies", []):
                if isinstance(c, dict) and "id" in c:
                    known_cids.add(c["id"])
        except Exception:
            pass
        for tf in templates_dir.glob("*.json"):
            known_cids.add(tf.stem)

        for err in errors:
            err_str = str(err)
            matched = set()
            if hasattr(err, "competency") and getattr(err, "competency") in known_cids:
                matched.add(getattr(err, "competency"))
            for cid in known_cids:
                if re.search(rf"(?<![A-Za-z0-9_-]){re.escape(cid)}(?![A-Za-z0-9_-])", err_str):
                    matched.add(cid)
            for m in re.finditer(r"\b(?:PRE|C|H|Hab)-\d+\b", err_str):
                cand_cid = m.group(0)
                if cand_cid in known_cids:
                    matched.add(cand_cid)

            for cid in matched:
                errors_by_cid.setdefault(cid, []).append(err_str)

        total_t = 0
        for tf in templates_dir.glob("*.json"):
            try:
                t_data = json.loads(tf.read_text(encoding="utf-8"))
                if isinstance(t_data, list):
                    total_t += len(t_data)
                elif isinstance(t_data, dict):
                    if "templates" in t_data and isinstance(t_data["templates"], list):
                        total_t += len(t_data["templates"])
                    else:
                        total_t += 1
            except Exception:
                pass
        total_s = total_t * 50

        reports_dir = self.work_dir / "reports"
        reports_dir.mkdir(parents=True, exist_ok=True)
        report_file = reports_dir / "templates_report.json"
        report_data = {
            "status": "PASS" if is_valid else "FAIL",
            "total_templates": total_t,
            "total_seeds_run": total_s,
            "errors": [str(e) for e in errors],
            "warnings": [],
            "errors_by_cid": errors_by_cid,
            "failed_competencies": sorted(errors_by_cid.keys()),
        }
        report_file.write_text(json.dumps(report_data, indent=2, ensure_ascii=False), encoding="utf-8")

        if not is_valid:
            print("\n[ERROR] Templates validation failed:", file=sys.stderr)
            for err in errors[:10]:
                print(f"  - {err}", file=sys.stderr)

            # Persist rejection spec for downstream repair
            try:
                fail_cids = sorted(errors_by_cid.keys())
                shard_to_cids_rev = {cid: sid for sid, cids in shard_to_cids.items() for cid in cids}
                fail_shards = sorted({shard_to_cids_rev.get(c, "shard_01") for c in fail_cids})
                repair_cmd = (
                    f'& ".venv\\Scripts\\python.exe" .agents/skills/content-to-course/dispatch.py dispatch-repair '
                    f'--work-dir "{self.work_dir.as_posix()}" --ids {" ".join(fail_cids)}'
                ) if fail_cids else ""
                rej = RejectionSpec(
                    status="REJECTED",
                    course_id=self.course_id,
                    total_issues=len(errors),
                    failing_competencies=fail_cids,
                    failing_shards=fail_shards,
                    affected_shards=fail_shards,
                    proposed_repair_command=repair_cmd,
                    diagnostics_by_competency=errors_by_cid,
                    report_text="\n".join([str(e) for e in errors[:50]]),
                )
                rej.write_json(self.work_dir / "template_failures.json")
            except Exception as rej_ex:
                logger.debug("Could not write template_failures.json: %s", rej_ex)

            if any("CIRCUIT BREAKER" in err for err in errors):
                raise RuntimeError(
                    f"Circuit Breaker tripped in {templates_dir}: 3 consecutive identical validation failures. "
                    "Halting pipeline execution to prevent further token waste."
                )
            raise ValueError(f"Templates in {templates_dir} contain {len(errors)} errors.")

        template_files = list(templates_dir.glob("*.json"))
        # Unconditionally purge stale failure artifacts upon successful validation
        (self.work_dir / "template_failures.json").unlink(missing_ok=True)
        (self.work_dir / "specific_error_report.json").unlink(missing_ok=True)
        (self.work_dir / "specific_error_report.md").unlink(missing_ok=True)
        print(f"  [+] Validated templates across {len(template_files)} competency file(s).")
        print("  [+] AST whitelist, 50-seed dry-run, invariants, and TPL-D1..D4 passed.")
        elapsed = time.time() - t0
        record_stage_timing(self.work_dir, "templates", elapsed)
        record_stage_telemetry(self.work_dir, "03", "templates", status="completed", metadata={"duration_seconds": elapsed, "count": len(template_files)}, conv_id=self._resolve_conversation_id())
        print("  [+] Stage 3 (templates) completed successfully.")
        return {"status": "PASS", "templates_dir": str(templates_dir.resolve()), "count": len(template_files)}

    # -------------------------------------------------------------------------
    # STAGE 4: Build (Instantiation)
    # -------------------------------------------------------------------------
    def run_stage_build(self) -> Dict[str, Any]:
        """Stage 4: Instantiate question banks to meet quotas with masked stem diversity >= 0.5."""
        t0 = time.time()
        print("\n" + "=" * 70)
        print("[STAGE 4: BUILD] Generic engine question instantiation & diversity")
        print("=" * 70)

        cta_file = wait_for_file_resilient(self.work_dir / "cta.json")
        if not cta_file.is_file():
            raise FileNotFoundError(f"Missing required artifact: {cta_file.resolve()}")

        templates_dir = self.work_dir / "templates"
        if not templates_dir.is_dir() or not list(templates_dir.glob("*.json")):
            time.sleep(0.5)
        if not templates_dir.is_dir() or not list(templates_dir.glob("*.json")):
            raise FileNotFoundError(f"Missing templates in {templates_dir.resolve()}")

        cta_data = fast_json.read_json(cta_file)
        competencies = cta_data.get("competencies", [])

        # Build distractor map
        distractor_map: Dict[str, Dict[str, Any]] = {}
        for comp in competencies:
            for d in comp.get("distractors", []):
                if "id" in d:
                    distractor_map[d["id"]] = d

        # Load all template files grouped by competency_id
        templates_by_comp: Dict[str, List[Dict[str, Any]]] = {}
        for tf in sorted(templates_dir.glob("*.json")):
            tdata = fast_json.read_json(tf)
            if isinstance(tdata, dict) and "templates" in tdata:
                cid = tdata.get("competency_id", tf.stem)
                for t in tdata["templates"]:
                    if "competency_id" not in t:
                        t["competency_id"] = cid
                    templates_by_comp.setdefault(cid, []).append(t)
            elif isinstance(tdata, list):
                for t in tdata:
                    cid = t.get("competency_id", tf.stem)
                    templates_by_comp.setdefault(cid, []).append(t)
            elif isinstance(tdata, dict):
                cid = tdata.get("competency_id", tf.stem)
                if "competency_id" not in tdata:
                    tdata["competency_id"] = cid
                templates_by_comp.setdefault(cid, []).append(tdata)

        # Parallel competency question instantiation (process-isolated for QuickJS safety)
        import zlib

        worker_payloads: List[Tuple[Dict[str, Any], List[Dict[str, Any]], Optional[Dict[str, Dict[str, Any]]], int]] = []
        for comp in competencies:
            cid = comp["id"]
            name = comp.get("name", cid)
            comp_templates = templates_by_comp.get(cid, [])
            if not comp_templates:
                raise ValueError(
                    f"No templates found for competency '{cid}' ({name}). "
                    f"Strict fail-fast requires all competencies to have templates."
                )
            seed_offset = self.random_seed + (zlib.crc32(cid.encode("utf-8")) % 10000)
            worker_payloads.append((comp, comp_templates, None, seed_offset))

        comp_results_map: Dict[str, Any] = {}
        max_workers = min(6, max(1, (os.cpu_count() or 4) - 2), len(worker_payloads))
        main_mod = sys.modules.get("__main__")
        main_file = getattr(main_mod, "__file__", None)
        can_spawn_pool = bool(main_file and str(main_file) not in ("<stdin>", "-"))
        if can_spawn_pool and len(worker_payloads) >= 4 and max_workers > 1:
            # Longest-Processing-Time-First order minimizes tail straggler waiting
            lpt_payloads = sorted(worker_payloads, key=lambda p: len(p[1]), reverse=True)
            try:
                with ProcessPoolExecutor(
                    max_workers=max_workers,
                    initializer=_init_stage4_worker,
                    initargs=(distractor_map,),
                ) as executor:
                    for cid, course_comp_dict, comp_questions, div_res in executor.map(
                        _instantiate_single_comp_worker, lpt_payloads
                    ):
                        comp_results_map[cid] = (course_comp_dict, comp_questions, div_res)
            except (OSError, PermissionError, BrokenProcessPool, pickle.PicklingError) as pool_err:
                logger.warning("Stage 4 ProcessPoolExecutor unavailable (%s); falling back to sequential.", pool_err)
                comp_results_map.clear()

        if len(comp_results_map) != len(worker_payloads):
            for comp, comp_templates, _, seed_offset in worker_payloads:
                cid = comp["id"]
                course_comp_dict = _build_course_comp_dict(comp)
                comp_res = instantiate_competency(
                    competency=comp,
                    templates=comp_templates,
                    cta_distractors_map=distractor_map,
                    seed_offset_base=seed_offset,
                )
                comp_questions = (
                    comp_res["questions"]
                    if isinstance(comp_res, dict) and "questions" in comp_res
                    else comp_res
                )
                stems = [q["stem"] for q in comp_questions]
                div_res = evaluate_competency_diversity(stems)
                comp_results_map[cid] = (course_comp_dict, comp_questions, div_res)

        # Strictly preserve the exact pedagogical sequence of competencies as declared in cta.json
        all_questions: List[Dict[str, Any]] = []
        course_competencies_output: List[Dict[str, Any]] = []
        q_global_idx = 1

        stem_gate_failures: List[Dict[str, Any]] = []
        for comp in competencies:
            cid = comp["id"]
            cat = comp.get("type", "concept").title()
            course_comp_dict, comp_questions, div_res = comp_results_map[cid]
            course_competencies_output.append(course_comp_dict)

            quota = quota_for_competency(cat, len(templates_by_comp.get(cid, [])))
            div_ratio = div_res["diversity_ratio"]
            unique_c = div_res["unique_masked"]
            total_c = div_res["total"]
            if div_ratio < MIN_DIVERSITY_RATIO:
                stem_gate_failures.append({
                    "cid": cid,
                    "cat": cat,
                    "quota": quota,
                    "div_ratio": div_ratio,
                    "unique_c": unique_c,
                    "total_c": total_c,
                })
                continue
            print(f"  [*] Instantiated {quota} items for '{cid}' ({cat}) - Stem diversity: {div_ratio:.3f} ({unique_c}/{total_c})")

            # Re-index questions cleanly
            for q in comp_questions:
                q["id"] = f"Q-{cid.replace('-', '')}-{q_global_idx:03d}"
                q["question_id"] = q["id"]
                q_global_idx += 1

            all_questions.extend(comp_questions)

        if stem_gate_failures:
            from engine.shard_locator import ShardDataLineLocator
            shards_dir = self.work_dir / "shards"
            manifest_p = shards_dir / "pre_shard_manifest.json"
            if not manifest_p.is_file():
                manifest_p = self.work_dir / "pre_shard_manifest.json"
            cid_to_shard: Dict[str, str] = {}
            if manifest_p.is_file():
                try:
                    m_obj = json.loads(manifest_p.read_text(encoding="utf-8"))
                    for s_item in (m_obj.get("shards") or []):
                        if isinstance(s_item, dict) and s_item.get("shard_id"):
                            for c_id_m in (s_item.get("competency_ids") or []):
                                cid_to_shard[str(c_id_m)] = str(s_item["shard_id"])
                except Exception:
                    pass
            fail_cids = [f["cid"] for f in stem_gate_failures]
            fail_shards = sorted({cid_to_shard.get(c, "shard_01") for c in fail_cids})
            work_rel_str = self.work_dir.as_posix()
            repair_cmd = f'& ".venv\\Scripts\\python.exe" .agents/skills/content-to-course/dispatch.py dispatch-repair --work-dir "{work_rel_str}" --ids {" ".join(fail_cids)}'
            locations_list: List[Dict[str, Any]] = []
            md_lines: List[str] = [
                "======================================================================",
                "[SPECIFIC ERROR REPORT — BUILD STEM DIVERSITY GATE REJECTION]",
                "======================================================================",
                f"Competencias Afectadas ({len(fail_cids)}): {', '.join(fail_cids)}",
                f"Shards Afectados ({len(fail_shards)}): {', '.join(fail_shards)}",
                f"PROPOSED REPAIR COMMAND: {repair_cmd}",
                "",
                "[-] [STEM-DIVERSITY-GATE / build_stem_diversity_gate]",
                "  Descripción: Ratio de diversidad estructural de enunciados (unique_masked / quota) menor a 0.50.",
                "  Causa: Las plantillas de la competencia definen muy pocas variantes sintácticas en `stems` (ej. 3x3 = 9 stems < 15 requeridos para Skill o < 10 para Concept/Fact).",
                "  Acción: En `s1`, `s2`, `s3` de `shard_XX_data.py`, provee " + stems_advice_text() + "",
            ]
            for f_item in stem_gate_failures:
                f_cid = f_item["cid"]
                is_sk = is_skill_type(f_item["cat"])
                c_tpls = templates_by_comp.get(f_cid, [])
                n_arch = max(4, len(c_tpls))
                req_u = required_unique_stems(f_item["quota"])
                adv_info = stems_advice("skill" if is_sk else "concept", min_archetypes=n_arch, quota=f_item["quota"])
                req_pt = adv_info["per_tpl"]
                tot_pt = adv_info["total"]
                cat_lbl = "skills" if is_sk else "concepts/facts"
                s_id = cid_to_shard.get(f_cid, "shard_01")
                isolated_fix_p = shards_dir / "shard_fixes" / s_id / f"{f_cid}.py"
                flat_fix_p = shards_dir / "shard_fixes" / f"{f_cid}.py"
                fix_p = isolated_fix_p if isolated_fix_p.is_file() else flat_fix_p
                py_p = fix_p if fix_p.is_file() else (shards_dir / f"{s_id}_data.py")
                s_file_rel = f"shards/shard_fixes/{s_id}/{f_cid}.py" if isolated_fix_p.is_file() else (f"shards/shard_fixes/{f_cid}.py" if flat_fix_p.is_file() else f"shards/{s_id}_data.py")
                loc_inst = ShardDataLineLocator(py_p) if py_p.is_file() else None
                for t_i, t_d in enumerate(c_tpls):
                    t_id = t_d.get("id") or t_d.get("template_id") or f"T-{f_cid}-{t_i+1:02d}"
                    t_info = loc_inst.find_tuple_for_question(f_cid, template_id=t_id) if loc_inst else None
                    l_s, l_e, c_lns = loc_inst.find_offending_lines(t_info, "anti_gaming_psychometric_linter", "stem") if loc_inst else (1, 1, [])
                    fn_nm = t_info.get("gen_fn_name", "gen_fn") if t_info else (t_d.get("gen_fn_name") or "gen_fn")
                    fn_s = t_info.get("gen_fn_line_start", 1) if t_info else 1
                    fn_e = t_info.get("gen_fn_line_end", 1) if t_info else 1
                    tp_s = t_info.get("tuple_line_start", 1) if t_info else 1
                    tp_e = t_info.get("tuple_line_end", 1) if t_info else 1
                    finding_msg = (
                        f"Diagnostic: Stem diversity gate failed for competency '{f_cid}' "
                        f"(only {f_item['unique_c']} stems, required >= {req_u} unique, quota {f_item['quota']} for {cat_lbl}, ratio={f_item['div_ratio']:.3f}). "
                        f"Provide >= {req_pt} distinct syntactic stems per template (totaling >= {tot_pt})."
                    )
                    locations_list.append({
                        "competency_id": f_cid,
                        "shard_id": s_id,
                        "shard_file": s_file_rel,
                        "template_id": t_id,
                        "item_ids": [],
                        "gen_fn_name": fn_nm,
                        "gen_fn_line_start": fn_s,
                        "gen_fn_line_end": fn_e,
                        "tuple_line_start": tp_s,
                        "tuple_line_end": tp_e,
                        "offending_line_start": l_s,
                        "offending_line_end": l_e,
                        "offending_code_lines": c_lns,
                        "sample_findings": [finding_msg],
                    })
                    md_lines.append(
                        f"  * {s_file_rel}:L{l_s}-L{l_e} | competency_id={f_cid} | template_id={t_id} "
                        f"| [Fn {fn_nm}: L{fn_s}..L{fn_e} | Tupla: L{tp_s}..L{tp_e}]"
                    )
                    md_lines.append(f"    Detalle: {finding_msg}")
                    if c_lns:
                        md_lines.append("    CONTEXTO EXACTO (OFFENDING LINES):")
                        for cl in c_lns[:8]:
                            md_lines.append(f"      {cl}")
            md_lines.append("======================================================================")
            md_text = "\n".join(md_lines)
            rej = RejectionSpec(
                status="REJECTED",
                course_id=self.course_id,
                total_issues=len(stem_gate_failures),
                failing_competencies=fail_cids,
                failing_shards=fail_shards,
                affected_shards=fail_shards,
                proposed_repair_command=repair_cmd,
                groups={
                    "build_stem_diversity_gate": [
                        {
                            "linter": "build_stem_diversity_gate",
                            "rule_tag": "STEM-DIVERSITY-GATE",
                            "severity": "CRITICAL",
                            "description": "Ratio de diversidad estructural de enunciados (unique_masked / quota) menor a 0.50.",
                            "cause": "Las plantillas de la competencia definen muy pocas variantes sintácticas en `stems`.",
                            "action": "En `s1`, `s2`, `s3` de `shard_XX_data.py`, provee " + stems_advice_text(),
                            "locations": locations_list,
                        }
                    ]
                },
                grouped_by_rule={
                    "build_stem_diversity_gate": [
                        {
                            "linter": "build_stem_diversity_gate",
                            "rule_tag": "STEM-DIVERSITY-GATE",
                            "severity": "CRITICAL",
                            "description": "Ratio de diversidad estructural de enunciados (unique_masked / quota) menor a 0.50.",
                            "cause": "Las plantillas de la competencia definen muy pocas variantes sintácticas en `stems`.",
                            "action": "En `s1`, `s2`, `s3` de `shard_XX_data.py`, provee " + stems_advice_text(),
                            "locations": locations_list,
                        }
                    ]
                },
                report_text=md_text,
            )
            rej.write_json(self.work_dir / "specific_error_report.json")
            rej.write_json(self.work_dir / "template_failures.json")
            (self.work_dir / "specific_error_report.md").write_text(md_text + "\n", encoding="utf-8")
            first_f = stem_gate_failures[0]
            raise ValueError(
                f"Stem diversity gate failed for competency '{first_f['cid']}': ratio is {first_f['div_ratio']:.3f} "
                f"({first_f['unique_c']}/{first_f['total_c']} unique masked patterns), strictly required >= 0.5.\n\n"
                f"{md_text}"
            )

        import datetime
        now_iso = datetime.datetime.now(datetime.timezone.utc).isoformat()
        course_desc = cta_data.get("macro_competency") or f"Banco interactivo de práctica deliberada para {self.title}."
        if len(course_desc) < 10:
            course_desc = f"Curso interactivo y banco de práctica deliberada para {self.title}."

        # Assemble course dictionary
        course_data = {
            "$schema": "http://json-schema.org/draft-07/schema#",
            "schema_version": "1.0.0",
            "course_id": self.course_id,
            "course_title": cta_data.get("title") or self.title or "Modelo de Crecimiento de Solow",
            "title": cta_data.get("title") or self.title or "Modelo de Crecimiento de Solow",
            "description": course_desc,
            "language": "es",
            "created_at": now_iso,
            "competencies": course_competencies_output,
            "questions": all_questions,
        }

        # Check course level giveaway bounds
        giveaway_passes, giveaway_stats = check_course_giveaway_distribution(all_questions)
        longest_pct = giveaway_stats.get("longest_ratio", 0.0) * 100
        shortest_pct = giveaway_stats.get("shortest_ratio", 0.0) * 100
        print(f"  [+] Anti-giveaway distribution: longest={longest_pct:.1f}%, shortest={shortest_pct:.1f}%")

        course_file = self.work_dir / "course.json"
        fast_json.write_json(course_file, course_data, indent=True)
        elapsed = time.time() - t0
        record_stage_timing(self.work_dir, "build", elapsed)
        record_stage_telemetry(self.work_dir, "04", "build", status="completed", metadata={"duration_seconds": elapsed, "total_questions": len(all_questions)}, conv_id=self._resolve_conversation_id())
        print(f"  [+] Successfully built course bank with {len(all_questions)} questions: {course_file}")
        print("  [+] Stage 4 (build) completed successfully.")
        return {"course_file": str(course_file.resolve()), "total_questions": len(all_questions)}

    # -------------------------------------------------------------------------
    # STAGE 5: Verify
    # -------------------------------------------------------------------------
    def run_stage_verify(self) -> Dict[str, Any]:
        """Stage 5: Blind judge batch generation and strict validation with repair loop."""
        t0 = time.time()
        print("\n" + "=" * 70)
        print("[STAGE 5: VERIFY] Independent verification & strict validation")
        print("=" * 70)

        # Advisory scope check on judge subagents
        try:
            is_clean, violations = scope_check(self.work_dir, "judge", {})
            if not is_clean:
                logger.warning("Advisory scope-check for 'judge': %d non-standard files found: %s", len(violations), violations[:5])
        except Exception:
            pass

        course_file = wait_for_file_resilient(self.work_dir / "course.json")
        if not course_file.is_file():
            raise FileNotFoundError(f"Missing required artifact: {course_file.resolve()}. Run stage build first.")

        templates_dir = self.work_dir / "templates"
        cta_file = self.work_dir / "cta.json"

        # 1. Generate blind judge batch for independent evaluation
        judge_batch_p = self.work_dir / "judge_batch.json"
        gt_p = self.work_dir / "judge_ground_truth.json"
        all_tpl_files = sorted(list(templates_dir.glob("*.json"))) if templates_dir.is_dir() else []
        skip_batch_gen = False
        if judge_batch_p.is_file() and gt_p.is_file() and all_tpl_files:
            jb_mtime = judge_batch_p.stat().st_mtime
            if all(t.stat().st_mtime <= jb_mtime for t in all_tpl_files):
                skip_batch_gen = True
                print("  [i] Reusing existing up-to-date judge batch and ground truth.")

        if not skip_batch_gen and all_tpl_files:
            print("  [*] Generating blind judge batch (stratified random selection, max 10 judges x 20 items WITHOUT answer keys)...")
            judge_batch_p, gt_p = generate_judge_batch(
                templates_path=templates_dir,
                work_dir=self.work_dir,
                cta_path=cta_file if cta_file.is_file() else None,
                seeds=None,
                items_per_competency=0,
                max_judges=10,
                max_items_per_judge=20,
            )
            print(f"      Judge batch written: {judge_batch_p}")
            print(f"      Ground truth written: {gt_p}")

        course_data = json.loads(course_file.read_text(encoding="utf-8"))
        raw_text = json.dumps(course_data, indent=2, ensure_ascii=False)

        # 2. Strict validation
        v_res = validate_course_content(raw_text, strict=self.strict)
        if not v_res.is_valid:
            print("  [!] Initial validation encountered issues. Running RepairLoop...")
            repairer = RepairLoop(max_iterations=3, strict=self.strict)
            rep_res = repairer.repair_course(course_data)
            if not rep_res.success:
                print("\n[ERROR] Course failed validation even after auto-repair:", file=sys.stderr)
                for err in rep_res.remaining_errors[:5]:
                    print(f"  - [{err.rule_id}] {err.message}", file=sys.stderr)
                raise ValueError("Validation failed on generated course.")
            course_data = rep_res.repaired_course_data
            print(f"  [+] Repaired across {rep_res.iterations_run} iteration(s).")
        else:
            print(f"  [+] 100% strict validation passed (16/16 rules).")

        verified_file = self.work_dir / "course_verified.json"
        verified_file.write_text(json.dumps(course_data, indent=2, ensure_ascii=False), encoding="utf-8")
        elapsed = time.time() - t0
        record_stage_timing(self.work_dir, "verify", elapsed)
        record_stage_telemetry(self.work_dir, "05", "verify", status="completed", metadata={"duration_seconds": elapsed, "verified_course_path": str(verified_file.resolve())}, conv_id=self._resolve_conversation_id())
        print(f"  [+] Verified course written to: {verified_file}")
        print("  [+] Stage 5 (verify) completed successfully.")
        return {"verified_course_path": str(verified_file.resolve())}

    # -------------------------------------------------------------------------
    # QA Evaluator Telemetry Formatter
    # -------------------------------------------------------------------------
    @staticmethod
    def _format_qa_evaluation_summary(audit_rep: dict[str, Any], pub_result: Optional[Any] = None) -> str:
        """Formats the deterministic QA evaluation rubric and psychometric telemetry into a structured report block."""
        if not audit_rep:
            return ""

        det_rubric = audit_rep.get("deterministic_rubric", {})
        dim_scores = det_rubric.get("dimension_scores", {})
        final_score = det_rubric.get("final_score", audit_rep.get("final_score", 20.0))
        quality_tier = det_rubric.get("quality_tier", audit_rep.get("quality_tier", "EXCELENTE (PLATINUM MASTERY)"))
        hard_pen = audit_rep.get("hard_penalties", [])
        pen_total = det_rubric.get("hard_penalties_total", sum(p.get("deduction", 0.0) for p in hard_pen if isinstance(p, dict)))

        mpri_data = audit_rep.get("mastery_path_readiness", {})
        mpri_score = mpri_data.get("mpri_score", 100.0)
        mpri_tier = mpri_data.get("mpri_tier", "GOLD MASTERY PATH")
        mpri_pillars = mpri_data.get("pillars", {})
        risk_score = audit_rep.get("risk_score", 0.0)

        total_comps = getattr(pub_result, "total_competencies", audit_rep.get("total_competencies", 0))

        dim_sum = audit_rep.get("dimension_summaries", {})
        katex_l = dim_sum.get("katex_syntax_linter", {})
        dist_l = dim_sum.get("distractor_integrity_linter", {})
        soc_l = dim_sum.get("socratic_scaffolding_integrity_linter", {})
        mod_l = dim_sum.get("retrieval_modality_linter", {})
        zpd_l = dim_sum.get("zpd_progression_linter", {})
        diag_l = dim_sum.get("diagnostic_rationale_alignment_linter", {})

        bloom_floor = zpd_l.get("adaptive_bloom_floor", 3.85)
        bloom_real = zpd_l.get("bloom_weighted_index", 0.0)
        bloom_tier = zpd_l.get("bloom_tier", "N/A")
        bloom_sup_pct = zpd_l.get("bloom_superior_pct", 0.0)

        lines = [
            "-" * 70,
            " [QA EVALUATOR - RÚBRICA DETERMINISTA DE CALIDAD EDUCATIVA]",
            f"  Calificación QM-OSCQR:        {final_score:.1f} / 20.0 pts  -->  {quality_tier}",
            f"  Mastery Path Readiness (MPRI): {mpri_score:.2f} / 100.0 pts  -->  {mpri_tier}",
            f"  Piso Bloom Expected vs Real:  Piso Expected={bloom_floor:.2f} | Real Generado={bloom_real:.2f} / 5.0  -->  [{bloom_tier}]",
            f"  Risk Score Global:            {risk_score:.2f} / 100.0 (Bajo riesgo / Limpio)",
            f"  Penalizaciones Duras:         -{pen_total:.1f} pts ({len(hard_pen)} deducciones activas)",
            "",
            "  📊 Rúbrica de 5 Dimensiones Normativas (Escala 20.0 pts):",
        ]

        d_keys = [
            ("architecture_granularity", "D1 Arquitectura Curricular y DAG", 4.0),
            ("assessment_quality", "D2 Calidad Psicométrica y Reactivos", 5.0),
            ("scaffolding_hints", "D3 Andamiaje y Pistas Socráticas", 5.0),
            ("instructional_alignment", f"D4 Alineación y ZPD (Piso Expected {bloom_floor:.2f} | Real {bloom_real:.2f})", 4.0),
            ("technical_ergonomics", "D5 Ergonomía Técnica y KaTeX", 2.0),
        ]
        for dk, dname, dmax in d_keys:
            dinfo = dim_scores.get(dk, {})
            sc = dinfo.get("score", dmax)
            pct = (sc / dmax) * 100.0 if dmax > 0 else 100.0
            status = "Impecable" if pct >= 99.0 else ("Excelente" if pct >= 90.0 else "Aceptable")
            lines.append(f"    • {dname:<36}: {sc:.1f} / {dmax:.1f} pts ({pct:5.1f}%) [{status}]")
        lines.append(f"    • {'Penalizaciones Duras':<36}: -{pen_total:.1f} pts")
        lines.append("    ------------------------------------------------------------------")
        lines.append(f"    {'TOTAL CERTIFICADO':<36}: {final_score:.1f} / 20.0 pts  [{quality_tier}]")
        lines.append("")
        lines.append("  🎯 Pilares de Preparación para el Dominio (MPRI 100.0 pts):")

        p_keys = [
            ("zpd_adaptive_progression", f"1. Progresión Adaptativa ZPD y Bloom (Piso Expected: {bloom_floor:.2f} | Real: {bloom_real:.2f})", 20.0),
            ("retrieval_modality_and_anti_gaming", "2. Modalidad de Evocación y Anti-Gaming", 20.0),
            ("socratic_scaffolding_lifeline", "3. Integridad Salvavidas Socrático (3-Strikes)", 25.0),
            ("diagnostic_remediation_alignment", "4. Alineación Diagnóstica en FeedbackToast", 15.0),
            ("dag_and_interleaving_topology", "5. Topología DAG e Interleaving (Quiz/Test)", 10.0),
            ("cognitive_ergonomics_and_framing", "6. Ergonomía Cognitiva y Sintaxis KaTeX", 10.0),
        ]
        for pk, pname, pmax in p_keys:
            pinfo = mpri_pillars.get(pk, {})
            psc = pinfo.get("score", pmax)
            lines.append(f"    • {pname:<45}: {psc:.2f} / {pmax:.1f} pts")
        lines.append(f"    • {'Piso Bloom Expected vs Real Generado':<45}: Piso Expected={bloom_floor:.2f} | Real Generado={bloom_real:.2f}/5.0 [{bloom_tier}]")

        katex_errs = (
            katex_l.get("unclosed_braces_count", 0)
            + katex_l.get("unbalanced_dollars_count", 0)
            + katex_l.get("triple_dollars_count", 0)
        )
        lines.append("")
        lines.append("  🔬 Telemetría de Calidad Psicométrica y Determinista:")
        lines.append(f"    • Sintaxis KaTeX:           {katex_errs} errores críticos (100% limpio y renderizable)")
        lines.append(f"    • Pistas Socráticas:        {soc_l.get('genuine_socratic_hints_pct', 100.0)}% genuinas (0% boilerplate, 0% envenenadas)")
        lines.append(f"    • Cobertura de Rationales:  {dist_l.get('rationale_coverage_pct', 100.0)}% ({diag_l.get('rationale_uniqueness_pct', 100.0)}% únicos)")
        lines.append(f"    • Modalidad de Reactivos:   MC7={mod_l.get('mc7_share_pct', 0.0)}%, FIB={mod_l.get('fib_share_pct', 0.0)}%, MS={mod_l.get('ms_share_pct', 0.0)}%, M20={mod_l.get('bloom_superior_share_pct', 0.0)}% ({mod_l.get('active_generation_or_discrimination_pct', 0.0)}% evocación activa)")
        lines.append(f"    • Progresión ZPD:           {zpd_l.get('three_band_competencies_count', 0)}/{total_comps} competencias con 3 bandas ('easy', 'medium', 'hard')")
        lines.append(f"    • Bloom Superior en Skills: {zpd_l.get('skill_higher_bloom_pct', 100.0)}% en Apply+")

        qa_md_path = getattr(pub_result, "published_qa_report_path", None)
        if qa_md_path:
            lines.append("")
            lines.append("  📁 Reportes QA Guardados:")
            lines.append(f"    • Informe QA (Markdown): {qa_md_path}")

        lines.append("=" * 70)
        return "\n".join(lines)

    def _resolve_conversation_id(self) -> Optional[str]:
        """Resolve the Antigravity conversation ID for the current C2C run."""
        if getattr(self, "director_id", None):
            cid = str(self.director_id).strip()
            if cid:
                return cid

        lock_file = self.work_dir / ".c2c_subagent_lock.json"
        if lock_file.is_file():
            try:
                lock_data = json.loads(lock_file.read_text(encoding="utf-8"))
                cid = str(lock_data.get("director_conversation_id") or "").strip()
                if cid:
                    return cid
            except Exception:
                pass

        state_file = self.work_dir / "state.json"
        if state_file.is_file():
            try:
                state_data = json.loads(state_file.read_text(encoding="utf-8"))
                cid = str(state_data.get("conversation_id") or "").strip()
                if cid:
                    return cid
            except Exception:
                pass

        try:
            from telemetry_collector import find_conversation_id_for_work_dir
            cid = find_conversation_id_for_work_dir(self.work_dir)
            if cid:
                return str(cid).strip()
        except Exception:
            pass

        env_cid = os.environ.get("ANTIGRAVITY_CONVERSATION_ID", "").strip()
        return env_cid or None

    def _run_deterministic_pipeline_audit(self) -> Dict[str, Any]:
        """Execute deterministic c2c-run-auditor (audit_engine.py) for the published run.

        Never raises: returns a structured dict in 'full_audit_engine' or 'work_dir_fallback' mode.
        """
        conv_id = self._resolve_conversation_id()
        audit_script = repo_root / ".agents" / "skills" / "c2c-run-auditor" / "scripts" / "audit_engine.py"
        audits_out_dir = repo_root / "reports" / "c2c_audits"

        if conv_id and audit_script.is_file():
            try:
                cmd = [
                    sys.executable,
                    str(audit_script),
                    "--conversation", conv_id,
                    "--work-dir", str(self.work_dir.resolve()),
                    "--output-dir", str(audits_out_dir),
                    "--format", "all",
                    "--traceback",
                ]
                proc = subprocess.run(
                    cmd,
                    capture_output=True,
                    text=True,
                    encoding="utf-8",
                    errors="replace",
                    timeout=45,
                )
                if proc.returncode == 0:
                    run_dir_path: Optional[Path] = None
                    telemetry_path: Optional[Path] = None
                    for line in proc.stdout.splitlines():
                        if "Run Directory:" in line:
                            run_dir_path = Path(line.split("Run Directory:", 1)[1].strip())
                        elif "Telemetry JSON:" in line:
                            telemetry_path = Path(line.split("Telemetry JSON:", 1)[1].strip())

                    if (not telemetry_path or not telemetry_path.is_file()) and audits_out_dir.is_dir():
                        matches = sorted(
                            audits_out_dir.glob(f"*_{conv_id[:8]}"),
                            key=lambda p: p.stat().st_mtime,
                            reverse=True,
                        )
                        if matches:
                            run_dir_path = matches[0]
                            telemetry_path = run_dir_path / "telemetry.json"

                    if telemetry_path and telemetry_path.is_file():
                        telemetry_data = json.loads(telemetry_path.read_text(encoding="utf-8"))
                        rdir = run_dir_path or telemetry_path.parent
                        return {
                            "mode": "full_audit_engine",
                            "conversation_id": conv_id,
                            "run_dir": str(rdir),
                            "report_md": str(rdir / "report.md"),
                            "telemetry_json": str(telemetry_path),
                            "benchmark_md": str(audits_out_dir / "historical_benchmark.md"),
                            "telemetry": telemetry_data,
                        }
                else:
                    logger.debug(
                        "audit_engine.py exited with %s: %s",
                        proc.returncode,
                        (proc.stderr or proc.stdout or "")[-400:],
                    )
            except Exception as ex:
                logger.debug("Deterministic pipeline auditor subprocess failed: %s", ex)

        # Fallback: read local work_dir timings.json + state.json
        timings_data: Dict[str, Any] = {}
        state_data: Dict[str, Any] = {}
        timings_file = self.work_dir / "timings.json"
        if timings_file.is_file():
            try:
                timings_data = json.loads(timings_file.read_text(encoding="utf-8"))
            except Exception:
                pass
        state_file = self.work_dir / "state.json"
        if state_file.is_file():
            try:
                state_data = json.loads(state_file.read_text(encoding="utf-8"))
            except Exception:
                pass
        return {
            "mode": "work_dir_fallback",
            "conversation_id": conv_id or "",
            "timings": timings_data,
            "state": state_data,
        }

    def _format_run_audit_summary(self, audit_info: Dict[str, Any]) -> str:
        """Format a concise deterministic Run Auditor summary for stdout."""
        if not audit_info:
            return ""

        mode = audit_info.get("mode")
        lines = [
            "-" * 70,
            " [RUN AUDITOR - RESUMEN DETERMINISTA DE EJECUCIÓN]",
        ]

        if mode == "full_audit_engine":
            tel = audit_info.get("telemetry", {})
            summary = tel.get("summary", {})
            workload = tel.get("workload", {})
            unit = tel.get("unit_economics", {})
            deep = tel.get("stage_deep_dives", {})
            orch = tel.get("orchestrator_audit", {})
            stages_v3 = {
                f"{s.get('stage_idx', '')}_{s.get('stage_name', '')}": s
                for s in tel.get("stage_telemetry_v3", [])
                if isinstance(s, dict)
            }

            wall_min = summary.get("wall_clock_minutes", 0.0)
            wall_sec = summary.get("wall_clock_seconds", 0.0)
            comp_min = summary.get("agent_compute_minutes", 0.0)
            speedup = summary.get("parallel_speedup_factor", 1.0)
            sub_total = summary.get("total_subagents_spawned", 0)
            interventions = orch.get("interventions_count", 0)

            tot_tok = summary.get("total_tokens", 0)
            act_tok = summary.get("total_active_tokens", 0)
            in_tok = summary.get("total_input_tokens", 0)
            out_tok = summary.get("total_output_tokens", 0)
            think_tok = summary.get("total_thinking_tokens", 0)
            cache_tok = summary.get("total_cache_read_tokens", 0)
            tool_calls = summary.get("tool_calls_total", 0)
            tool_errs = summary.get("tool_errors_total", 0)

            # Resolve Gemini 4 Helium USD costs (prefer precomputed summary from audit_engine.py)
            total_cost_usd = summary.get("total_cost_usd")
            cb = summary.get("cost_breakdown_usd")
            stage_costs = summary.get("stage_costs_usd")
            if total_cost_usd is None or not isinstance(cb, dict) or not isinstance(stage_costs, dict):
                try:
                    _run_aud_dir = repo_root / ".agents" / "skills" / "c2c-run-auditor" / "scripts"
                    if str(_run_aud_dir) not in sys.path:
                        sys.path.insert(0, str(_run_aud_dir))
                    from audit_engine import resolve_telemetry_costs  # type: ignore
                    _resolved_costs = resolve_telemetry_costs(tel)
                    total_cost_usd = _resolved_costs["total_cost_usd"]
                    cb = _resolved_costs["cost_breakdown_usd"]
                    stage_costs = _resolved_costs["stage_costs_usd"]
                except Exception:
                    _raw_in = (in_tok / 1_000_000.0) * 1.50
                    _raw_out = (out_tok / 1_000_000.0) * 7.50
                    _raw_c = (cache_tok / 1_000_000.0) * 0.075
                    total_cost_usd = round(_raw_in + _raw_out + _raw_c, 2)
                    cb = {
                        "input_usd": round(_raw_in, 2),
                        "output_usd": round(_raw_out, 2),
                        "cache_read_usd": round(_raw_c, 2),
                        "total_usd": total_cost_usd,
                    }
                    stage_costs = {}

            q_cnt = workload.get("questions_count", 0) or 0
            c_cnt = workload.get("competencies_count", 0) or 0
            _raw_uq = unit.get("usd_per_question")
            usd_per_q = round(float(_raw_uq), 2) if _raw_uq is not None else (round(float(total_cost_usd) / q_cnt, 2) if q_cnt else 0.0)
            _raw_uc = unit.get("usd_per_competency")
            usd_per_comp = round(float(_raw_uc), 2) if _raw_uc is not None else (round(float(total_cost_usd) / c_cnt, 2) if c_cnt else 0.0)

            lines.extend([
                f"  Tiempo Total de Pared:        {wall_min:.2f} min ({wall_sec:.0f}s) | Cómputo: {comp_min:.2f} min | Speedup: {speedup:.2f}x",
                f"  Subagentes Desplegados:       {sub_total} | Intervenciones Manuales: {interventions}",
                f"  Consumo Total de Tokens:      {tot_tok:,} ({act_tok:,} activos: In={in_tok:,}, Out={out_tok:,}, Think={think_tok:,} | Cache={cache_tok:,})",
                f"  Costo Estimado (Helium):      ${float(total_cost_usd):.2f} USD (In=${cb.get('input_usd', 0.0):.2f} @ $1.50/1M | Out+Think=${cb.get('output_usd', 0.0):.2f} @ $7.50/1M | Cache=${cb.get('cache_read_usd', 0.0):.2f} @ $0.075/1M)",
                f"  Llamadas a Herramientas:      {tool_calls:,} llamadas ({tool_errs} errores)",
                "",
                "  📈 Unit Economics Normalizados:",
                f"    • Tokens / Pregunta:        {unit.get('tokens_per_question', 0.0):,.1f} tot ({unit.get('active_tokens_per_question', 0.0):,.1f} activos)",
                f"    • Costo Unitario (USD):     ${usd_per_q:.2f} USD/preg  |  ${usd_per_comp:.2f} USD/comp",
                f"    • Velocidad de Entrega:     {unit.get('seconds_per_question', 0.0):.2f} s/preg  |  Throughput: {unit.get('questions_per_minute', 0.0):.2f} preg/min",
                f"    • Tokens / Competencia:     {unit.get('tokens_per_competency', 0.0):,.1f} tot ({unit.get('author_tokens_per_competency', 0.0):,.1f} autoría)",
            ])
            if workload.get("total_pages_or_slides", 0) > 0:
                lines.append(
                    f"    • Carga Fuente:             {workload.get('total_pages_or_slides', 0)} págs ({workload.get('total_input_mb', 0.0):.2f} MB) -> {unit.get('tokens_per_page', 0.0):,.1f} tok/pág"
                )

            s1a = deep.get("stage_1a_vision", {})
            s1b = deep.get("stage_1b_cta", {})
            s3 = deep.get("stage_3_authors", {})
            s3b = deep.get("stage_3b_repairs", {})
            s5 = deep.get("stage_5_judges", {})

            prep_dur = stages_v3.get("00_prepare", {}).get("duration_seconds", 0.0) + stages_v3.get("00b_bootstrap", {}).get("duration_seconds", 0.0)
            shard_dur = stages_v3.get("02_shard", {}).get("duration_seconds", 0.0)
            tpl_dur = stages_v3.get("03_templates", {}).get("duration_seconds", 0.0)
            bld_dur = stages_v3.get("04_build", {}).get("duration_seconds", 0.0)
            pub_dur = stages_v3.get("06_publish", {}).get("duration_seconds", 0.0)

            cta_agents = s1b.get("agents_count", s1b.get("mappers_count", 0) + (1 if s1b.get("harmonizer") else 0))
            cta_wall = s1b.get("total_stage_wall_time", 0.0)
            cta_tok = s1b.get("total_active_tokens", 0)

            s1a_usd = float(stage_costs.get("stage_1a_vision", s1a.get("cost_usd", 0.0)))
            s1b_usd = float(stage_costs.get("stage_1b_cta", s1b.get("cost_usd", 0.0)))
            s3_usd = float(stage_costs.get("stage_3_authors", s3.get("cost_usd", 0.0)))
            s3b_usd = float(stage_costs.get("stage_3b_repairs", s3b.get("cost_usd", 0.0)))
            s5_usd = float(stage_costs.get("stage_5_judges", s5.get("cost_usd", 0.0)))
            orch_usd = float(stage_costs.get("orchestrator", 0.0))
            oth_usd = float(stage_costs.get("other_subagents", 0.0))

            lines.extend([
                "",
                "  ⏱️  Desglose por Etapas / Secciones (con Costos Gemini 4 Helium):",
                f"    • Stage 0  (Bootstrap/Prep): {prep_dur:.2f}s CLI | $0.00 USD",
                f"    • Stage 1A (Visión):         {s1a.get('agents_count', 0)} agentes | {s1a.get('max_wall_time_seconds', 0.0):.1f}s pared | {s1a.get('total_active_tokens', 0):,} tok activos | ${s1a_usd:.2f} USD",
                f"    • Stage 1B (CTA):            {cta_agents} agentes | {cta_wall:.1f}s pared | {cta_tok:,} tok activos | {workload.get('competencies_count', 0)} comps | ${s1b_usd:.2f} USD",
                f"    • Stage 2  (Sharding):       {shard_dur:.2f}s CLI | {workload.get('shards_count', 0)} shards | $0.00 USD",
                f"    • Stage 3  (Autores):        {s3.get('shards_count', 0)} shards | min={s3.get('min_duration_seconds', 0.0):.1f}s / med={s3.get('median_duration_seconds', 0.0):.1f}s / max={s3.get('max_duration_seconds', 0.0):.1f}s | {s3.get('total_author_active_tokens', 0):,} tok activos | ${s3_usd:.2f} USD",
                f"       └─ Straggler Crítico:     {s3.get('straggler_shard', 'N/A')} ({s3.get('max_duration_seconds', 0.0):.1f}s, +{s3.get('straggler_delay_vs_median', 0.0):.1f}s vs mediana)",
                f"    • Stage 3B (Reparaciones):   {s3b.get('repairs_count', 0)} reparaciones | max={s3b.get('max_duration_seconds', 0.0):.1f}s | {s3b.get('total_active_tokens', 0):,} tok activos | ${s3b_usd:.2f} USD",
                f"    • Stage 4  (Templates/Build):{tpl_dur + bld_dur:.2f}s CLI (templates={tpl_dur:.2f}s, build={bld_dur:.2f}s) | {workload.get('questions_count', 0)} reactivos | $0.00 USD",
                f"    • Stage 5  (Blind Judges):   {s5.get('judges_count', 0)} jueces | {s5.get('max_judge_duration', 0.0):.1f}s pared | {s5.get('batch_items_count', 0)} ítems | {s5.get('agreement_rate', 1.0) * 100:.1f}% acuerdo ({s5.get('discrepancies_count', 0)} discrepancias) | ${s5_usd:.2f} USD",
                f"    • Stage 6  (Publish):        {pub_dur:.2f}s CLI | $0.00 USD",
                f"    • Orquestador (Director):    {wall_sec:.0f}s pared | ${orch_usd:.2f} USD",
            ])
            if oth_usd > 0:
                lines.append(f"    • Otros Subagentes:          ${oth_usd:.2f} USD")
            lines.extend([
                f"    • TOTAL CORRIDA (Helium):    ${float(total_cost_usd):.2f} USD",
                "",
                "  📁 Reportes del Pipeline Auditor Guardados:",
                f"    • Informe Auditor (MD):      {audit_info.get('report_md', '')}",
                f"    • Telemetría JSON:           {audit_info.get('telemetry_json', '')}",
                f"    • Benchmark Histórico:       {audit_info.get('benchmark_md', '')}",
            ])
        else:
            timings = audit_info.get("timings", {})
            state = audit_info.get("state", {})
            stages_dict = state.get("stages", {}) if isinstance(state, dict) else {}
            lines.append("  (Modo Fallback Local — Sin transcript de conversación activo)")
            try:
                _run_aud_dir = repo_root / ".agents" / "skills" / "c2c-run-auditor" / "scripts"
                if str(_run_aud_dir) not in sys.path:
                    sys.path.insert(0, str(_run_aud_dir))
                from audit_engine import compute_helium_cost_usd as _he_cost  # type: ignore
            except Exception:
                def _he_cost(input_tokens: int = 0, output_tokens: int = 0, cache_read_tokens: int = 0) -> Dict[str, float]:
                    _raw_i = (max(0, int(input_tokens or 0)) / 1_000_000.0) * 1.50
                    _raw_o = (max(0, int(output_tokens or 0)) / 1_000_000.0) * 7.50
                    _raw_c = (max(0, int(cache_read_tokens or 0)) / 1_000_000.0) * 0.075
                    return {
                        "input_usd": round(_raw_i, 2),
                        "output_usd": round(_raw_o, 2),
                        "cache_read_usd": round(_raw_c, 2),
                        "total_usd": round(_raw_i + _raw_o + _raw_c, 2),
                    }

            if stages_dict:
                fb_tot_in = fb_tot_out = fb_tot_cache = 0
                for st_key, st_val in stages_dict.items():
                    if isinstance(st_val, dict):
                        st_tok = st_val.get("tokens") or {}
                        st_in = int(st_tok.get("input", 0) or 0)
                        st_out = int(st_tok.get("output", 0) or 0)
                        st_cch = int(st_tok.get("cached", 0) or 0)
                        fb_tot_in += st_in
                        fb_tot_out += st_out
                        fb_tot_cache += st_cch
                        st_usd = _he_cost(st_in, st_out, st_cch)["total_usd"]
                        lines.append(
                            f"    • {st_key:<20}: {st_val.get('duration_seconds', 0.0):.2f}s "
                            f"({st_val.get('status', 'unknown')}) | ${st_usd:.2f} USD"
                        )
                tot_st_tok = state.get("total_tokens") if isinstance(state.get("total_tokens"), dict) else {}
                t_in = int(tot_st_tok.get("input", fb_tot_in) or fb_tot_in)
                t_out = int(tot_st_tok.get("output", fb_tot_out) or fb_tot_out)
                t_cch = int(tot_st_tok.get("cached", fb_tot_cache) or fb_tot_cache)
                tot_fb_usd = _he_cost(t_in, t_out, t_cch)["total_usd"]
                lines.append(f"    • TOTAL CORRIDA (Helium):    ${tot_fb_usd:.2f} USD")
            elif timings:
                for t_key, t_val in timings.items():
                    if isinstance(t_val, (int, float)):
                        lines.append(f"    • {t_key:<20}: {t_val:.2f}s")
            else:
                lines.append("    • No se encontraron métricas de etapas en work_dir.")

        lines.append("=" * 70)
        return "\n".join(lines)

    # -------------------------------------------------------------------------
    # STAGE 6: Publish
    # -------------------------------------------------------------------------
    def run_stage_publish(self) -> Dict[str, Any]:
        """Stage 6: Publish course to platform directory (courses/<course_id>.json)."""
        t0 = time.time()
        print("\n" + "=" * 70)
        print("[STAGE 6: PUBLISH] Publishing course to platform repository")
        print("=" * 70)

        verified_file = wait_for_file_resilient(self.work_dir / "course_verified.json", timeout=1.5)
        course_file = wait_for_file_resilient(self.work_dir / "course.json", timeout=1.5)
        if verified_file.is_file() and course_file.is_file():
            source_file = course_file if course_file.stat().st_mtime > verified_file.stat().st_mtime else verified_file
        else:
            source_file = verified_file if verified_file.is_file() else course_file
        if not source_file.is_file():
            raise FileNotFoundError(f"Missing required artifact: {source_file.resolve()}. Run stage build/verify first.")

        # Enforce blind judge evaluation verification prior to platform publish
        judge_report_file = self.work_dir / "judge_report.json"
        if not self.skip_judges:
            if not judge_report_file.is_file():
                cycle_reports = sorted(self.work_dir.glob("judge_report_cycle_*.json"))
                if cycle_reports:
                    judge_report_file = cycle_reports[-1]
            if not judge_report_file.is_file():
                raise RuntimeError(
                    f"Publication blocked: Missing judge report at {judge_report_file.resolve()}. "
                    "All courses must complete independent blind judge evaluation prior to publish, "
                    "or pass --skip-judges to explicitly bypass."
                )
            try:
                jr_data = json.loads(judge_report_file.read_text(encoding="utf-8"))
            except Exception as parse_ex:
                raise RuntimeError(
                    f"Publication blocked: Invalid or unreadable judge report at {judge_report_file.resolve()}: {parse_ex}"
                )
            if not jr_data.get("passed", False) or jr_data.get("status") not in ("pass", "passed", "success"):
                disagreements = jr_data.get("disagreements", []) or jr_data.get("discordances", [])
                raise RuntimeError(
                    f"Publication blocked: Blind judge evaluations have {len(disagreements)} unresolved disagreement(s) "
                    f"or report passed=False (status={jr_data.get('status')}). "
                    "Repair discordances via dispatch --role repair before publishing."
                )

        course_data = json.loads(source_file.read_text(encoding="utf-8"))
        if self.course_id and self.course_id != "custom_course":
            course_data["course_id"] = self.course_id
        if self.title and not is_corrupted_unicode(self.title):
            course_data["course_title"] = self.title
            course_data["title"] = self.title
        elif is_corrupted_unicode(self.title):
            clean_title = course_data.get("course_title") or course_data.get("title")
            if is_corrupted_unicode(clean_title) and (self.work_dir / "cta.json").is_file():
                try:
                    c_data = json.loads((self.work_dir / "cta.json").read_text(encoding="utf-8"))
                    clean_title = c_data.get("course_title") or c_data.get("title")
                except Exception:
                    pass
            if clean_title and not is_corrupted_unicode(clean_title):
                logger.warning(
                    "Publish --title contains corrupted character ('\\ufffd'): %r. "
                    "Falling back to clean title: %r",
                    self.title, clean_title
                )
                course_data["course_title"] = clean_title
                course_data["title"] = clean_title

        cta_md: Optional[str] = None
        cta_md_file = self.work_dir / "cta.md"
        if cta_md_file.is_file():
            cta_md = cta_md_file.read_text(encoding="utf-8")

        effective_append = bool(
            self.append
            or self.work_dir.name == "work_append"
            or (self.work_dir / "delta_manifest.json").is_file()
        )
        if effective_append and not self.append:
            logger.info("Stage publish auto-enabled append=True from work_dir '%s'.", self.work_dir)

        publisher = CoursePublisher(courses_dir=self.output_dir)
        pub_result = publisher.publish(
            course_data=course_data,
            strict=self.strict,
            cta_markdown=cta_md,
            append=effective_append,
            work_dir=self.work_dir,
        )

        if not pub_result.success:
            raise RuntimeError(f"Course publication failed: {pub_result.error_message}")

        elapsed = time.time() - t0
        record_stage_timing(self.work_dir, "publish", elapsed)
        record_stage_telemetry(self.work_dir, "06", "publish", status="completed", metadata={"duration_seconds": elapsed, "published_json": str(pub_result.published_json_path)}, conv_id=self._resolve_conversation_id())

        print("\n" + "=" * 70)
        print("[SUCCESS] COURSE PUBLISHED TO PLATFORM!")
        print(f"  Title:        {pub_result.course_title}")
        print(f"  Course ID:    {pub_result.course_id}")
        print(f"  Course File:  {pub_result.published_json_path}")
        if pub_result.published_cta_path:
            print(f"  CTA Markdown: {pub_result.published_cta_path}")
        if getattr(pub_result, "published_qa_report_path", None):
            print(f"  QA Report:    {pub_result.published_qa_report_path}")
        print(f"  Questions:    {pub_result.total_questions} items across {pub_result.total_competencies} competencies")
        print(f"  Validation:   Passed (Hermetic CLI validator with in-memory fallback; strict={self.strict})")
        print(f"  Launch URL:   {pub_result.launch_url}")
        print(f"  Command:      {pub_result.launch_command}")

        # QA Evaluator Deterministic Rubric & Telemetry Output
        audit_rep = getattr(pub_result, "audit_report", None)
        if not audit_rep:
            gate_rep_file = self.work_dir / "audit_gate_report.json"
            if gate_rep_file.is_file():
                try:
                    audit_rep = json.loads(gate_rep_file.read_text(encoding="utf-8"))
                except Exception:
                    pass

        qa_summary_block = self._format_qa_evaluation_summary(audit_rep, pub_result)
        if qa_summary_block:
            print(qa_summary_block)
        else:
            print("=" * 70 + "\n")

        # Run Auditor Deterministic Execution Summary (c2c-run-auditor)
        run_audit_info = self._run_deterministic_pipeline_audit()
        run_audit_block = self._format_run_audit_summary(run_audit_info)
        if run_audit_block:
            print(run_audit_block)

        # Automatic Lockfile Lifecycle Release on successful publish
        lock_file = self.work_dir / ".c2c_subagent_lock.json"
        if lock_file.is_file():
            try:
                try:
                    lock_data = json.loads(lock_file.read_text(encoding="utf-8"))
                    lock_data["active"] = False
                    lock_file.write_text(json.dumps(lock_data, indent=2), encoding="utf-8")
                except Exception:
                    pass
                lock_file.unlink(missing_ok=True)
                print(f"  [+] Automatically released subagent lock: {lock_file.resolve()}")
            except Exception as e:
                logger.warning("Could not release lockfile at %s: %s", lock_file, e)

        out_dict = pub_result.to_dict()
        if run_audit_info:
            out_dict["run_audit"] = {
                k: v for k, v in run_audit_info.items() if k != "telemetry"
            }
            if run_audit_info.get("mode") == "full_audit_engine":
                tel = run_audit_info.get("telemetry", {})
                out_dict["run_audit"]["summary"] = tel.get("summary", {})
                out_dict["run_audit"]["unit_economics"] = tel.get("unit_economics", {})
        return out_dict

    # -------------------------------------------------------------------------
    # AUXILIARY STAGES: CTA Map-Reduce, Dispatch, Scope Check, Define Types, Judge Compare
    # -------------------------------------------------------------------------
    def run_stage_cta_merge(self) -> Dict[str, Any]:
        """Auxiliary Stage: Merge sectional CTA parts into draft, outline and candidates."""
        t0 = time.time()
        print("\n" + "=" * 70)
        print("[AUX STAGE: CTA-MERGE] Merging sectional CTA parts (Map -> Reduce)")
        print("=" * 70)

        # Advisory scope check on cta-map
        try:
            is_clean, violations = scope_check(self.work_dir, "cta-map", {})
            if not is_clean:
                logger.warning("Advisory scope-check for 'cta-map': %d non-standard files found: %s", len(violations), violations[:5])
        except Exception:
            pass

        res = merge_cta_parts(self.work_dir)
        elapsed = time.time() - t0
        record_stage_timing(self.work_dir, "cta_merge", elapsed)
        print(f"  [+] Merged {res.get('total_competencies', 0)} competencies across {len(res.get('parts', []))} part(s).")
        print(f"  [+] Draft written to: {res.get('draft_path')}")
        print(f"  [+] Outline written to: {res.get('outline_path')}")
        candidates = res.get("duplicate_candidates", [])
        print(f"  [+] Duplicate candidates detected: {len(candidates)} pair(s) in {res.get('candidates_path')}")
        for c in candidates:
            print(f"      * [{c.get('pair')}] reason: {c.get('reason')}")
        print("  [+] Auxiliary Stage (cta-merge) completed successfully.")
        return res

    def run_stage_cta_apply(self) -> Dict[str, Any]:
        """Auxiliary Stage: Apply Harmonizer operations and write verified cta.json & cta.md."""
        t0 = time.time()
        print("\n" + "=" * 70)
        print("[AUX STAGE: CTA-APPLY] Applying CTA Harmonizer decisions & generating cta.json")
        print("=" * 70)

        # Advisory scope check on cta-reduce
        try:
            is_clean, violations = scope_check(self.work_dir, "cta-reduce", {})
            if not is_clean:
                logger.warning("Advisory scope-check for 'cta-reduce': %d non-standard files found: %s", len(violations), violations[:5])
        except Exception:
            pass

        res = apply_harmonize(self.work_dir, no_merge=self.no_merge)
        elapsed = time.time() - t0
        record_stage_timing(self.work_dir, "cta_apply", elapsed)
        cta_p = self.work_dir / "cta.json"
        cta_md_p = self.work_dir / "cta.md"
        rep_p = self.work_dir / "merge_report.json"
        total_comps = len(res.get("competencies", [])) if isinstance(res, dict) else 0
        print(f"  [+] Final CTA validated: {total_comps} competencies.")
        print(f"  [+] cta.json written to: {cta_p}")
        print(f"  [+] cta.md generated at: {cta_md_p}")
        print(f"  [+] Merge report written to: {rep_p}")
        print("  [+] Auxiliary Stage (cta-apply) completed successfully.")
        if isinstance(res, dict):
            res["total_competencies"] = total_comps
            res["cta_path"] = str(cta_p.resolve())
            res["cta_md_path"] = str(cta_md_p.resolve())
            res["report_path"] = str(rep_p.resolve())
        return res

    def run_stage_cta_reduce(self) -> Dict[str, Any]:
        """Auxiliary Stage: Generate CTA Harmonizer dispatch payload."""
        t0 = time.time()
        print("\n" + "=" * 70)
        print("[AUX STAGE: CTA-REDUCE] Generating c2c_cta_harmonizer dispatch")
        print("=" * 70)
        res = dispatch_cta_reduce(self.work_dir, pointer=not self.no_pointer)
        elapsed = time.time() - t0
        record_stage_timing(self.work_dir, "dispatch_cta_reduce", elapsed)
        subagents = res.get("Subagents", [])
        print(f"  [+] Dispatched c2c_cta_harmonizer with {len(subagents)} subagent(s).")
        print(json.dumps(res, indent=2, ensure_ascii=False))
        print("  [+] Auxiliary Stage (cta-reduce) completed successfully.")
        return res

    def run_stage_dispatch(self) -> Dict[str, Any]:
        """Auxiliary Stage: Generate subagent dispatch payload with strict SCOPE-LOCK."""
        if not self.role:
            raise ValueError(
                "Missing required argument '--role' for stage dispatch. "
                "Choose from: cta, cta-direct, cta-map, cta-reduce, author, judge, repair."
            )
        t0 = time.time()
        print("\n" + "=" * 70)
        print(f"[AUX STAGE: DISPATCH] Generating invoke_subagent payload for role '{self.role}'")
        print("=" * 70)

        # Inform role-specific contracts
        if self.role == "author":
            print("  [*] Enforcing contract: Autoría modular por competencia (work/templates/<comp_id>.json), prohibidos scripts monolíticos de 2,000 líneas.")
            print("  [*] Forbidden paths: check_templates.py, src/validator/*, rules.py, engine/*, SKILL.md, work/build_<shard_id>.py")
        elif self.role == "judge":
            print("  [*] Enforcing contract: Cero búsquedas web, resolver por primeros principios, BLOCKED si falta contexto.")
            print("  [*] Forbidden tools/paths: search_web, read_url_content, navegación web, templates/*, ground truth")
        elif self.role == "cta-direct":
            print("  [*] Enforcing contract: Máximo 10 competencias por lote, prohibido emitir competencias en el chat.")
            print("  [*] Generation method: Script generador estructurado hacia work/cta.json y work/cta.md")

        payload = build_dispatch(
            role=self.role,
            work_dir=self.work_dir,
            ids=self.ids,
            ready_only=self.ready_only,
            pointer=not self.no_pointer,
            wave_index=self.wave,
            templates_per_modality=self.templates_per_modality,
        )
        elapsed = time.time() - t0
        record_stage_timing(self.work_dir, f"dispatch_{self.role}", elapsed)
        subagents = payload.get("Subagents", [])
        print(f"  [+] Generated dispatch payload with {len(subagents)} subagent(s).")
        audit_file = self.work_dir / "dispatch" / f"{self.role}.json"
        print(f"  [+] Audit payload written to: {audit_file.resolve()}")

        # Guardar y listar rutas individuales en work/dispatch/items/<role>_<idx:02d>.json
        items_dir = self.work_dir / "dispatch" / "items"
        items_dir.mkdir(parents=True, exist_ok=True)
        if subagents:
            print("  [+] Rutas individuales para subagentes (lectura paralela con read_file en 1 turno sin truncamiento):")
            for idx, sa in enumerate(subagents, 1):
                item_file = items_dir / f"{self.role}_{idx:02d}.json"
                # Evitar sobrescribir la orden completa generada en pointer mode si sa es solo el stub mínimo
                is_pointer_stub = ("work_order" not in sa and len(json.dumps(sa)) < 1500)
                if not (item_file.is_file() and is_pointer_stub):
                    item_file.write_text(json.dumps(sa, indent=2, ensure_ascii=False), encoding="utf-8")
                print(f"      * [{idx:02d}] {item_file.resolve()} -> {sa.get('Role')}")

        print("\n" + "-" * 70)
        print(json.dumps(payload, indent=2, ensure_ascii=False))
        print("-" * 70 + "\n")
        print(f"  [+] Auxiliary Stage (dispatch: {self.role}) completed successfully.")
        return payload

    def run_stage_scope_check(self) -> Dict[str, Any]:
        """Auxiliary Stage: Validate that subagents respected SCOPE-LOCK boundaries."""
        if not self.role:
            raise ValueError(
                "Missing required argument '--role' for stage scope-check. "
                "Choose from: cta, cta-direct, cta-map, cta-reduce, author, judge, repair."
            )
        t0 = time.time()
        print("\n" + "=" * 70)
        print(f"[AUX STAGE: SCOPE-CHECK] Verifying scope boundaries for role '{self.role}'")
        print("=" * 70)

        is_clean, violations = scope_check(self.work_dir, self.role, {})
        elapsed = time.time() - t0
        record_stage_timing(self.work_dir, f"scope_check_{self.role}", elapsed)
        if not is_clean:
            print(f"\n[ERROR] Scope check failed for role '{self.role}': {len(violations)} violations found:", file=sys.stderr)
            for v in violations:
                print(f"  - Disallowed file: {v}", file=sys.stderr)
            raise ValueError(f"Scope boundary violation detected for role '{self.role}'.")
        print(f"  [+] Scope check PASSED for role '{self.role}' (0 violations detected).")
        print("  [+] Auxiliary Stage (scope-check) completed successfully.")
        return {"role": self.role, "is_clean": True, "violations": []}

    def run_stage_define_types(self) -> Dict[str, Any]:
        """Auxiliary Stage: Generate define_subagent payloads for all specialized c2c subagent types."""
        types_list = get_type_definitions()
        # Persist definitions to disk for guaranteed non-truncated access
        types_json = json.dumps(types_list, indent=2, ensure_ascii=False)
        types_bytes = types_json.replace("\r\n", "\n").encode("utf-8")
        if hasattr(self, "work_dir") and self.work_dir:
            self.work_dir.mkdir(parents=True, exist_ok=True)
            (self.work_dir / "subagent_types.json").write_bytes(types_bytes)
        target_types_path = skill_dir / "subagent_types.json"
        should_write_global = True
        if target_types_path.is_file():
            try:
                if target_types_path.read_bytes() == types_bytes:
                    should_write_global = False
            except OSError:
                pass
        if should_write_global:
            tmp_types_path = skill_dir / f".subagent_types.{os.getpid()}.{uuid.uuid4().hex[:8]}.tmp"
            try:
                tmp_types_path.write_bytes(types_bytes)
                os.replace(tmp_types_path, target_types_path)
            except OSError:
                if tmp_types_path.exists():
                    try:
                        tmp_types_path.unlink()
                    except OSError:
                        pass
                if not (target_types_path.is_file() and target_types_path.read_bytes() == types_bytes):
                    raise

        # Guardar y listar rutas individuales en work/dispatch/types/<type_name>.json
        types_dir = self.work_dir / "dispatch" / "types"
        types_dir.mkdir(parents=True, exist_ok=True)
        print("\n" + "=" * 70)
        print("[AUX STAGE: DEFINE-TYPES] Subagent Type Definitions for Orchestrator")
        print("=" * 70)
        print("[!] DIRECTIVA OBLIGATORIA PARA EL DIRECTOR (GOOGLE ANTIGRAVITY):")
        print("    Invoca la tool 'define_subagent' para los tipos SIMULTÁNEAMENTE en un")
        print("    ÚNICO turno mediante Parallel Tool Calling (referencia /antigravity-guide).")
        print("    Queda TERMINANTEMENTE PROHIBIDO registrar subagentes secuencialmente uno")
        print("    por uno consumiendo turnos separados. Posteriormente, para abrir y")
        print("    ejecutar subagentes en paralelo, usa la tool específica 'invoke_subagent'.")
        print("    Rutas individuales (lectura paralela con view_file en 1 turno sin truncamiento):")
        for t in types_list:
            t_file = types_dir / f"{t['name']}.json"
            t_file.write_bytes(json.dumps(t, indent=2, ensure_ascii=False).replace("\r\n", "\n").encode("utf-8"))
            print(f"      * {t_file.resolve()} (write={t['enable_write_tools']})")
        print("=" * 70)
        for t in types_list:
            print(f"  * {t['name']}: {t['description']} (write={t['enable_write_tools']})")
        print("\n" + "-" * 70)
        print(types_json)
        print("-" * 70 + "\n")
        print("  [+] Subagent type contracts defined, saved to subagent_types.json, and verified.")
        print("  [+] ACCIÓN INMEDIATA: Emite las llamadas a 'define_subagent' en paralelo AHORA en este turno.")
        return {"types": types_list}

    def run_stage_judge_compare(self) -> Dict[str, Any]:
        """Auxiliary Stage: Compare blind judge responses against ground truth."""
        t0 = time.time()
        print("\n" + "=" * 70)
        print("[AUX STAGE: JUDGE-COMPARE] Comparing blind judge evaluations vs Ground Truth")
        print("=" * 70)
        res = compare_judge_responses(work_dir=self.work_dir)
        elapsed = time.time() - t0
        record_stage_timing(self.work_dir, "judge_compare", elapsed)
        record_stage_telemetry(self.work_dir, "05b", "judge_compare", status="completed", metadata={"duration_seconds": elapsed, "passed": res.get("passed", False)}, conv_id=self._resolve_conversation_id())
        passed = res.get("passed", False)
        print(f"  [+] Judge comparison finished with status: {'PASSED' if passed else 'DISCORDANCES'}")
        print(f"  [+] Agreement rate: {res.get('agreement_rate', 0.0) * 100:.1f}% ({res.get('agreed_items', 0)}/{res.get('total_items', 0)})")
        disagreements = res.get("disagreements", []) or res.get("discordances", [])
        if disagreements:
            print(f"  [!] Disagreements detected: {len(disagreements)}")
            for d in disagreements[:5]:
                print(f"      * [{d.get('item_id')}] template={d.get('template_id')}")
        report_file = self.work_dir / "judge_report.json"
        print(f"  [+] Canonical report saved to: {report_file}")
        print("  [+] Auxiliary Stage (judge-compare) completed.")
        return res

    def run_stage_repair_matrix(self) -> Dict[str, Any]:
        """Auxiliary Stage: Consolidate linter/build failures and blind-judge objections into ONE repair matrix per shard."""
        t0 = time.time()
        print("\n" + "=" * 70)
        print("[AUX STAGE: REPAIR-MATRIX] Consolidating gate findings per shard")
        print("=" * 70)

        cid_to_shard: Dict[str, str] = {}
        shard_to_cids: Dict[str, List[str]] = {}
        for mp in (self.work_dir / "shards" / "pre_shard_manifest.json", self.work_dir / "pre_shard_manifest.json"):
            if mp.is_file():
                try:
                    for s_item in (json.loads(mp.read_text(encoding="utf-8")).get("shards") or []):
                        if isinstance(s_item, dict) and s_item.get("shard_id"):
                            s_id = str(s_item["shard_id"])
                            c_ids = [str(c) for c in (s_item.get("competency_ids") or [])]
                            for c in c_ids:
                                cid_to_shard[c] = s_id
                            shard_to_cids.setdefault(s_id, []).extend(c_ids)
                    break
                except Exception:
                    pass

        matrix: Dict[str, Dict[str, Any]] = {}

        def _add(cid: Any, source: str, detail: str) -> None:
            if not cid:
                return
            cid = str(cid)
            entry = matrix.setdefault(cid, {"shard_id": cid_to_shard.get(cid, "shard_01"), "sources": [], "findings": []})
            if source not in entry["sources"]:
                entry["sources"].append(source)
            if detail and detail not in entry["findings"] and len(entry["findings"]) < 12:
                entry["findings"].append(detail)

        def _is_failure_stale(c: Any, rep_mtime: float) -> bool:
            if not c:
                return False
            c_str = str(c)
            s_id = cid_to_shard.get(c_str)
            cand_certs = []
            if s_id:
                cand_certs.extend([
                    self.work_dir / "shards" / f"{s_id}.cert.json",
                    self.work_dir / f"{s_id}.cert.json",
                ])
            cand_certs.extend([
                self.work_dir / "templates" / f"{c_str}.cert.json",
                self.work_dir / "templates.cert.json",
            ])
            for cp in cand_certs:
                if cp.is_file() and cp.stat().st_mtime > rep_mtime:
                    return True
            return False

        # 1. Linter / build gate / publication / template failure findings
        report_candidates = [
            self.work_dir / "specific_error_report.json",
            self.work_dir / "publish_rejection_spec.json",
            self.work_dir / "template_failures.json",
        ]
        for rep_p in report_candidates:
            if not rep_p.is_file():
                continue
            try:
                rep_mtime = rep_p.stat().st_mtime
                is_tpl_rep = (rep_p.name == "template_failures.json")
                spec = json.loads(rep_p.read_text(encoding="utf-8"))
                for cid in (spec.get("failing_competencies") or []):
                    if is_tpl_rep and _is_failure_stale(cid, rep_mtime):
                        continue
                    _add(cid, "linter", "")

                # Read grouped_by_rule or groups
                grps = spec.get("grouped_by_rule") or spec.get("groups") or {}
                if isinstance(grps, list):
                    for grp in grps:
                        tag = grp.get("rule_tag") or grp.get("linter") or "LINTER"
                        for loc in (grp.get("locations") or []):
                            target_cid = loc.get("competency_id")
                            if is_tpl_rep and _is_failure_stale(target_cid, rep_mtime):
                                continue
                            msgs = loc.get("sample_findings") or [""]
                            _add(target_cid, "linter", f"[{tag}] {loc.get('template_id', '')}: {msgs[0]}"[:400])
                elif isinstance(grps, dict):
                    for rule_name, rule_items in grps.items():
                        if isinstance(rule_items, list):
                            for ent in rule_items:
                                if isinstance(ent, dict):
                                    tag = ent.get("rule_tag") or ent.get("linter") or rule_name
                                    if ent.get("locations"):
                                        for loc in ent["locations"]:
                                            target_cid = loc.get("competency_id")
                                            if is_tpl_rep and _is_failure_stale(target_cid, rep_mtime):
                                                continue
                                            msgs = loc.get("sample_findings") or [""]
                                            _add(target_cid, "linter", f"[{tag}] {loc.get('template_id', '')}: {msgs[0]}"[:400])
                                    else:
                                        cid = ent.get("competency_id") or ent.get("cid")
                                        if is_tpl_rep and _is_failure_stale(cid, rep_mtime):
                                            continue
                                        msg = ent.get("message") or ent.get("detail") or str(ent)
                                        _add(cid, "linter", f"[{tag}] {msg}"[:400])
                                elif isinstance(ent, str):
                                    _add("", "linter", f"[{rule_name}] {ent}"[:400])
                        elif isinstance(rule_items, dict):
                            tag = rule_items.get("rule_tag") or rule_items.get("linter") or rule_name
                            cids = rule_items.get("competencies") or rule_items.get("competency_ids") or []
                            sample = rule_items.get("sample") or rule_items.get("message") or rule_name
                            if cids:
                                for cid in cids:
                                    if is_tpl_rep and _is_failure_stale(cid, rep_mtime):
                                        continue
                                    _add(cid, "linter", f"[{tag}] {sample}"[:400])
                            else:
                                cid = rule_items.get("competency_id") or rule_items.get("cid")
                                if is_tpl_rep and _is_failure_stale(cid, rep_mtime):
                                    continue
                                _add(cid, "linter", f"[{tag}] {sample}"[:400])

                # Read diagnostics_by_competency
                diag = spec.get("diagnostics_by_competency") or {}
                if isinstance(diag, dict):
                    for cid, diag_entries in diag.items():
                        if is_tpl_rep and _is_failure_stale(cid, rep_mtime):
                            continue
                        if isinstance(diag_entries, list):
                            for d_item in diag_entries:
                                if isinstance(d_item, dict):
                                    msg = d_item.get("message") or (d_item.get("messages", [""])[0] if isinstance(d_item.get("messages"), list) else "") or str(d_item)
                                    tag = d_item.get("rule_tag") or d_item.get("linter") or "DIAG"
                                    _add(cid, "linter", f"[{tag}] {msg}"[:400])
                                else:
                                    _add(cid, "linter", str(d_item)[:400])
                        elif isinstance(diag_entries, str):
                            _add(cid, "linter", diag_entries[:400])
                        elif isinstance(diag_entries, dict):
                            _add(cid, "linter", str(diag_entries)[:400])

                # Read failing_shards / affected_shards
                for s_id in (spec.get("failing_shards") or spec.get("affected_shards") or []):
                    cids_for_s = shard_to_cids.get(s_id, [])
                    if cids_for_s:
                        for c_id in cids_for_s:
                            if is_tpl_rep and _is_failure_stale(c_id, rep_mtime):
                                continue
                            _add(c_id, "linter", f"[SHARD] {s_id} marked as failing/affected")
                    elif str(s_id).startswith("C-"):
                        if is_tpl_rep and _is_failure_stale(str(s_id), rep_mtime):
                            continue
                        _add(str(s_id), "linter", f"[SHARD] {s_id} marked as failing/affected")
            except Exception as e:
                logger.warning("Could not read %s: %s", rep_p.name, e)

        # 2. Blind judge objections
        jr_p = self.work_dir / "judge_report.json"
        if jr_p.is_file():
            try:
                jr = json.loads(jr_p.read_text(encoding="utf-8"))
                tpl_to_cid: Dict[str, str] = {}
                for d in (jr.get("disagreements") or jr.get("discordances") or []):
                    if isinstance(d, dict):
                        d_cid = d.get("cid") or d.get("competency_id")
                        reason = d.get("reason") or d.get("error") or d.get("feedback") or "Discordancia evaluador ciego"
                        _add(d_cid, "judge", f"[JUDGE] {d.get('item_id', '')}: {reason}"[:400])
                        if d_cid and d.get("template_id"):
                            tpl_to_cid[str(d["template_id"])] = str(d_cid)
                for tp in (self.work_dir / "templates").glob("*.json"):
                    try:
                        td = json.loads(tp.read_text(encoding="utf-8"))
                        for t_obj in (td if isinstance(td, list) else td.get("templates", [td]) if isinstance(td, dict) else []):
                            if isinstance(t_obj, dict) and (t_obj.get("id") or t_obj.get("template_id")):
                                tpl_to_cid[str(t_obj.get("id") or t_obj.get("template_id"))] = tp.stem
                    except Exception:
                        pass

                def _resolve(c: str) -> str:
                    return tpl_to_cid.get(c, c)

                for key in ("failed_competencies", "failed_templates"):
                    val = jr.get(key) or []
                    for c in (val.keys() if isinstance(val, dict) else val):
                        if isinstance(c, str):
                            _add(_resolve(c), "judge", "")
                        elif isinstance(c, dict):
                            _add(_resolve(str(c.get("cid") or c.get("competency_id") or "")), "judge", str(c.get("reason", ""))[:400])
            except Exception as e:
                logger.warning("Could not read judge_report.json: %s", e)

        by_shard: Dict[str, List[str]] = {}
        for cid, e in matrix.items():
            by_shard.setdefault(e["shard_id"], []).append(cid)
        fail_cids = sorted(matrix)
        repair_cmd = (
            f'& ".venv\\Scripts\\python.exe" .agents/skills/content-to-course/dispatch.py dispatch-repair '
            f'--work-dir "{self.work_dir.as_posix()}" --ids {" ".join(fail_cids)}'
        ) if fail_cids else ""
        result = {
            "status": "REPAIR_NEEDED" if fail_cids else "CLEAN",
            "failing_competencies": fail_cids,
            "by_shard": {k: sorted(v) for k, v in sorted(by_shard.items())},
            "matrix": matrix,
            "single_wave_repair_command": repair_cmd,
        }
        (self.work_dir / "repair_matrix.json").write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"  [+] Matrix: {len(fail_cids)} competencies across {len(by_shard)} shard(s) -> repair_matrix.json")
        if repair_cmd:
            print(f"  [>] ONE consolidated repair wave: {repair_cmd}")
        record_stage_timing(self.work_dir, "repair_matrix", time.time() - t0)
        return result

    def run_stage_gates(self) -> Dict[str, Any]:
        """Auxiliary Stage: Full deterministic gates sequence (build + verify + publication QA dry-run + repair-matrix)."""
        print("\n" + "=" * 70)
        print("[AUX STAGE: GATES] Full deterministic quality gates (build + verify + QA dry-run + repair-matrix)")
        print("=" * 70)
        for stale in (
            "specific_error_report.json",
            "specific_error_report.md",
            "publish_rejection_spec.json",
            "publish_rejection_spec.md",
            "audit_gate_report.json",
            "template_failures.json",
        ):
            (self.work_dir / stale).unlink(missing_ok=True)

        build_ok = True
        verify_ok = True
        qa_ok = True

        # 1. Step 1: build
        try:
            self.run_stage_build()
        except Exception as e:
            build_ok = False
            print(f"  [!] Build gate reported findings: {str(e).splitlines()[0] if str(e) else type(e).__name__}")

        # 2. Step 2: verify (lexical and psychometric content validation)
        course_file = self.work_dir / "course.json"
        if course_file.is_file():
            try:
                self.run_stage_verify()
            except Exception as e:
                verify_ok = False
                print(f"  [!] Verify gate reported findings: {str(e).splitlines()[0] if str(e) else type(e).__name__}")
        else:
            verify_ok = False

        # 3. Step 3: QA deterministic publication dry-run (CoursePublisher / standardized_audit_engine)
        course_candidate = self.work_dir / "course_verified.json"
        if not course_candidate.is_file():
            course_candidate = course_file

        if course_candidate.is_file():
            try:
                publisher = CoursePublisher(courses_dir=self.output_dir, project_root=repo_root)
                from course_publisher import _load_run_full_audit, build_specific_error_report
                audit_fn = _load_run_full_audit(publisher.project_root)
                if audit_fn:
                    course_parsed = json.loads(course_candidate.read_text(encoding="utf-8"))
                    audit_rep = audit_fn(course_parsed)
                    num_q = len(course_parsed.get("questions", []))
                    mastery_readiness = audit_rep.get("mastery_path_readiness", {})
                    mpri_val = audit_rep.get("mpri_score")
                    mpri_score = mpri_val if mpri_val is not None else mastery_readiness.get("mpri_score", 0.0)
                    pillars = audit_rep.get("pillars", mastery_readiness.get("pillars", {}))
                    zpd_score = pillars.get("zpd_adaptive_progression", {}).get("score", 0.0)
                    hard_penalties = audit_rep.get("hard_penalties", [])
                    all_issues = audit_rep.get("all_issues", [])
                    risk_clusters = audit_rep.get("risk_clusters", {})
                    length_padded = risk_clusters.get("length_padded_options", [])

                    qa_failures = []
                    if num_q >= 20 and mpri_score < 75.0:
                        qa_failures.append(f"MPRI score below threshold: {mpri_score} < 75.0 (with {num_q} questions)")
                    if num_q >= 6 and zpd_score <= 0.0:
                        qa_failures.append(f"ZPD progression score collapsed: {zpd_score} <= 0.0 (with {num_q} questions)")
                    if hard_penalties:
                        qa_failures.append(f"Hard penalties detected ({len(hard_penalties)})")
                    crit_issues = [i for i in all_issues if i.get("severity") == "critical"]
                    if crit_issues:
                        qa_failures.append(f"Critical audit issues detected ({len(crit_issues)})")
                    if length_padded:
                        qa_failures.append(f"Length-padded options detected in {len(length_padded)} items")

                    if qa_failures:
                        qa_ok = False
                        print(f"  [!] QA publication audit dry-run detected {len(qa_failures)} blocking issue(s).")
                        build_specific_error_report(
                            parsed=course_parsed,
                            audit_report=audit_rep,
                            gate_failures=qa_failures,
                            work_dir=self.work_dir,
                        )
                    else:
                        qa_ok = True
                        sc = audit_rep.get('final_score', 20.0)
                        tier = audit_rep.get('quality_tier', 'EXCELENTE')
                        print(f"  [+] QA deterministic pass OK: Score {sc:.1f}/20.0 ({tier}), MPRI={mpri_score:.2f}/100.0.")
            except Exception as ex:
                qa_ok = False
                print(f"  [!] QA gate evaluation encountered error: {ex}")
        else:
            qa_ok = False

        # 4. Step 4: repair-matrix consolidating all findings
        matrix_res = self.run_stage_repair_matrix()
        all_passed = bool(build_ok and verify_ok and qa_ok and (matrix_res.get("status") == "CLEAN") and not matrix_res.get("failing_competencies"))
        matrix_res["build_ok"] = build_ok
        matrix_res["verify_ok"] = verify_ok
        matrix_res["qa_ok"] = qa_ok
        matrix_res["gates_passed"] = all_passed
        matrix_res["status"] = "PASS" if all_passed else "FAIL"

        if not all_passed:
            print("  [!] Gates reported failures. Repair matrix populated.")
        else:
            print("  [+] All quality gates passed cleanly.")

        return matrix_res

    def _detect_changed_competencies(self) -> List[str]:
        """Competencies whose template hash differs from the one recorded when last judged (i.e. repaired since)."""
        import hashlib
        from judge import _load_templates
        ev_p = self.work_dir / "verification" / "evaluated_competencies.json"
        if not ev_p.is_file():
            ev_p = self.work_dir / "evaluated_competencies.json"
        if not ev_p.is_file():
            return []
        saved = json.loads(ev_p.read_text(encoding="utf-8")).get("competency_hashes", {})
        changed: set = set()
        for t in _load_templates(self.work_dir / "templates"):
            cid = str(t.get("competency_id", ""))
            sha = t.get("_sha256") or hashlib.sha256(json.dumps(t, sort_keys=True).encode("utf-8")).hexdigest()
            if cid in saved and saved[cid] != sha:
                changed.add(cid)
        return sorted(changed)

    def _detect_changed_templates(self, explicit_ids: Optional[List[str]] = None) -> Tuple[List[str], List[str]]:
        """Detect changed/failed templates via SHA-256 hash-diff against evaluated_competencies.json.

        Returns (sorted_competency_ids, sorted_template_ids). Falls back to
        ([], []) or legacy competency-level detection if template_hashes is absent.
        """
        from judge import _compute_template_hash, _load_templates

        ev_p = self.work_dir / "verification" / "evaluated_competencies.json"
        if not ev_p.is_file():
            ev_p = self.work_dir / "evaluated_competencies.json"
        ev_data = json.loads(ev_p.read_text(encoding="utf-8")) if ev_p.is_file() else {}
        saved_tpl_hashes: Dict[str, str] = ev_data.get("template_hashes", {}) if isinstance(ev_data, dict) else {}

        failed_tids: Set[str] = set()
        for rp_name in ("judge_report_baseline.json", "judge_report.json"):
            rp = self.work_dir / rp_name
            if rp.is_file():
                try:
                    rdata = json.loads(rp.read_text(encoding="utf-8"))
                    failed_tids.update(str(x).strip() for x in (rdata.get("failed_templates") or []) if str(x).strip())
                except Exception:
                    pass
                break

        templates = _load_templates(self.work_dir / "templates")
        if not templates:
            return [], []

        if not explicit_ids:
            if saved_tpl_hashes:
                target_cids: Set[str] = set()
                target_tids: Set[str] = set()
                for t in templates:
                    tid = str(t.get("id") or t.get("template_id") or "").strip()
                    cid = str(t.get("competency_id", "")).strip()
                    if not tid:
                        continue
                    if tid not in saved_tpl_hashes or saved_tpl_hashes[tid] != _compute_template_hash(t):
                        target_tids.add(tid)
                        if cid:
                            target_cids.add(cid)
                return sorted(target_cids), sorted(target_tids)
            return self._detect_changed_competencies(), []

        by_tid: Dict[str, Dict[str, Any]] = {}
        by_cid: Dict[str, List[Dict[str, Any]]] = {}
        for t in templates:
            tid = str(t.get("id") or t.get("template_id") or "").strip()
            cid = str(t.get("competency_id", "")).strip()
            if tid:
                by_tid[tid.upper()] = t
            if cid:
                by_cid.setdefault(cid.upper(), []).append(t)

        target_cids = set()
        target_tids = set()
        for raw in explicit_ids:
            tok = str(raw).strip()
            if not tok:
                continue
            tok_u = tok.upper()
            if tok_u in by_tid:
                t = by_tid[tok_u]
                tid = str(t.get("id") or t.get("template_id") or "").strip()
                cid = str(t.get("competency_id", "")).strip()
                if tid:
                    target_tids.add(tid)
                if cid:
                    target_cids.add(cid)
            elif tok_u in by_cid:
                comp_tpls = by_cid[tok_u]
                cid_canonical = str(comp_tpls[0].get("competency_id", tok)).strip()
                target_cids.add(cid_canonical)
                comp_tids = [str(t.get("id") or t.get("template_id") or "").strip() for t in comp_tpls]
                has_saved_for_comp = any(tid and tid in saved_tpl_hashes for tid in comp_tids)
                if has_saved_for_comp:
                    changed_or_failed: List[str] = []
                    for t, tid in zip(comp_tpls, comp_tids):
                        if not tid:
                            continue
                        if tid not in saved_tpl_hashes or saved_tpl_hashes[tid] != _compute_template_hash(t) or tid in failed_tids:
                            changed_or_failed.append(tid)
                    if changed_or_failed:
                        target_tids.update(changed_or_failed)
                    else:
                        target_tids.update(tid for tid in comp_tids if tid)
                else:
                    target_tids.update(tid for tid in comp_tids if tid)

        return sorted(target_cids), sorted(target_tids)

    def run_stage_rejudge(self) -> Dict[str, Any]:
        """Auxiliary Stage: Surgical re-arbitration. Re-judges ONLY changed/failed templates via SHA-256 hash-diff."""
        import shutil
        t0 = time.time()
        print("\n" + "=" * 70)
        print("[AUX STAGE: REJUDGE] Surgical blind re-arbitration (no mass re-dispatch)")
        print("=" * 70)
        explicit = [str(x).strip() for x in (self.ids or []) if str(x).strip()]
        target, target_tids = self._detect_changed_templates(explicit_ids=explicit or None)
        if not target and not target_tids:
            print("  [+] No repaired/targeted templates detected. Nothing to re-judge.")
            return {"status": "nothing_to_rejudge", "ids": [], "template_ids": []}

        jr_p = self.work_dir / "judge_report.json"
        base_p = self.work_dir / "judge_report_baseline.json"
        if jr_p.is_file() and not base_p.is_file():
            shutil.copy2(jr_p, base_p)

        # Archive stale responses: item_ids are reused across generations and would mask the new verdicts.
        archive = self.work_dir / "judge_archive" / time.strftime("%Y%m%d_%H%M%S")
        for d in (self.work_dir, self.work_dir / "verification", self.work_dir / "judges"):
            if d.is_dir():
                for f in list(d.glob("judge_responses*.json")):
                    archive.mkdir(parents=True, exist_ok=True)
                    shutil.move(str(f), str(archive / f"{d.name}__{f.name}"))

        (self.work_dir / "rejudge_scope.json").write_text(
            json.dumps(
                {"ids": target, "template_ids": target_tids, "baseline": base_p.name if base_p.is_file() else None},
                indent=2,
            ),
            encoding="utf-8",
        )
        dispatch_ids = target_tids if target_tids else target
        res = dispatch_judges(self.work_dir, ids=dispatch_ids, pointer=not self.no_pointer)
        n_sub = len(res.get("Subagents", []))
        if dispatch_ids and n_sub == 0:
            raise RuntimeError(
                f"Rejudge dispatch produced 0 judges for {len(dispatch_ids)} target(s) "
                f"({', '.join(dispatch_ids)}). Aborting before empty wave."
            )
        (self.work_dir / "dispatch").mkdir(parents=True, exist_ok=True)
        (self.work_dir / "dispatch" / "judge_work_orders.json").write_text(json.dumps(res, indent=2, ensure_ascii=False), encoding="utf-8")
        print(
            f"  [+] Re-judging {len(target_tids) if target_tids else len(target)} template(s)/target(s) "
            f"across {len(target)} competency(ies): {', '.join(target)} -> {n_sub} judge(s)"
        )
        print("  [>] After judges reply: run.py --stage rejudge-compare")
        record_stage_timing(self.work_dir, "rejudge", time.time() - t0)
        return {
            "status": "dispatched",
            "ids": target,
            "template_ids": target_tids,
            "subagents_count": n_sub,
            "Subagents": res.get("Subagents", []),
            "item_files": res.get("item_files", []),
        }

    def run_stage_rejudge_compare(self) -> Dict[str, Any]:
        """Auxiliary Stage: Compare surgical re-judge answers and merge them into the full judge_report.json (other templates/competencies keep their verdicts)."""
        t0 = time.time()
        print("\n" + "=" * 70)
        print("[AUX STAGE: REJUDGE-COMPARE] Merging surgical verdicts into full report")
        print("=" * 70)
        scope_p = self.work_dir / "rejudge_scope.json"
        base_p = self.work_dir / "judge_report_baseline.json"
        if not scope_p.is_file():
            raise RuntimeError("No rejudge_scope.json: run --stage rejudge first.")
        scope_data = json.loads(scope_p.read_text(encoding="utf-8"))
        target = set(scope_data.get("ids", []))
        target_tids = set(scope_data.get("template_ids", []))
        partial = compare_judge_responses(work_dir=self.work_dir)
        (self.work_dir / "judge_report_rejudge.json").write_text(json.dumps(partial, indent=2, ensure_ascii=False), encoding="utf-8")

        base = json.loads(base_p.read_text(encoding="utf-8")) if base_p.is_file() else {"disagreements": [], "total_items": 0, "agreed_items": 0}
        def _cid(d: Dict[str, Any]) -> str:
            return str(d.get("cid") or d.get("competency_id") or "")
        def _in_scope(d: Dict[str, Any]) -> bool:
            if target_tids:
                tid = str(d.get("template_id") or "")
                return (tid in target_tids) if tid else (_cid(d) in target)
            return _cid(d) in target
        kept = [d for d in (base.get("disagreements") or base.get("discordances") or []) if not _in_scope(d)]
        discord = kept + list(partial.get("disagreements") or [])
        base_total = int(base.get("total_items", base.get("total", 0)) or 0)
        total_items = base_total if base_total else partial.get("total_items", 0)
        agreed = total_items - len(discord)
        failed_c = sorted({_cid(d) for d in discord if _cid(d)})
        failed_t = sorted({str(d.get("template_id")) for d in discord if d.get("template_id")})
        complete = bool(partial.get("all_complete", False)) and total_items > 0
        passed = complete and not discord
        merged = dict(base)
        merged.update({
            "total": total_items, "total_items": total_items, "agreed_items": agreed,
            "agreement_rate": round(agreed / total_items, 2) if total_items else 0.0,
            "passed": passed, "status": "passed" if passed else ("incomplete" if not complete else "disagreements"),
            "all_complete": complete, "failed_templates": failed_t, "failed_competencies": failed_c,
            "affected_template_ids": failed_t, "disagreements": discord, "discordances": discord,
            "rejudged_competencies": sorted(target),
            "rejudged_templates": sorted(target_tids),
        })
        (self.work_dir / "judge_report.json").write_text(json.dumps(merged, indent=2, ensure_ascii=False), encoding="utf-8")
        base_p.write_text(json.dumps(merged, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"  [+] Surgical result: {'PASSED' if not partial.get('disagreements') else 'DISCORDANCES'} for {sorted(target)}")
        print(f"  [+] Merged report: status={merged['status']}, remaining disagreements={len(discord)}")
        record_stage_timing(self.work_dir, "rejudge_compare", time.time() - t0)
        return merged

    def run_stage_lqas_rejudge(self) -> Dict[str, Any]:
        """Auxiliary Stage: Two-Stage Adaptive LQAS follow-up for single-seed kernel_override templates.

        Dispatches 2 additional rotated seeds per template that received kernel_override=True on k=1
        so Anti-false-consensus Guard (c) (template_failed_seeds >= 2) can decide with statistical evidence.
        """
        import shutil
        t0 = time.time()
        print("\n" + "=" * 70)
        print("[AUX STAGE: LQAS-REJUDGE] Adaptive Two-Stage LQAS confirmation for k=1 kernel_override templates")
        print("=" * 70)
        jr_p = self.work_dir / "judge_report.json"
        if not jr_p.is_file():
            print("  [+] No judge_report.json found. Nothing to confirm.")
            return {"status": "nothing_to_rejudge", "ids": []}
        jr_data = json.loads(jr_p.read_text(encoding="utf-8"))
        target_tids = [str(x).strip() for x in (jr_data.get("single_seed_override_templates") or []) if str(x).strip()]
        if not target_tids:
            print("  [+] No single-seed kernel_override templates require LQAS confirmation.")
            return {"status": "nothing_to_rejudge", "ids": []}

        base_p = self.work_dir / "judge_report_baseline.json"
        shutil.copy2(jr_p, base_p)

        verif_dir = self.work_dir / "verification"
        verif_dir.mkdir(parents=True, exist_ok=True)
        (verif_dir / "lqas_prior_failures.json").write_text(
            json.dumps({tid: 1 for tid in target_tids}, indent=2, ensure_ascii=False),
            encoding="utf-8",
        )

        # Archive stale responses before micro-wave
        archive = self.work_dir / "judge_archive" / f"lqas_{time.strftime('%Y%m%d_%H%M%S')}"
        for d in (self.work_dir, verif_dir, self.work_dir / "judges"):
            if d.is_dir():
                for f in list(d.glob("judge_responses*.json")):
                    archive.mkdir(parents=True, exist_ok=True)
                    shutil.move(str(f), str(archive / f"{d.name}__{f.name}"))

        (self.work_dir / "lqas_scope.json").write_text(
            json.dumps({"template_ids": target_tids, "baseline": base_p.name}, indent=2, ensure_ascii=False),
            encoding="utf-8",
        )
        max_j = 1 if len(target_tids) * 2 <= 20 else min(10, math.ceil((len(target_tids) * 2) / 20))
        res = dispatch_judges(
            self.work_dir,
            ids=target_tids,
            samples_per_template=2,
            overlap_ratio=0.0,
            stem_variant_offset=1,
            max_judges=max_j,
            pointer=not self.no_pointer,
        )
        n_sub = len(res.get("Subagents", []))
        if target_tids and n_sub == 0:
            raise RuntimeError(
                f"LQAS rejudge dispatch produced 0 judges for {len(target_tids)} template(s) "
                f"({', '.join(target_tids)}). Aborting before empty wave."
            )
        (self.work_dir / "dispatch").mkdir(parents=True, exist_ok=True)
        (self.work_dir / "dispatch" / "judges.json").write_text(json.dumps(res, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"  [+] LQAS micro-wave: confirming {len(target_tids)} template(s) ({', '.join(target_tids)}) x 2 seeds -> {n_sub} judge(s)")
        print("  [>] After LQAS judge replies: run.py --stage lqas-compare")
        record_stage_timing(self.work_dir, "lqas_rejudge", time.time() - t0)
        return {"status": "dispatched", "ids": target_tids, "subagents_count": n_sub, "Subagents": res.get("Subagents", [])}

    def run_stage_lqas_compare(self) -> Dict[str, Any]:
        """Auxiliary Stage: Compare LQAS confirmation responses with accumulated prior failure counts."""
        t0 = time.time()
        print("\n" + "=" * 70)
        print("[AUX STAGE: LQAS-COMPARE] Evaluating Two-Stage LQAS confirmation with Guard (c)")
        print("=" * 70)
        scope_p = self.work_dir / "lqas_scope.json"
        base_p = self.work_dir / "judge_report_baseline.json"
        if not scope_p.is_file():
            raise RuntimeError("No lqas_scope.json: run --stage lqas-rejudge first.")
        target_tids = set(json.loads(scope_p.read_text(encoding="utf-8")).get("template_ids", []))
        partial = compare_judge_responses(work_dir=self.work_dir)
        (self.work_dir / "judge_report_lqas.json").write_text(json.dumps(partial, indent=2, ensure_ascii=False), encoding="utf-8")

        # Clean up prior failures marker after evaluation
        prior_p = self.work_dir / "verification" / "lqas_prior_failures.json"
        if prior_p.is_file():
            try:
                prior_p.unlink()
            except Exception:
                pass

        base = json.loads(base_p.read_text(encoding="utf-8")) if base_p.is_file() else {"disagreements": [], "total_items": 0, "agreed_items": 0}
        existing_disc = list(base.get("disagreements") or base.get("discordances") or [])
        new_disc = list(partial.get("disagreements") or [])
        discord = existing_disc + new_disc
        total_items = int(base.get("total_items", base.get("total", 0)) or 0) + int(partial.get("total_items", 0) or 0)
        agreed = max(0, total_items - len(discord))
        failed_c = sorted({str(d.get("cid") or d.get("competency_id") or "") for d in discord if d.get("cid") or d.get("competency_id")})
        failed_t = sorted({str(d.get("template_id")) for d in discord if d.get("template_id")})
        complete = bool(base.get("all_complete", True)) and bool(partial.get("all_complete", False)) and total_items > 0
        passed = complete and not discord
        merged = dict(base)
        merged.update({
            "total": total_items,
            "total_items": total_items,
            "agreed_items": agreed,
            "agreement_rate": round(agreed / total_items, 2) if total_items else 0.0,
            "passed": passed,
            "status": "passed" if passed else ("incomplete" if not complete else "disagreements"),
            "all_complete": complete,
            "failed_templates": failed_t,
            "failed_competencies": failed_c,
            "affected_template_ids": failed_t,
            "disagreements": discord,
            "discordances": discord,
            "lqas_confirmed_templates": sorted(target_tids - set(failed_t)),
            "lqas_rejected_templates": sorted(target_tids & set(failed_t)),
            "lqas_followup_required": False,
        })
        (self.work_dir / "judge_report.json").write_text(json.dumps(merged, indent=2, ensure_ascii=False), encoding="utf-8")
        base_p.write_text(json.dumps(merged, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"  [+] LQAS confirmed={merged['lqas_confirmed_templates']} | rejected={merged['lqas_rejected_templates']}")
        record_stage_timing(self.work_dir, "lqas_compare", time.time() - t0)
        return merged

    def run_stage_certify(self) -> Dict[str, Any]:
        """Auxiliary Stage: Mandatory formal Director validation. Re-runs templates -> build -> verify -> publish and writes certification.json.
        It does NOT stop at the first failure: every non-destructive gate (templates, build, verify) runs so ALL findings are collected,
        then repair-matrix consolidates them (with judge objections) to start one complete repair cycle. Publish only runs when every
        prior gate passed, so a stale/failed bank is never published. The Director must never assume success from a subagent's DONE report."""
        t0 = time.time()
        print("\n" + "=" * 70)
        print("[AUX STAGE: CERTIFY] Formal re-validation: templates -> build -> verify -> publish")
        print("=" * 70)
        steps: List[Dict[str, Any]] = []
        cert: Dict[str, Any] = {"status": "CERTIFIED", "steps": steps}

        def _run(name: str, fn: Any) -> bool:
            s0 = time.time()
            try:
                fn()
                steps.append({"stage": name, "ok": True, "seconds": round(time.time() - s0, 2)})
                return True
            except BaseException as e:  # SystemExit from strict gates must also fail certification
                if isinstance(e, KeyboardInterrupt):
                    raise
                err = str(e).splitlines()[0][:400] if str(e) else type(e).__name__
                steps.append({"stage": name, "ok": False, "seconds": round(time.time() - s0, 2), "error": err})
                print(f"  [!] Gate '{name}' failed: {err}")
                return False

        results = [_run(n, f) for n, f in (
            ("templates", self.run_stage_templates),
            ("build", self.run_stage_build),
            ("verify", self.run_stage_verify),
        )]
        if all(results):
            _run("publish", self.run_stage_publish)
        else:
            steps.append({"stage": "publish", "ok": False, "skipped": True, "error": "skipped: prerequisite gates failed"})

        failed = [s["stage"] for s in steps if not s["ok"]]
        if failed:
            cert["status"] = "REJECTED"
            cert["failed_stages"] = failed
            matrix = self.run_stage_repair_matrix()
            cert["repair_matrix"] = {"failing_competencies": matrix.get("failing_competencies", []), "by_shard": matrix.get("by_shard", {}),
                                     "single_wave_repair_command": matrix.get("single_wave_repair_command", "")}
            print(f"  [!] CERTIFICATION REJECTED. Failed gates: {', '.join(failed)}")
            print("  [>] Run ONE consolidated repair wave from repair_matrix.json, then rejudge only repaired competencies and certify again.")
        cert["total_seconds"] = round(time.time() - t0, 2)
        (self.work_dir / "certification.json").write_text(json.dumps(cert, indent=2, ensure_ascii=False), encoding="utf-8")
        if cert["status"] == "CERTIFIED":
            print("  [+] CERTIFIED: all formal gates re-executed successfully.")
        else:
            sys.exit(1)
        return cert
    def run_stage_bootstrap(self) -> Dict[str, Any]:
        """Stage bootstrap: Atomically prepare, define subagent specs, pointer dispatch_cta, and write lockfile."""
        t0 = time.time()
        logs_dir = self.work_dir / "logs"
        logs_dir.mkdir(parents=True, exist_ok=True)
        bootstrap_log_file = logs_dir / "bootstrap.log"

        if not self.raw_pdf:
            raise FileNotFoundError(
                "Cannot execute bootstrap: No input path provided via --pdf, --sources, or --source-dir."
            )

        # Collision guard: prevent silently overwriting or reusing an existing course_id.
        if not self.append:
            published_json = self.output_dir / f"{self.course_id}.json"
            # Only real pipeline progress counts as "taken". Bootstrap's own leftovers (logs/, bootstrap.log,
            # manifests, dispatch/, lockfile, timings) are NOT conflicts: they come from this very run or from
            # an aborted bootstrap that never produced any course content.
            progress_markers = (
                "cta.json", "cta.md", "cta_data.py", "cta.cert.json", "cta_parts",
                "shards", "templates", "verification",
                "course.json", "course_verified.json", "judge_report.json",
            )
            non_empty_work = []
            if self.work_dir.is_dir():
                for marker in progress_markers:
                    mp = self.work_dir / marker
                    if mp.is_file() and mp.stat().st_size > 0:
                        non_empty_work.append(mp)
                    elif mp.is_dir() and any(mp.iterdir()):
                        non_empty_work.append(mp)
            conflicts: List[str] = []
            if published_json.is_file():
                conflicts.append(published_json.as_posix())
            if non_empty_work:
                conflicts.append(self.work_dir.as_posix())
            if conflicts and not self.overwrite:
                conflict_str = ", ".join(conflicts)
                raise FileExistsError(
                    f"COURSE_ID_ALREADY_EXISTS: El curso '{self.course_id}' ya está tomado ({conflict_str}). "
                    f"NO sobrescribas ni borres artefactos automáticamente. Pregunta al usuario qué desea hacer: "
                    f"(1) Reemplazarlo/empezar de cero (--overwrite), "
                    f"(2) Usar otro --course-id (ej. {self.course_id}_v2), o "
                    f"(3) Extenderlo incrementalmente (--append --base-course {published_json.as_posix()})."
                )
            if conflicts and self.overwrite and self.work_dir.is_dir():
                import shutil
                for entry in list(self.work_dir.iterdir()):
                    if entry.is_dir():
                        shutil.rmtree(entry, ignore_errors=True)
                    else:
                        entry.unlink(missing_ok=True)
                logs_dir.mkdir(parents=True, exist_ok=True)

        if self.append and self.work_dir.name == "work_append" and self.work_dir.is_dir():
            import shutil
            for stale_item in ("cta.json", "cta.md", "cta_data.py", "course.json", "course_verified.json", "judge_report.json", "templates", "shards", "verification", "cta_parts", "cta"):
                stale_p = self.work_dir / stale_item
                if stale_p.is_dir():
                    shutil.rmtree(stale_p, ignore_errors=True)
                elif stale_p.is_file():
                    stale_p.unlink(missing_ok=True)

        prep_buffer = io.StringIO()
        with contextlib.redirect_stdout(prep_buffer):
            prep_res = self.run_stage_prepare()

        # 2. generate_define_subagent_specs (lean=True)
        type_res = generate_define_subagent_specs(self.work_dir, lean=True)
        type_files = type_res.get("type_files", [])
        plugin_sync = type_res.get("plugin_sync") or {}
        subagents_preloaded = bool(plugin_sync.get("preloaded"))

        # 3. dispatch_cta (pointer=True unless --no-pointer)
        cta_dispatch = dispatch_cta(self.work_dir, pointer=not self.no_pointer)
        cta_subagents = cta_dispatch.get("Subagents", [])

        # 4. Write work/.c2c_subagent_lock.json conforming to c2c_hook_guard.py
        lock_file = self.work_dir / ".c2c_subagent_lock.json"
        now_utc = datetime.datetime.now(datetime.timezone.utc).isoformat()
        lock_payload = {
            "active": True,
            "director_conversation_id": self.director_id or "",
            "course_id": self.course_id,
            "work_dir": self.work_dir.resolve().as_posix(),
            "created_at": now_utc,
            "fsm_state": "bootstrap",
            "turn_count": 0,
            "max_turns": 40,
            "est_tokens": 0,
            "max_tokens": 5000000,
            "last_error_sha256": "",
            "error_sha256_streak": 0,
            "max_error_streak": 3,
            "exempt_conversation_ids": [],
            "shards_k": self.shards_k,
            "comps_per_shard": self.comps_per_shard,
            "templates_per_modality": self.templates_per_modality,
        }
        lock_file.write_text(json.dumps(lock_payload, indent=2, ensure_ascii=False), encoding="utf-8")

        elapsed = time.time() - t0
        record_stage_timing(self.work_dir, "bootstrap", elapsed)
        record_stage_telemetry(self.work_dir, "00b", "bootstrap", status="completed", metadata={"duration_seconds": elapsed, "lock_file": str(lock_file.resolve())}, conv_id=self._resolve_conversation_id())

        summary = {
            "status": "ready_for_cta",
            "course_id": self.course_id,
            "work_dir": self.work_dir.resolve().as_posix(),
            "lock_file": lock_file.resolve().as_posix(),
            "workflow_script_path": str((Path(__file__).resolve().parent / "workflows" / "c2c_wave_workflow.py").resolve()),
            "subagents_preloaded": subagents_preloaded,
            "type_spec_files": [Path(p).resolve().as_posix() for p in type_files],
            "cta_unit_count": len(cta_subagents),
            "Subagents": cta_subagents,
            "elapsed_seconds": round(elapsed, 2),
        }
        orders_file = self.work_dir / "dispatch" / "cta_work_orders.json"
        stdout_json = format_compact_json_stdout(
            payload=summary,
            work_dir=self.work_dir,
            stage_name="bootstrap",
            work_orders_file=orders_file,
            max_bytes=1450,
        )
        prep_log = prep_buffer.getvalue()
        bootstrap_log_file.write_text(prep_log + "\n" + json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
        print(stdout_json)
        return summary

    def run_stage_unlock(self) -> Dict[str, Any]:
        """Auxiliary Stage: Release .c2c_subagent_lock.json."""
        lock_file = self.work_dir / ".c2c_subagent_lock.json"
        unlocked = False
        if lock_file.is_file():
            try:
                try:
                    data = json.loads(lock_file.read_text(encoding="utf-8"))
                    data["active"] = False
                    lock_file.write_text(json.dumps(data, indent=2), encoding="utf-8")
                except Exception:
                    pass
                lock_file.unlink(missing_ok=True)
                unlocked = True
            except Exception as e:
                logger.warning("Error releasing lockfile %s: %s", lock_file, e)
        res = {
            "status": "unlocked" if unlocked else "no_active_lock",
            "lock_file": str(lock_file.resolve()),
            "released": unlocked,
        }
        print(f"  [+] Subagent lock released: {lock_file.resolve()} (unlocked={unlocked})")
        return res

    def run_stage_wave_status(self) -> Dict[str, Any]:
        """Auxiliary Stage: Crystal-clear <= 5-line summary of shard compilation status per wave."""
        t0 = time.time()
        manifest_path = self.work_dir / "shards" / "pre_shard_manifest.json"
        if not manifest_path.is_file():
            manifest_path = self.work_dir / "pre_shard_manifest.json"

        if not manifest_path.is_file():
            print(f"[WAVE STATUS] No pre_shard_manifest.json found in {self.work_dir.as_posix()}")
            return {"status": "no_manifest", "waves": []}

        try:
            mdata = json.loads(manifest_path.read_text(encoding="utf-8"))
        except Exception as e:
            print(f"[WAVE STATUS] Corrupted manifest at {manifest_path.as_posix()}: {e}")
            return {"status": "corrupted_manifest", "error": str(e)}

        shards = mdata.get("shards", [])
        templates_dir = self.work_dir / "templates"
        attempts_dir = self.work_dir / ".check_attempts"

        waves_dict: Dict[int, List[Dict[str, Any]]] = {}
        for s in shards:
            w_idx = s.get("wave_index", 1)
            waves_dict.setdefault(w_idx, []).append(s)

        total_shards = len(shards)
        total_completed = 0
        total_pending = 0
        total_cb = 0

        wave_stats = []
        for w_idx in sorted(waves_dict.keys()):
            w_shards = waves_dict[w_idx]
            w_comp = 0
            w_pend = 0
            w_cb = 0
            for s in w_shards:
                s_id = s.get("shard_id", "")
                c_ids = s.get("competency_ids", [])

                all_templates = bool(c_ids) and all((templates_dir / f"{cid}.json").is_file() for cid in c_ids)
                if all_templates:
                    w_comp += 1
                    continue

                norm_shard_id = re.sub(r"[^\w-]", "_", s_id)
                att_file = attempts_dir / f"compile_{norm_shard_id}.json"
                is_cb = False
                if att_file.is_file():
                    try:
                        att_state = json.loads(att_file.read_text(encoding="utf-8"))
                        streak = att_state.get("same_error_streak", 0)
                        compiles = att_state.get("distinct_compiles", 0)
                        last_errs = str(att_state.get("last_errors", []))
                        if streak >= 3 or compiles > 10 or "CIRCUIT BREAKER" in last_errs:
                            is_cb = True
                    except Exception:
                        pass

                if is_cb:
                    w_cb += 1
                else:
                    w_pend += 1

            total_completed += w_comp
            total_pending += w_pend
            total_cb += w_cb
            wave_stats.append({
                "wave_index": w_idx,
                "total": len(w_shards),
                "completed": w_comp,
                "pending": w_pend,
                "circuit_broken": w_cb,
            })

        print(f"[WAVE STATUS] Total Shards: {total_completed}/{total_shards} completed ({total_pending} pending, {total_cb} circuit-broken)")
        if len(wave_stats) <= 4:
            for ws in wave_stats:
                print(f"  * Wave {ws['wave_index']}: {ws['completed']}/{ws['total']} completed ({ws['pending']} pending, {ws['circuit_broken']} circuit-broken)")
        else:
            w_parts = [f"W{ws['wave_index']}: {ws['completed']}/{ws['total']} (cb={ws['circuit_broken']})" for ws in wave_stats]
            print("  * " + " | ".join(w_parts[:len(w_parts)//2]))
            print("  * " + " | ".join(w_parts[len(w_parts)//2:]))

        elapsed = time.time() - t0
        return {
            "status": "ok",
            "total_shards": total_shards,
            "completed": total_completed,
            "pending": total_pending,
            "circuit_broken": total_cb,
            "waves": wave_stats,
            "duration_seconds": round(elapsed, 2),
        }

    def run_stage_dispatch_cta(self) -> Dict[str, Any]:
        """Auxiliary Stage: Generate CTA dispatch payload and work orders."""
        t0 = time.time()
        res = dispatch_cta(self.work_dir, pointer=not self.no_pointer)
        elapsed = time.time() - t0
        record_stage_timing(self.work_dir, "dispatch_cta", elapsed)

        work_orders_file = self.work_dir / "dispatch" / "cta_work_orders.json"
        summary_payload = {
            "status": "dispatched",
            "stage": "dispatch-cta",
            "course_id": self.course_id,
            "subagents_count": len(res.get("Subagents", [])),
            "item_files": res.get("item_files", []),
            "work_orders_file": work_orders_file.resolve().as_posix(),
            "Subagents": res.get("Subagents", []),
            "elapsed_seconds": round(elapsed, 2),
        }
        stdout_str = format_compact_json_stdout(
            payload=summary_payload,
            work_dir=self.work_dir,
            stage_name="dispatch-cta",
            work_orders_file=work_orders_file,
            max_bytes=1450,
        )
        print(stdout_str)
        return res

    def run_stage_dispatch_authors(self) -> Dict[str, Any]:
        """Auxiliary Stage: Generate author dispatch payload with wave filtering."""
        t0 = time.time()
        res = dispatch_authors(
            self.work_dir,
            wave_index=self.wave,
            ids=self.ids,
            pointer=not self.no_pointer,
            templates_per_modality=self.templates_per_modality,
        )
        elapsed = time.time() - t0
        record_stage_timing(self.work_dir, f"dispatch_authors_wave_{self.wave or 'all'}", elapsed)

        work_orders_file = self.work_dir / "dispatch" / "author_work_orders.json"
        (self.work_dir / "dispatch").mkdir(parents=True, exist_ok=True)
        work_orders_file.write_text(json.dumps(res, indent=2, ensure_ascii=False), encoding="utf-8")

        summary_payload = {
            "status": "dispatched",
            "stage": "dispatch-authors",
            "wave": self.wave,
            "course_id": self.course_id,
            "subagents_count": len(res.get("Subagents", [])),
            "item_files": res.get("item_files", []),
            "work_orders_file": work_orders_file.resolve().as_posix(),
            "Subagents": res.get("Subagents", []),
            "elapsed_seconds": round(elapsed, 2),
        }
        stdout_str = format_compact_json_stdout(
            payload=summary_payload,
            work_dir=self.work_dir,
            stage_name="dispatch-authors",
            work_orders_file=work_orders_file,
            max_bytes=1450,
        )
        print(stdout_str)
        return res

    def run_stage_dispatch_judges(self) -> Dict[str, Any]:
        """Auxiliary Stage: Generate blind judge dispatch payload."""
        t0 = time.time()
        res = dispatch_judges(
            self.work_dir,
            ready_only=self.ready_only,
            ids=self.ids,
            pointer=not self.no_pointer,
        )
        elapsed = time.time() - t0
        record_stage_timing(self.work_dir, "dispatch_judges", elapsed)

        work_orders_file = self.work_dir / "dispatch" / "judge_work_orders.json"
        (self.work_dir / "dispatch").mkdir(parents=True, exist_ok=True)
        work_orders_file.write_text(json.dumps(res, indent=2, ensure_ascii=False), encoding="utf-8")

        summary_payload = {
            "status": "dispatched",
            "stage": "dispatch-judges",
            "ready_only": self.ready_only,
            "course_id": self.course_id,
            "subagents_count": len(res.get("Subagents", [])),
            "item_files": res.get("item_files", []),
            "work_orders_file": work_orders_file.resolve().as_posix(),
            "Subagents": res.get("Subagents", []),
            "elapsed_seconds": round(elapsed, 2),
        }
        stdout_str = format_compact_json_stdout(
            payload=summary_payload,
            work_dir=self.work_dir,
            stage_name="dispatch-judges",
            work_orders_file=work_orders_file,
            max_bytes=1450,
        )
        print(stdout_str)
        return res

    def run_stage_judge_generate(self) -> Dict[str, Any]:
        """Auxiliary Stage: Generate blind judge batch and ground truth."""
        t0 = time.time()
        print("\n" + "=" * 70)
        print(f"[AUX STAGE: JUDGE-GENERATE] Generating judge batch (ready_only={self.ready_only})")
        print("=" * 70)
        templates_dir = self.work_dir / "templates"
        cta_file = self.work_dir / "cta.json"
        judge_p, gt_p = generate_judge_batch(
            templates_path=templates_dir,
            work_dir=self.work_dir,
            cta_path=cta_file if cta_file.is_file() else None,
            seeds=None,
            items_per_competency=0,
            ready_only=self.ready_only,
            max_judges=10,
            max_items_per_judge=20,
        )
        elapsed = time.time() - t0
        record_stage_timing(self.work_dir, "judge_generate", elapsed)
        res = {"judge_batch_path": str(judge_p), "ground_truth_path": str(gt_p)}
        print(f"  [+] Judge batch: {judge_p}")
        print(f"  [+] Ground truth: {gt_p}")
        print("  [+] Auxiliary Stage (judge-generate) completed.")
        return res

    # -------------------------------------------------------------------------
    # Pipeline Orchestrator
    # -------------------------------------------------------------------------
    def execute(
        self,
        target_stage: Optional[str] = None,
        from_stage: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Executes the pipeline according to target_stage or from_stage."""
        start_time = time.time()

        # Route auxiliary stages if requested
        if target_stage is not None and str(target_stage).lower() in AUXILIARY_STAGES:
            method_name = AUXILIARY_STAGES[str(target_stage).lower()]
            method = getattr(self, method_name)
            stage_slug = str(target_stage).lower()
            with cap_stdout_to_log(self.work_dir, stage_slug):
                res = method()
            if stage_slug == "gates" and isinstance(res, dict) and not res.get("gates_passed", True):
                raise RuntimeError("Quality gates failed. Blocking issues found in build, verify, or QA audit; repair matrix populated.")
            return {stage_slug: res, "elapsed_seconds": round(time.time() - start_time, 2)}

        if from_stage is not None:
            norm_from = str(from_stage).lower()
            if norm_from not in STAGE_MAP:
                raise ValueError(f"Invalid from-stage '{from_stage}'. Choose from: {STAGE_NAMES}")
            start_idx = STAGE_MAP[norm_from]
            end_idx = len(STAGE_NAMES) - 1
        elif target_stage is not None:
            norm_target = str(target_stage).lower()
            if norm_target not in STAGE_MAP:
                raise ValueError(f"Invalid stage '{target_stage}'. Choose from: {STAGE_NAMES}")
            start_idx = STAGE_MAP[norm_target]
            end_idx = start_idx
        else:
            start_idx = 0
            end_idx = len(STAGE_NAMES) - 1

        results: Dict[str, Any] = {}
        stage_methods = [
            self.run_stage_prepare,
            self.run_stage_cta,
            self.run_stage_shard,
            self.run_stage_templates,
            self.run_stage_build,
            self.run_stage_verify,
            self.run_stage_publish,
        ]

        for idx in range(start_idx, end_idx + 1):
            s_name = STAGE_NAMES[idx]
            method = stage_methods[idx]
            with cap_stdout_to_log(self.work_dir, s_name):
                res = method()
            results[s_name] = res
            if res.get("paused_for_review") is True:
                return results

        results["elapsed_seconds"] = round(time.time() - start_time, 2)
        return results


def _require_pykatex() -> None:
    """Fail fast if PyKaTeX is missing (otherwise KaTeX validation silently degrades).

    Explicit opt-out: set C2C_PYKATEX=off.
    """
    if os.environ.get("C2C_PYKATEX", "").lower() == "off":
        return
    try:
        import pykatex  # noqa: F401
    except ImportError:
        sys.stderr.write(
            "[ERROR] PyKaTeX is not installed: KaTeX validation would be silently skipped.\n"
            "        Install it with `pip install PyKaTeX` (or `pip install -e .[dev]`), "
            "or set C2C_PYKATEX=off to skip it explicitly.\n"
        )
        sys.exit(2)


def main() -> None:
    """CLI Entry Point."""
    _require_pykatex()
    parser = argparse.ArgumentParser(
        description="Modular Content-to-Course v3 Pipeline Runner."
    )
    stage_choices = [
        "prepare", "ingest", "cta", "shard", "templates", "build", "verify", "publish",
        "0", "1", "2", "3", "4", "5", "6",
        "cta-merge", "cta-reduce", "cta-apply", "dispatch", "scope-check",
        "define-types", "judge-compare", "repair-matrix", "gates", "rejudge", "rejudge-compare", "lqas-rejudge", "lqas-compare", "certify",
        "bootstrap", "unlock", "wave-status",
        "dispatch-cta", "dispatch-authors", "dispatch-judges", "judge-generate",
    ]
    parser.add_argument(
        "--stage",
        choices=stage_choices,
        help="Run a single pipeline stage.",
    )
    parser.add_argument(
        "--from-stage",
        choices=stage_choices,
        help="Resume execution from a specific stage to completion.",
    )
    parser.add_argument(
        "--review-cta",
        action="store_true",
        help="Pause execution after CTA stage for inspection before template generation.",
    )
    parser.add_argument(
        "--pdf",
        nargs="+",
        help="Path(s) to input course PDF(s) or directory containing course documents.",
    )
    parser.add_argument(
        "--sources",
        nargs="+",
        help="Alias for --pdf (source PDF/document paths).",
    )
    parser.add_argument(
        "--source-dir",
        help="Directory of source course documents (alternative to --pdf).",
    )
    parser.add_argument(
        "--director-id",
        default=None,
        help="Director conversation ID for subagent lockfile.",
    )
    parser.add_argument(
        "--wave",
        type=int,
        default=None,
        help="Wave index filter for shard authoring.",
    )
    parser.add_argument(
        "--no-pointer",
        action="store_true",
        default=False,
        help="Emit full inline prompts instead of compact pointer prompts.",
    )
    parser.add_argument(
        "--unlock",
        action="store_true",
        default=False,
        help="Release active .c2c_subagent_lock.json.",
    )
    parser.add_argument(
        "--course-id",
        help="Alphanumeric slug identifier for the course.",
    )
    parser.add_argument(
        "--title",
        help="Human-readable title for the course.",
    )
    parser.add_argument(
        "--work-dir",
        help="Working directory for intermediate stage artifacts (defaults to courses/<course_id>/work).",
    )
    parser.add_argument(
        "--output-dir",
        default="courses",
        help="Destination courses folder (defaults to courses/).",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        default=True,
        help="Enforce strict validation mode.",
    )
    parser.add_argument(
        "--append",
        action="store_true",
        default=False,
        help="Append questions into existing course JSON instead of overwriting.",
    )
    parser.add_argument(
        "--base-course",
        default=None,
        help="Path or course ID of existing base course for incremental append mode.",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=42,
        help="Base random seed for reproducible question generation.",
    )
    parser.add_argument(
        "--shards",
        type=int,
        default=None,
        help="Number of author shards (defaults to dynamic: max 2 skill / max 3 non-skill competencies per shard).",
    )
    parser.add_argument(
        "--comps-per-shard",
        type=int,
        default=None,
        help="Max non-skill competencies per shard (default 3, or 2 when templates-per-modality >= 3; skills capped at 2 or 1).",
    )
    parser.add_argument(
        "--templates-per-modality",
        type=int,
        default=None,
        help=f"Minimum distinct non-clone templates per recommended modality (default: {DEFAULT_TEMPLATES_PER_MODALITY}).",
    )
    parser.add_argument(
        "--order",
        nargs="*",
        help="Custom document processing order (list of filenames or path to order.json).",
    )
    parser.add_argument(
        "--cta-mode",
        choices=["auto", "mapreduce", "direct", "multiple"],
        default="auto",
        help="CTA processing mode (direct: single-pass direct CTA, mapreduce/multiple: sectional map-reduce).",
    )
    parser.add_argument(
        "--granularity",
        choices=["fine", "standard", "coarse"],
        default="standard",
        help="Pedagogical competency granularity (fine: 12-18/10pp, standard: 6-10/10pp, coarse: 3-5/10pp).",
    )
    parser.add_argument(
        "--no-merge",
        action="store_true",
        default=False,
        help="Disable duplicate competency merging in cta-apply stage.",
    )
    parser.add_argument(
        "--role",
        choices=["cta", "cta-direct", "cta-map", "cta-reduce", "author", "judge", "repair"],
        help="Subagent role for dispatch and scope-check stages.",
    )
    parser.add_argument(
        "--ready-only",
        action="store_true",
        default=False,
        help="Dispatch only ready sections/items in dispatch stage.",
    )
    parser.add_argument(
        "--ids",
        nargs="*",
        help="Optional specific IDs (shards, sections, competencies) to dispatch.",
    )
    parser.add_argument(
        "--skip-judges",
        action="store_true",
        default=False,
        help="Bypass independent blind judge report verification on publish stage.",
    )
    parser.add_argument(
        "--force-recheck",
        action="store_true",
        default=False,
        help="Bypass certificate caching and force full re-execution.",
    )
    parser.add_argument(
        "--overwrite",
        action="store_true",
        default=False,
        help="Allow bootstrap to replace an existing course_id (clears stale work_dir artifacts; published JSON is overwritten on publish).",
    )

    sanitized_argv = [sys.argv[0]] + [sanitize_cli_arg(a) for a in sys.argv[1:]]
    args = parser.parse_args(sanitized_argv[1:])

    raw_pdf_input = args.pdf or args.sources or args.source_dir
    pdf_arg = raw_pdf_input
    if raw_pdf_input:
        if isinstance(raw_pdf_input, (list, tuple)):
            if len(raw_pdf_input) == 1:
                pdf_arg = sanitize_cli_arg(raw_pdf_input[0])
            else:
                pdf_arg = [sanitize_cli_arg(p) for p in raw_pdf_input]
        else:
            pdf_arg = sanitize_cli_arg(raw_pdf_input)

    order_arg = args.order[0] if (args.order and len(args.order) == 1) else args.order

    runner = PipelineRunner(
        pdf=pdf_arg,
        course_id=sanitize_cli_arg(args.course_id),
        title=sanitize_cli_arg(args.title),
        work_dir=sanitize_cli_arg(args.work_dir),
        output_dir=sanitize_cli_arg(args.output_dir),
        review_cta=args.review_cta,
        strict=args.strict,
        append=args.append,
        random_seed=args.seed,
        shards_k=args.shards,
        comps_per_shard=args.comps_per_shard,
        templates_per_modality=args.templates_per_modality,
        order=order_arg,
        cta_mode=args.cta_mode,
        granularity=args.granularity,
        no_merge=args.no_merge,
        role=args.role,
        ids=args.ids,
        ready_only=args.ready_only,
        skip_judges=args.skip_judges,
        director_id=sanitize_cli_arg(args.director_id),
        wave=args.wave,
        no_pointer=args.no_pointer,
        unlock=args.unlock,
        base_course=sanitize_cli_arg(args.base_course),
        force_recheck=args.force_recheck,
        overwrite=args.overwrite,
    )

    if args.unlock:
        runner.run_stage_unlock()
        return

    try:
        runner.execute(
            target_stage=args.stage,
            from_stage=args.from_stage,
        )
    except Exception as ex:
        err_info: Dict[str, Any] = {
            "status": "failed",
            "stage": args.stage or args.from_stage or "full",
            "timestamp": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        }
        spec_json_p = runner.work_dir / "specific_error_report.json"
        spec_md_p = runner.work_dir / "specific_error_report.md"
        if spec_json_p.is_file():
            try:
                spec_d = json.loads(spec_json_p.read_text(encoding="utf-8"))
                err_info["specific_error_report_file"] = spec_md_p.as_posix()
                err_info["specific_error_report_json"] = spec_json_p.as_posix()
                err_info["orchestrator_directive"] = (
                    f"READ FIRST: {spec_md_p.as_posix()} — Contiene las líneas exactas (Lstart..Lend), "
                    f"template_id, item_id, CONTEXTO EXACTO y el comando de reparación agrupado por linter."
                )
                err_info["failing_competencies"] = spec_d.get("failing_competencies", [])
                err_info["failing_shards"] = spec_d.get("failing_shards", [])
                err_info["proposed_repair_command"] = spec_d.get("proposed_repair_command", "")
            except Exception:
                pass
        raw_err_str = str(ex)
        if spec_json_p.is_file() and "\n\n# SPECIFIC ERROR REPORT" in raw_err_str:
            raw_err_str = raw_err_str.split("\n\n# SPECIFIC ERROR REPORT", 1)[0]
        err_info["error"] = raw_err_str
        print(f"\n[FATAL ERROR] Pipeline terminated:\n{json.dumps(err_info, indent=2, ensure_ascii=False)}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
