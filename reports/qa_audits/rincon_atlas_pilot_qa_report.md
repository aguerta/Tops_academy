# Informe de Auditoría de Calidad Pedagógica y Psicométrica (QM-OSCQR)
## Curso: Rincon Atlas Pilot (`rincon_atlas_pilot`)

- **Fecha de Evaluación:** 2026-12-20
- **Evaluador:** Course QA Evaluator — Top's Academy (Modo Determinista)
- **Estado en Plataforma:** ACTIVO
- **Calificación Final Certificada:** **19.9 / 20.0 pts**
- **Quality Tier:** **EXCELENTE (19.0 - 20.0 pts) — PLATINUM MASTERY**
- **Mastery Path Readiness Index (MPRI):** **99.85 / 100.0** (GOLD MASTERY PATH (85-100): Certificado para Dominio Adaptativo)
- **Índice Bloom Ponderado (1–5):** **3.78 / 5.0** (piso adaptativo 3.83 | Analyze+Evaluate: 62.5% | Tier: **SÓLIDO**)

---

### 1. Resumen Ejecutivo de Dimensiones

| Dimensión | Puntuación | Máximo | Calificación | Estado |
| :--- | :---: | :---: | :---: | :---: |
| **D1: Arquitectura Curricular y Granularidad** | **4.0** | 4.0 | 100% | ✅ Impecable |
| **D2: Calidad Psicométrica y Reactivos** | **5.0** | 5.0 | 100% | ✅ Impecable |
| **D3: Andamiaje y Pistas Socráticas** | **5.0** | 5.0 | 100% | ✅ Impecable |
| **D4: Alineación Instruccional y ZPD (Piso Bloom Expected: `3.83` \| Real Generado: `3.78` / 5.0)** | **3.9** | 4.0 | 98% | ✨ Excelente |
| **D5: Ergonomía Técnica y KaTeX** | **2.0** | 2.0 | 100% | ✅ Impecable |
| **Penalizaciones Duras** | **-0.0** | - | - | ✅ Sin penalizaciones |
| **TOTAL** | **19.9** | **20.0** | **99.7%** | 🏆 **PLATINUM MASTERY** |

---

### 2. Desglose Detallado por Dimensión

#### D1. Arquitectura Curricular y Granularidad (4.0 / 4.0 pts)
- Estructura curricular con 11 competencias (1 Hechos, 6 Conceptos, 4 Habilidades). DAG acíclico y conexo (ciclos=False, comp. conexos=1, pares solapados=0). ZPD: 11/11 competencias con calibración tri-banda ('easy', 'medium', 'hard').

#### D2. Calidad Psicométrica y Reactivos (5.0 / 5.0 pts)
- Modalidad: MC7=3.03%, FIB=15.15%, MS=18.94%, BloomSup=62.88% (96.97% evocación activa/discriminación). Distractores: 265 evaluados con 100.0% cobertura de error_rationale (imposibles por dominio=0, claves corruptas=0, sesgo MS=0.0%).

#### D3. Andamiaje y Pistas Socráticas (5.0 / 5.0 pts)
- Andamiaje formativo: 100.0% de reactivos con 3 a 5 pistas socráticas escalonadas (100.0% pistas genuinas, 0.0% boilerplate Mad-Libs, 0.0% envenenadas). Unicidad diagnóstica real de rationales: 100.0% (rationales numéricos desconectados=0, advertencias clonadas/mudas=0).

#### D4. Alineación Instruccional y ZPD (3.9 / 4.0 pts)
- Alineación cognitiva de Bloom: 100.0% de habilidades prácticas en Apply+; Índice Bloom Real Generado: 3.78/5.0 vs Piso Bloom Expected (Adaptativo): 3.83/5.0 (62.5% Analyze+Evaluate, tier: SÓLIDO, incoherencias=0).

#### D5. Ergonomía Técnica y KaTeX (2.0 / 2.0 pts)
- Sintaxis KaTeX: 0 errores críticos (delimitadores balanceados, llaves cerradas, cero $$$). Ergonomía: 0 observaciones de prosa en \text{...}, 0 identificadores crudos, 0 colisiones por concatenación, 0 identidades tautológicas, 0 formatos flotantes/asteriscos crudos y 0 residuos de plantilla/reemplazo (template_vars=0, blind_repl=0).

---

### 3. Índice de Preparación para el Dominio (MPRI: 100.0 pts)

| Pilar Cognitivo | Puntaje | Máximo | Calificación |
| :--- | :---: | :---: | :---: |
| **1. Progresión Adaptativa ZPD y Bloom (Piso Expected: `3.83` \| Real Generado: `3.78` / 5.0 — SÓLIDO)** | **19.85** | 20.0 | 99.2% |
| **2. Modalidad de Evocación y Anti-Gaming** | **20.00** | 20.0 | 100.0% |
| **3. Integridad Salvavidas Socrático (3-Strikes)** | **25.00** | 25.0 | 100.0% |
| **4. Alineación Diagnóstica en FeedbackToast** | **15.00** | 15.0 | 100.0% |
| **5. Topología DAG e Interleaving** | **10.00** | 10.0 | 100.0% |
| **6. Ergonomía Cognitiva y Sintaxis KaTeX** | **10.00** | 10.0 | 100.0% |
| **TOTAL MPRI** | **99.85** | **100.0** | **99.8% (GOLD MASTERY PATH (85-100): Certificado para Dominio Adaptativo)** |
| **📊 Piso Bloom Expected vs. Real Generado (1–5)** | **Real: `3.78`** | **Piso Expected: `3.83`** | **Tier: `SÓLIDO` (`Analyze+Evaluate`: `62.5%`)** |

