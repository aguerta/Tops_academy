### Descomposición Temporal y Forense Multi-Shard (`Pre` vs `Post` 1st Compile)
- **Total Shards Auditados:** `24` | **Mediana de Pared:** `120.0s`
- **Gold Standard Clean-Room:** `Shard Author shard_18` (`73.0s`, 0 fallos, 0 ediciones post-escritura)

| Shard | Duración Total (s) | Pre-1st-Compile (s) | Post-1st-Compile (s) | Compiles (Fails) | Edits | Errores / Códigos | Diagnóstico Causa Raíz |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| **Shard Author shard_09** | `190.0s` | `92.0s` | `98.0s` | `3 (2)` | `1` | `[TPL-STEM-SYMBOL-PARITY], [TPL-STEM-VARIANT-PARITY], [TPL-D4]` | Remediación (2 fallos) |
| **Shard Author shard_04** | `174.0s` | `110.0s` | `64.0s` | `3 (2)` | `6` | `SyntaxError en shard_04_data.py (Línea 253, Columna 73): unexpected character after line continuation character , [R-03]` | Remediación (2 fallos) |
| **Shard Author shard_02** | `154.0s` | `114.0s` | `40.0s` | `2 (1)` | `4` | `[TPL-STEM-EQUATION-PARITY], [INVARIANT]` | Remediación (1 fallos) |
| **Shard Author shard_07** | `152.0s` | `108.0s` | `44.0s` | `2 (1)` | `2` | `[VERIFIER-TAUTOLOGY-DETECTED], [TPL-STEM-EQUATION-PARITY]` | Remediación (1 fallos) |
| **Shard Author shard_05** | `150.0s` | `109.0s` | `41.0s` | `2 (1)` | `4` | `[TPL-STEM-SYMBOL-PARITY], [TPL-STEM-EQUATION-PARITY]` | Remediación (1 fallos) |
| **Shard Author shard_06** | `137.0s` | `104.0s` | `33.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_10** | `134.0s` | `98.0s` | `36.0s` | `2 (1)` | `2` | `[TPL-STEM-EQUATION-PARITY], [TPL-D4]` | Remediación (1 fallos) |
| **Shard Author shard_12** | `134.0s` | `102.0s` | `32.0s` | `2 (1)` | `2` | `[TPL-STEM-EQUATION-PARITY], [TPL-STEM-VARIANT-PARITY]` | Remediación (1 fallos) |
| **Shard Author shard_15** | `125.0s` | `76.0s` | `49.0s` | `2 (1)` | `3` | `[TPL-DYNAMIC-RATIONALE]` | Remediación (1 fallos) |
| **Shard Author shard_08** | `124.0s` | `111.0s` | `13.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_24** | `122.0s` | `86.0s` | `36.0s` | `2 (1)` | `3` | `[TPL-MS-CONDITIONAL-DISTRACTOR], [TPL-CLONE-STEM]` | Remediación (1 fallos) |
| **Shard Author shard_01** | `120.0s` | `101.0s` | `19.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_11** | `115.0s` | `81.0s` | `34.0s` | `2 (1)` | `1` | `0 errores` | Remediación (1 fallos) |
| **Shard Author shard_23** | `106.0s` | `92.0s` | `14.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_20** | `97.0s` | `79.0s` | `18.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_16** | `93.0s` | `76.0s` | `17.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_19** | `90.0s` | `79.0s` | `11.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_22** | `88.0s` | `61.0s` | `27.0s` | `2 (1)` | `1` | `[INVARIANT], [TPL-DEGENERATE-LITERAL-COND]` | Remediación (1 fallos) |
| **Shard Author shard_03** | `86.0s` | `75.0s` | `11.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_14** | `82.0s` | `67.0s` | `15.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_17** | `79.0s` | `67.0s` | `12.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_13** | `76.0s` | `63.0s` | `13.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_21** | `74.0s` | `61.0s` | `13.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_18** | `73.0s` | `61.0s` | `12.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |

---

### Descomposición Temporal y Forense de Repair Engineers (Stage 3B Remediación)
- **Total Repair Engineers Auditados:** `2` | **Mediana de Pared:** `58.0s`

| Repair Engineer | Duración Total (s) | Pre-1st-Compile (s) | Post-1st-Compile (s) | Compiles (Fails) | Edits | Errores / Códigos | Diagnóstico Causa Raíz |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| **Repair Engineer Hab-07** | `58.0s` | `45.0s` | `13.0s` | `1 (0)` | `1` | `0 errores` | Parche aplicado exitosamente |
| **Repair Engineer H-01** | `38.0s` | `26.0s` | `12.0s` | `1 (0)` | `1` | `0 errores` | Parche aplicado exitosamente |