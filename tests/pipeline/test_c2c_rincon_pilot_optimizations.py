"""Unit tests for P0/P1 pipeline optimizations derived from rincon_atlas_pilot (710adc54)."""

import json
import re
import sys
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parents[2] / ".agents" / "skills" / "content-to-course"
if str(SKILL_ROOT) not in sys.path:
    sys.path.insert(0, str(SKILL_ROOT))

from engine.invariants import check_instance_invariants, validate_katex_syntax
from engine.template_diagnostics import format_invariant_error_diagnostic
from engine.template_validators import validate_template_static_rules
from cta_merge import sanitize_competency_math
import plan_shards as ps


def _make_graph(idx: int) -> dict:
    return {
        "x_range": [0, 5],
        "y_range": [0, 5],
        "x_label": "t",
        "y_label": "x",
        "curves": [{"id": f"c{idx}", "expression": f"{idx} + x"}],
    }


def test_invariants_visual_nivel_b_option_bounds_mc7_and_ms():
    # MC7 visual (Nivel B) accepts 5 options with 'graph'
    vis_mc7 = {
        "interaction_type": "multiple_choice_7_options",
        "stem": "Seleccione la trayectoria correcta para $t \\in [0, 5]$.",
        "options": [
            {
                "content": f"Curva {i}",
                "is_correct": (i == 0),
                "error_rationale": "" if i == 0 else f"Error conceptual en curva {i} para $t={i}$.",
                "graph": _make_graph(i),
            }
            for i in range(5)
        ],
    }
    _, errs = check_instance_invariants(vis_mc7, "multiple_choice_7_options")
    assert not any("MC7" in e and "options" in e for e in errs), errs

    # MC7 text-only still rejects 6 options
    txt_mc7 = {
        "interaction_type": "multiple_choice_7_options",
        "stem": "Calcule el valor de $x$.",
        "options": [
            {
                "content": f"${i + 1}$",
                "is_correct": (i == 0),
                "error_rationale": "" if i == 0 else f"Error al obtener ${i + 1}$.",
            }
            for i in range(6)
        ],
    }
    _, errs = check_instance_invariants(txt_mc7, "multiple_choice_7_options")
    assert any("MC7 requires exactly 7 options (found 6)." in e for e in errs), errs

    # MS visual (Nivel B) accepts 6 options with 'graph'
    vis_ms = {
        "interaction_type": "multiple_select",
        "stem": "Seleccione todas las trayectorias estacionarias.",
        "options": [
            {
                "content": f"Trayectoria {i}",
                "is_correct": (i < 2),
                "error_rationale": "" if i < 2 else f"Trayectoria {i} no cumple la condicion.",
                "graph": _make_graph(i),
            }
            for i in range(6)
        ],
    }
    _, errs = check_instance_invariants(vis_ms, "multiple_select")
    assert not any("MS" in e and "options" in e for e in errs), errs

    # MS text-only still rejects 6 options
    txt_ms = {
        "interaction_type": "multiple_select",
        "stem": "Seleccione todas las afirmaciones verdaderas.",
        "options": [
            {
                "content": f"Afirmacion {i}",
                "is_correct": (i < 2),
                "error_rationale": "" if i < 2 else f"Afirmacion {i} falsa porque viola el modelo.",
            }
            for i in range(6)
        ],
    }
    _, errs = check_instance_invariants(txt_ms, "multiple_select")
    assert any("MS requires exactly 7 options (found 6)." in e for e in errs), errs


def test_tpl_d2_allows_4_distractors_for_visual_mc7():
    declared = {f"D-0{i}" for i in range(1, 7)}
    vis_tpl = {
        "id": "T-V-01",
        "interaction_type": "multiple_choice_7_options",
        "distractor_ids": ["D-01", "D-02", "D-03", "D-04"],
        "stem_variants": ["Seleccione la grafica correcta para $p=@p@$."],
        "generate_py": (
            "def gen(rng):\n"
            "    p = 1\n"
            "    return {'vars': {'p': p}, 'options': [{'graph': {'x_range': [0,1]}}]}\n"
        ),
    }
    errs_vis = []
    validate_template_static_rules(vis_tpl, "V-01", "T-V-01", "multiple_choice_7_options", vis_tpl["generate_py"], "", vis_tpl["distractor_ids"], declared, errs_vis)
    assert not any("TPL-D2" in str(e) for e in errs_vis), errs_vis

    txt_tpl = {
        "id": "T-T-01",
        "interaction_type": "multiple_choice_7_options",
        "distractor_ids": ["D-01", "D-02", "D-03", "D-04"],
        "stem_variants": ["Calcule $p=@p@$."],
        "generate_py": "def gen(rng):\n    return {'vars': {'p': 1}}\n",
    }
    errs_txt = []
    validate_template_static_rules(txt_tpl, "T-01", "T-T-01", "multiple_choice_7_options", txt_tpl["generate_py"], "", txt_tpl["distractor_ids"], declared, errs_txt)
    assert any("TPL-D2" in str(e) for e in errs_txt), errs_txt