---

### 4. Veredicto y Certificación

El curso **Rincon Atlas Pilot** ha sido **certificado y aprobado** con calificación de **19.9 / 20.0** y MPRI de **99.85 / 100.0**, acreditando el cumplimiento de los estándares Quality Matters, OSCQR y Mastery Learning.

---

<details>
<summary>Metadatos Estructurados (JSON)</summary>

```json
{
  "course_metadata": {
    "course_id": "rincon_atlas_pilot",
    "unit_title": "Rincon Atlas Pilot",
    "detected_objective": "Dominio y aplicación analítica integral de Rincon Atlas Pilot",
    "total_competencies": 11,
    "total_questions": 264,
    "question_types_distribution": {
      "multiple_select": 50,
      "concept_matching": 14,
      "adversarial_break": 68,
      "unstructured_model": 30,
      "proof_dag": 14,
      "multiple_choice_7_options": 8,
      "open_symbolic": 40,
      "fill_in_the_blank": 40
    },
    "bloom_index": {
      "weighted_index": 3.78,
      "adaptive_floor": 3.83,
      "gap": 0.05,
      "apply_plus_pct": 88.64,
      "superior_pct": 62.5,
      "tier": "SÓLIDO",
      "coherence_violations_count": 0
    },
    "platform_status": "ACTIVO",
    "evaluator": "Course QA Evaluator — Standardized Deterministic Engine",
    "evaluation_date": "2026-12-20"
  },
  "dimension_scores": {
    "architecture_granularity": {
      "score": 4.0,
      "max": 4.0,
      "feedback": "Estructura curricular con 11 competencias (1 Hechos, 6 Conceptos, 4 Habilidades). DAG acíclico y conexo (ciclos=False, comp. conexos=1, pares solapados=0). ZPD: 11/11 competencias con calibración tri-banda ('easy', 'medium', 'hard')."
    },
    "assessment_quality": {
      "score": 5.0,
      "max": 5.0,
      "feedback": "Modalidad: MC7=3.03%, FIB=15.15%, MS=18.94%, BloomSup=62.88% (96.97% evocación activa/discriminación). Distractores: 265 evaluados con 100.0% cobertura de error_rationale (imposibles por dominio=0, claves corruptas=0, sesgo MS=0.0%)."
    },
    "scaffolding_hints": {
      "score": 5.0,
      "max": 5.0,
      "feedback": "Andamiaje formativo: 100.0% de reactivos con 3 a 5 pistas socráticas escalonadas (100.0% pistas genuinas, 0.0% boilerplate Mad-Libs, 0.0% envenenadas). Unicidad diagnóstica real de rationales: 100.0% (rationales numéricos desconectados=0, advertencias clonadas/mudas=0)."
    },
    "instructional_alignment": {
      "score": 3.94,
      "max": 4.0,
      "feedback": "Alineación cognitiva de Bloom: 100.0% de habilidades prácticas en Apply+; Índice Bloom Real Generado: 3.78/5.0 vs Piso Bloom Expected (Adaptativo): 3.83/5.0 (62.5% Analyze+Evaluate, tier: SÓLIDO, incoherencias=0)."
    },
    "technical_ergonomics": {
      "score": 2.0,
      "max": 2.0,
      "feedback": "Sintaxis KaTeX: 0 errores críticos (delimitadores balanceados, llaves cerradas, cero $$$). Ergonomía: 0 observaciones de prosa en \\text{...}, 0 identificadores crudos, 0 colisiones por concatenación, 0 identidades tautológicas, 0 formatos flotantes/asteriscos crudos y 0 residuos de plantilla/reemplazo (template_vars=0, blind_repl=0)."
    }
  },
  "penalties_applied": [],
  "raw_subtotal": 19.94,
  "final_score": 19.94,
  "quality_tier": "EXCELENTE (19.0 - 20.0 pts) — PLATINUM MASTERY",
  "mastery_path_readiness": {
    "mpri_score": 99.85,
    "mpri_max": 100.0,
    "mpri_tier": "GOLD MASTERY PATH (85-100): Certificado para Dominio Adaptativo",
    "pillars": {
      "zpd_adaptive_progression": {
        "score": 19.85,
        "max": 20.0
      },
      "retrieval_modality_and_anti_gaming": {
        "score": 20.0,
        "max": 20.0
      },
      "socratic_scaffolding_lifeline": {
        "score": 25.0,
        "max": 25.0
      },
      "diagnostic_remediation_alignment": {
        "score": 15.0,
        "max": 15.0
      },
      "dag_and_interleaving_topology": {
        "score": 10.0,
        "max": 10.0
      },
      "cognitive_ergonomics_and_framing": {
        "score": 10.0,
        "max": 10.0
      }
    }
  },
  "remediation_actions": [
    "Certificación plena para despliegue en plataforma Top's Academy con Nivel EXCELENTE (19.0 - 20.0 pts) — PLATINUM MASTERY.",
    "El banco de 264 reactivos y 11 competencias cumple con los estándares Quality Matters, OSCQR y Mastery Learning."
  ],
  "discovered_lint_rules": [],
  "platform_status": "ACTIVO"
}
```

</details>