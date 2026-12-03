### Descomposición Temporal y Forense Multi-Shard (`Pre` vs `Post` 1st Compile)
- **Total Shards Auditados:** `23` | **Mediana de Pared:** `117.0s`
- **Gold Standard Clean-Room:** `Shard Author shard_17` (`85.0s`, 0 fallos, 0 ediciones post-escritura)

| Shard | Duración Total (s) | Pre-1st-Compile (s) | Post-1st-Compile (s) | Compiles (Fails) | Edits | Errores / Códigos | Diagnóstico Causa Raíz |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| **Shard Author shard_09** | `163.0s` | `80.0s` | `83.0s` | `2 (1)` | `10` | `SyntaxError en shard_09_data.py (Línea 307, Columna 118): unexpected character after line continuation character` | Remediación (1 fallos) |
| **Shard Author shard_13** | `157.0s` | `75.0s` | `82.0s` | `2 (1)` | `0` | `[TPL-STEM-GRAMMAR]` | Remediación (1 fallos) |
| **Shard Author shard_19** | `156.0s` | `134.0s` | `22.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_12** | `155.0s` | `88.0s` | `67.0s` | `2 (1)` | `0` | `[TPL-DYNAMIC-RATIONALE], [TPL-KATEX], [R-20]` | Remediación (1 fallos) |
| **Shard Author shard_20** | `146.0s` | `112.0s` | `34.0s` | `2 (1)` | `1` | `0 errores` | Remediación (1 fallos) |
| **Shard Author shard_03** | `146.0s` | `130.0s` | `16.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_08** | `134.0s` | `95.0s` | `39.0s` | `2 (1)` | `2` | `[TPL-STEM-VARIANT-PARITY], [TPL-DYNAMIC-RATIONALE]` | Remediación (1 fallos) |
| **Shard Author shard_02** | `131.0s` | `118.0s` | `13.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_01** | `130.0s` | `117.0s` | `13.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_16** | `122.0s` | `109.0s` | `13.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_05** | `119.0s` | `85.0s` | `34.0s` | `2 (1)` | `2` | `[TPL-STEM-SYMBOL-PARITY], [TPL-ORPHAN-VARS], [TPL-STEM-VARIANT-PARITY]` | Remediación (1 fallos) |
| **Shard Author shard_07** | `117.0s` | `89.0s` | `28.0s` | `2 (1)` | `3` | `[INVARIANT]` | Remediación (1 fallos) |
| **Shard Author shard_15** | `111.0s` | `99.0s` | `12.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_10** | `104.0s` | `91.0s` | `13.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_21** | `103.0s` | `69.0s` | `34.0s` | `2 (1)` | `3` | `[TPL-DYNAMIC-RATIONALE]` | Remediación (1 fallos) |
| **Shard Author shard_14** | `101.0s` | `88.0s` | `13.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_18** | `101.0s` | `87.0s` | `14.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_04** | `100.0s` | `84.0s` | `16.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_06** | `96.0s` | `84.0s` | `12.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_23** | `92.0s` | `81.0s` | `11.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_11** | `91.0s` | `74.0s` | `17.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_22** | `88.0s` | `76.0s` | `12.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_17** | `85.0s` | `73.0s` | `12.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |

---

### Descomposición Temporal y Forense de Repair Engineers (Stage 3B Remediación)
- **Total Repair Engineers Auditados:** `2` | **Mediana de Pared:** `63.0s`

| Repair Engineer | Duración Total (s) | Pre-1st-Compile (s) | Post-1st-Compile (s) | Compiles (Fails) | Edits | Errores / Códigos | Diagnóstico Causa Raíz |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| **Repair Engineer Hab-04** | `63.0s` | `51.0s` | `12.0s` | `1 (0)` | `4` | `0 errores` | Parche aplicado exitosamente |
| **Repair Engineer C-09** | `35.0s` | `22.0s` | `13.0s` | `1 (0)` | `1` | `0 errores` | Parche aplicado exitosamente |