def test_format_invariant_error_compacts_300_seeds():
    seeds = [f"seed={s}" for s in range(100, 400)]
    diag = format_invariant_error_diagnostic("C-01", "T-C01-01", seeds, "MS requires exactly 7 options (found 6).")
    s = str(diag)
    assert "semillas 100..399 (300 semillas)" in s
    assert "seed=250" not in s
    assert len(s) < 1200


def test_diag_magic_mult_prose_filter():
    src = (SKILL_ROOT / "engine" / "shard_compiler_steps.py").read_text(encoding="utf-8")
    assert "def _is_prose_dominated_option" in src

    def _is_prose_dominated_option(txt: str) -> bool:
        s = re.sub(r"\$[^$]*\$", " ", str(txt or ""))
        s = re.sub(r"\\[a-zA-Z]+", " ", s)
        s = re.sub(r"\d+(?:\.\d+)?", " ", s)
        words = re.findall(r"[A-Za-zÁÉÍÓÚáéíóúÑñ]{3,}", s)
        return len(words) >= 4

    assert _is_prose_dominated_option("Trayectoria D: incrementa varianza al subir desde $6$ hasta $10$ con deriva.")
    assert not _is_prose_dominated_option("$10.0$")
    assert not _is_prose_dominated_option(r"$P = 10\text{ W}$")


def test_adversarial_nondegenerate_check():
    bad = {
        "interaction_type": "adversarial_break",
        "stem": "El estudiante reporta $0.8$ (frente al valor erróneo $0.8$). Identifique el paso falaz.",
        "adversarial_break": {
            "mode": "find_fallacy",
            "steps": [
                {"id": "S1", "content": "Sea $p=0.9$ y $q=0.1$.", "is_fallacy": False},
                {"id": "S2", "content": "Calcula $1-(p-q)=0.2$.", "is_fallacy": True, "error_rationale": "Falta valor absoluto $|p-q|$."},
                {"id": "S3", "content": "Concluye el resultado.", "is_fallacy": False},
            ],
        },
    }
    _, errs_bad = check_instance_invariants(bad, "adversarial_break")
    assert any("[TPL-ADV-NONDEGENERATE]" in e for e in errs_bad), errs_bad

    good = {
        "interaction_type": "adversarial_break",
        "stem": "El estudiante reporta $0.8$ (frente al valor erróneo $0.4$). Identifique el paso falaz.",
        "adversarial_break": {
            "mode": "find_fallacy",
            "steps": [
                {"id": "S1", "content": "Sea $p=0.1$ y $q=0.3$.", "is_fallacy": False},
                {"id": "S2", "content": "Calcula $1-(p-q)=1.2$.", "is_fallacy": True, "error_rationale": "Falta valor absoluto $|p-q|$."},
                {"id": "S3", "content": "Concluye el resultado.", "is_fallacy": False},
            ],
        },
    }
    _, errs_good = check_instance_invariants(good, "adversarial_break")
    assert not any("[TPL-ADV-NONDEGENERATE]" in e for e in errs_good), errs_good


def test_sanitize_competency_math_wraps_braced_subscripts_in_omitted_step():
    comp = {
        "id": "Hab-03",
        "distractors": [
            {
                "id": "D-Hab03-02",
                "omitted_step": "Despejar correctamente u_{k+1}-u_k en términos de u_k-u_{k-1}.",
            }
        ],
    }
    sanitize_competency_math(comp, record_patches=False)
    out = comp["distractors"][0]["omitted_step"]
    assert "$u_{k+1}-u_k$" in out
    assert "$u_k-u_{k-1}$" in out
    assert validate_katex_syntax(out, "omitted_step") == []


