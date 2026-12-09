### Descomposición Temporal y Forense Multi-Shard (`Pre` vs `Post` 1st Compile)
- **Total Shards Auditados:** `32` | **Mediana de Pared:** `98.0s`
- **Gold Standard Clean-Room:** `Shard Author shard_32` (`60.0s`, 0 fallos, 0 ediciones post-escritura)

| Shard | Duración Total (s) | Pre-1st-Compile (s) | Post-1st-Compile (s) | Compiles (Fails) | Edits | Errores / Códigos | Diagnóstico Causa Raíz |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| **Shard Author shard_05** | `149.0s` | `101.0s` | `48.0s` | `2 (1)` | `1` | `[TPL-KATEX-SYMPY-LEAK], [TPL-DRY]` | Remediación (1 fallos) |
| **Shard Author shard_01** | `133.0s` | `105.0s` | `28.0s` | `2 (1)` | `1` | `[TPL-ORPHAN-VARS], [TPL-STEM-EQUATION-PARITY], [INVARIANT]` | Remediación (1 fallos) |
| **Shard Author shard_23** | `133.0s` | `65.0s` | `68.0s` | `2 (1)` | `0` | `[INVARIANT], [TPL-DEGENERATE-LITERAL-COND]` | Remediación (1 fallos) |
| **Shard Author shard_25** | `131.0s` | `65.0s` | `66.0s` | `2 (1)` | `0` | `[TPL-DIGIT-PLACEHOLDER-CONCAT]` | Remediación (1 fallos) |
| **Shard Author shard_03** | `128.0s` | `91.0s` | `37.0s` | `2 (1)` | `1` | `[TPL-DYNAMIC-RATIONALE], [TPL-ORPHAN-VARS], [TPL-DIGIT-PLACEHOLDER-CONCAT]` | Remediación (1 fallos) |
| **Shard Author shard_10** | `126.0s` | `84.0s` | `42.0s` | `2 (1)` | `1` | `[TPL-STEM-VARIANT-PARITY]` | Remediación (1 fallos) |
| **Shard Author shard_08** | `122.0s` | `87.0s` | `35.0s` | `2 (1)` | `1` | `[INVARIANT], [TPL-DEGENERATE-LITERAL-COND], [TPL-DIGIT-PLACEHOLDER-CONCAT]` | Remediación (1 fallos) |
| **Shard Author shard_13** | `117.0s` | `71.0s` | `46.0s` | `2 (1)` | `1` | `[INVARIANT], [TPL-DEGENERATE-LITERAL-COND]` | Remediación (1 fallos) |
| **Shard Author shard_02** | `116.0s` | `86.0s` | `30.0s` | `2 (1)` | `1` | `[TPL-DIGIT-PLACEHOLDER-CONCAT]` | Remediación (1 fallos) |
| **Shard Author shard_31** | `114.0s` | `83.0s` | `31.0s` | `3 (2)` | `2` | `SyntaxError en shard_31_data.py (Línea 241, Columna 141): closing parenthesis ')' does not match opening parenthesis '{' on line 236 , [INVARIANT], [TPL-DEGENERATE-LITERAL-COND]` | Remediación (2 fallos) |
| **Shard Author shard_04** | `107.0s` | `94.0s` | `13.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_06** | `104.0s` | `79.0s` | `25.0s` | `2 (1)` | `1` | `[TPL-ORPHAN-VARS], [TPL-DIGIT-PLACEHOLDER-CONCAT], [TPL-STEM-VARIANT-PARITY]` | Remediación (1 fallos) |
| **Shard Author shard_12** | `100.0s` | `89.0s` | `11.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_07** | `100.0s` | `90.0s` | `10.0s` | `1 (0)` | `1` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_16** | `100.0s` | `74.0s` | `26.0s` | `2 (1)` | `1` | `[INVARIANT]` | Remediación (1 fallos) |
| **Shard Author shard_18** | `98.0s` | `63.0s` | `35.0s` | `2 (1)` | `1` | `[TPL-STATIC-OPT], [R-03]` | Remediación (1 fallos) |
| **Shard Author shard_09** | `95.0s` | `84.0s` | `11.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_14** | `94.0s` | `66.0s` | `28.0s` | `2 (1)` | `1` | `[R-15], [TPL-DIGIT-PLACEHOLDER-CONCAT]` | Remediación (1 fallos) |
| **Shard Author shard_11** | `92.0s` | `81.0s` | `11.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_17** | `91.0s` | `63.0s` | `28.0s` | `2 (1)` | `1` | `[TPL-DYNAMIC-RATIONALE], [TPL-STEM-EQUATION-PARITY]` | Remediación (1 fallos) |
| **Shard Author shard_29** | `81.0s` | `58.0s` | `23.0s` | `2 (1)` | `1` | `[TPL-STEM-SYMBOL-PARITY], [INVARIANT], [TPL-DEGENERATE-LITERAL-COND]` | Remediación (1 fallos) |
| **Shard Author shard_19** | `80.0s` | `61.0s` | `19.0s` | `2 (1)` | `1` | `[TPL-STEM-VARIANT-PARITY]` | Remediación (1 fallos) |
| **Shard Author shard_28** | `78.0s` | `57.0s` | `21.0s` | `2 (1)` | `1` | `[INVARIANT], [TPL-DEGENERATE-LITERAL-COND]` | Remediación (1 fallos) |
| **Shard Author shard_24** | `77.0s` | `66.0s` | `11.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_27** | `77.0s` | `57.0s` | `20.0s` | `2 (1)` | `1` | `[TPL-STEM-VARIANT-PARITY]` | Remediación (1 fallos) |
| **Shard Author shard_30** | `72.0s` | `61.0s` | `11.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_15** | `70.0s` | `60.0s` | `10.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_20** | `69.0s` | `59.0s` | `10.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_21** | `69.0s` | `55.0s` | `14.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_26** | `66.0s` | `57.0s` | `9.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_22** | `62.0s` | `53.0s` | `9.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_32** | `60.0s` | `50.0s` | `10.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |

---

### Descomposición Temporal y Forense de Repair Engineers (Stage 3B Remediación)
- **Total Repair Engineers Auditados:** `6` | **Mediana de Pared:** `42.0s`

| Repair Engineer | Duración Total (s) | Pre-1st-Compile (s) | Post-1st-Compile (s) | Compiles (Fails) | Edits | Errores / Códigos | Diagnóstico Causa Raíz |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| **Repair Engineer Hab-08** | `62.0s` | `50.0s` | `12.0s` | `1 (0)` | `1` | `0 errores` | Parche aplicado exitosamente |
| **Repair Engineer H-12** | `43.0s` | `35.0s` | `8.0s` | `1 (0)` | `1` | `0 errores` | Parche aplicado exitosamente |
| **Repair Engineer Hab-04** | `42.0s` | `33.0s` | `9.0s` | `1 (0)` | `1` | `0 errores` | Parche aplicado exitosamente |
| **Repair Engineer C-22** | `40.0s` | `30.0s` | `10.0s` | `1 (0)` | `1` | `0 errores` | Parche aplicado exitosamente |
| **Repair Engineer C-25** | `36.0s` | `23.0s` | `13.0s` | `1 (0)` | `1` | `0 errores` | Parche aplicado exitosamente |
| **Repair Engineer C-03** | `26.0s` | `18.0s` | `8.0s` | `1 (0)` | `1` | `0 errores` | Parche aplicado exitosamente |