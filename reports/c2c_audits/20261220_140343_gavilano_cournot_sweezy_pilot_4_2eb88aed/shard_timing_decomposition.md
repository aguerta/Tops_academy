### Descomposición Temporal y Forense Multi-Shard (`Pre` vs `Post` 1st Compile)
- **Total Shards Auditados:** `21` | **Mediana de Pared:** `89.0s`
- **Gold Standard Clean-Room:** `Shard Author shard_21` (`60.0s`, 0 fallos, 0 ediciones post-escritura)

| Shard | Duración Total (s) | Pre-1st-Compile (s) | Post-1st-Compile (s) | Compiles (Fails) | Edits | Errores / Códigos | Diagnóstico Causa Raíz |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| **Shard Author shard_01** | `169.0s` | `87.0s` | `82.0s` | `2 (1)` | `0` | `[TPL-ORPHAN-VARS], [TPL-DYNAMIC-RATIONALE]` | Remediación (1 fallos) |
| **Shard Author shard_03** | `121.0s` | `85.0s` | `36.0s` | `2 (1)` | `2` | `[TPL-STATIC-OPT]` | Remediación (1 fallos) |
| **Shard Author shard_04** | `114.0s` | `79.0s` | `35.0s` | `2 (1)` | `1` | `[TPL-STEM-SYMBOL-PARITY], [R-19], [TPL-STEM-DERIV-GIVEAWAY]` | Remediación (1 fallos) |
| **Shard Author shard_05** | `110.0s` | `81.0s` | `29.0s` | `2 (1)` | `1` | `[TPL-ORPHAN-VARS], [TPL-STEM-EQUATION-PARITY]` | Remediación (1 fallos) |
| **Shard Author shard_08** | `109.0s` | `63.0s` | `46.0s` | `2 (1)` | `0` | `[TPL-ORPHAN-VARS], [TPL-DYNAMIC-RATIONALE], [TPL-KATEX]` | Remediación (1 fallos) |
| **Shard Author shard_20** | `102.0s` | `57.0s` | `45.0s` | `2 (1)` | `1` | `[TPL-ORPHAN-VARS], [TPL-STATIC-OPT], [R-12]` | Remediación (1 fallos) |
| **Shard Author shard_09** | `100.0s` | `62.0s` | `38.0s` | `2 (1)` | `1` | `[TPL-ORPHAN-VARS], [TPL-STATIC-OPT], [R-12]` | Remediación (1 fallos) |
| **Shard Author shard_02** | `97.0s` | `84.0s` | `13.0s` | `1 (0)` | `1` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_07** | `95.0s` | `82.0s` | `13.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_06** | `91.0s` | `60.0s` | `31.0s` | `2 (1)` | `1` | `[TPL-ORPHAN-VARS], [TPL-STATIC-OPT], [TPL-VAR]` | Remediación (1 fallos) |
| **Shard Author shard_11** | `89.0s` | `55.0s` | `34.0s` | `2 (1)` | `2` | `[INVARIANT], [TPL-STATIC-OPT]` | Remediación (1 fallos) |
| **Shard Author shard_18** | `86.0s` | `71.0s` | `15.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_12** | `82.0s` | `56.0s` | `26.0s` | `2 (1)` | `1` | `[TPL-DYNAMIC-RATIONALE]` | Remediación (1 fallos) |
| **Shard Author shard_15** | `81.0s` | `67.0s` | `14.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_10** | `79.0s` | `64.0s` | `15.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_19** | `77.0s` | `64.0s` | `13.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_17** | `76.0s` | `63.0s` | `13.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_16** | `74.0s` | `60.0s` | `14.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_14** | `69.0s` | `54.0s` | `15.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_13** | `68.0s` | `55.0s` | `13.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_21** | `60.0s` | `47.0s` | `13.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |

---

### Descomposición Temporal y Forense de Repair Engineers (Stage 3B Remediación)
- **Total Repair Engineers Auditados:** `3` | **Mediana de Pared:** `40.0s`

| Repair Engineer | Duración Total (s) | Pre-1st-Compile (s) | Post-1st-Compile (s) | Compiles (Fails) | Edits | Errores / Códigos | Diagnóstico Causa Raíz |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| **Repair Engineer C-02** | `43.0s` | `30.0s` | `13.0s` | `1 (0)` | `1` | `0 errores` | Parche aplicado exitosamente |
| **Repair Engineer Hab-03** | `40.0s` | `28.0s` | `12.0s` | `1 (0)` | `1` | `0 errores` | Parche aplicado exitosamente |
| **Repair Engineer H-02** | `35.0s` | `22.0s` | `13.0s` | `1 (0)` | `1` | `0 errores` | Parche aplicado exitosamente |