def test_plan_shards_isomorphic_1_to_1_for_8_plus_comps(tmp_path: Path):
    work = tmp_path / "work"
    shards_dir = work / "shards"
    work.mkdir(parents=True)
    (work / "pre_cta_manifest.json").write_text(json.dumps({"source_files": []}), encoding="utf-8")
    comps = [
        {
            "id": f"C-{i:02d}",
            "name": f"Concepto {i}",
            "type": "Concept",
            "distractors": [{"id": f"D-C{i:02d}-01", "name": "d1"}],
            "recommended_modalities": ["FIB", "MS"],
        }
        for i in range(1, 12)
    ]
    cta_file = work / "cta.json"
    cta_file.write_text(json.dumps({"competencies": comps}), encoding="utf-8")

    res_auto = ps.plan_shards(cta_file, shards_dir, max_comps=None, k=None)
    assert res_auto["total_shards"] == 11

    res_explicit = ps.plan_shards(cta_file, shards_dir, max_comps=2, k=None)
    assert res_explicit["total_shards"] == 6


def test_stem_equation_parity_eliminates_false_positives_and_keeps_true_positives():
    import check_templates

    # 1. Scalar initial condition k(0)=@k0@>0 must NOT trigger false positive
    tpl_ic = {
        "id": "T-Hab02-01",
        "interaction_type": "fill_in_the_blank",
        "stem_variants": [
            r"Con capital inicial $k(0)=@k0@>0$ y tasa $@s@$, calcule $k(1)$.",
            r"Dado $k(0)=@k0@>0$ y ahorro $@s@$, obtenga $k(1)$.",
            r"Con capital inicial $k_0=@k0@>0$ y tasa $@s@$, halle $k(1)$.",
        ],
    }
    assert check_templates._check_stem_equation_parity(tpl_ic) == []

    # 2. Evaluated scalar difference IMg_H(q^*)-IMg_L(q^*)=@gap@ must NOT trigger false positive
    tpl_gap = {
        "id": "T-Hab07-02",
        "interaction_type": "fill_in_the_blank",
        "stem_variants": [
            r"Si $\Delta IMg = IMg_H(q^*)-IMg_L(q^*)=@gap@$, calcule la banda de rigidez.",
            r"Dada $\Delta IMg = IMg_H(q^*)-IMg_L(q^*)=@gap@$, determine la banda.",
            r"Con brecha $\Delta IMg = @gap@$, halle la banda de rigidez.",
        ],
    }
    assert check_templates._check_stem_equation_parity(tpl_gap) == []

    # 3. Notation equivalence: P_H(q)=@ah@-@bh@q vs P_H=@ah@-@bh@q
    tpl_ph = {
        "id": "T-C06-01",
        "interaction_type": "open_symbolic",
        "stem_variants": [
            r"Dada la demanda $P_H(q)=@ah@-@bh@q$, halle el ingreso marginal.",
            r"Con $P_H(q)=@ah@-@bh@q$, determine $IMg_H$.",
            r"Si $P_H=@ah@-@bh@q$, calcule el ingreso marginal.",
        ],
    }
    assert check_templates._check_stem_equation_parity(tpl_ph) == []

    # 4. Notation equivalence: L_i(q)=\frac{P-C_i'}{P} vs L_i=\frac{P-C_i'}{P}
    tpl_lerner = {
        "id": "T-Hab03-01",
        "interaction_type": "open_symbolic",
        "stem_variants": [
            r"Usando $L_i(q)=\frac{P-C_i'}{P}$, exprese el índice de Lerner.",
            r"A partir de $L_i(q)=\frac{P-C_i'}{P}$, halle $L_i$.",
            r"Con la identidad $L_i=\frac{P-C_i'}{P}$, derive el índice de Lerner.",
        ],
    }
    assert check_templates._check_stem_equation_parity(tpl_lerner) == []

    # 5. True positive: missing defining equation must STILL be caught
    tpl_missing = {
        "id": "T-C01-02",
        "interaction_type": "open_symbolic",
        "stem_variants": [
            r"Dada $Y(t)=K^{@a@}L^{1-@a@}$, calcule el producto.",
            r"Con $Y(t)=K^{@a@}L^{1-@a@}$, halle $Y$.",
            r"Si $a=@a@$ y $n=@n@$, calcule el producto.",
        ],
    }
    assert check_templates._check_stem_equation_parity(tpl_missing) == ["stem_variants[2]"]

