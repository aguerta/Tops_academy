### Descomposición Temporal y Forense Multi-Shard (`Pre` vs `Post` 1st Compile)
- **Total Shards Auditados:** `24` | **Mediana de Pared:** `85.0s`
- **Gold Standard Clean-Room:** `Shard Author shard_24` (`64.0s`, 0 fallos, 0 ediciones post-escritura)

| Shard | Duración Total (s) | Pre-1st-Compile (s) | Post-1st-Compile (s) | Compiles (Fails) | Edits | Errores / Códigos | Diagnóstico Causa Raíz |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| **Shard Author shard_05** | `149.0s` | `79.0s` | `70.0s` | `2 (1)` | `0` | `[TPL-STEM-SYMBOL-PARITY], [TPL-ORPHAN-VARS], [R-20]` | Remediación (1 fallos) |
| **Shard Author shard_21** | `110.0s` | `64.0s` | `46.0s` | `2 (1)` | `2` | `[INVARIANT]` | Remediación (1 fallos) |
| **Shard Author shard_03** | `95.0s` | `64.0s` | `31.0s` | `2 (1)` | `1` | `[TPL-ORPHAN-VARS], [TPL-STEM-EQUATION-PARITY]` | Remediación (1 fallos) |
| **Shard Author shard_04** | `95.0s` | `69.0s` | `26.0s` | `2 (1)` | `1` | `[TPL-DYNAMIC-RATIONALE], [INVARIANT]` | Remediación (1 fallos) |
| **Shard Author shard_08** | `95.0s` | `71.0s` | `24.0s` | `2 (1)` | `1` | `[TPL-ORPHAN-VARS], [TPL-STEM-EQUATION-PARITY]` | Remediación (1 fallos) |
| **Shard Author shard_10** | `94.0s` | `72.0s` | `22.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_06** | `94.0s` | `62.0s` | `32.0s` | `2 (1)` | `1` | `[TPL-STEM-SYMBOL-PARITY], [TPL-ORPHAN-VARS]` | Remediación (1 fallos) |
| **Shard Author shard_12** | `91.0s` | `79.0s` | `12.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_11** | `86.0s` | `70.0s` | `16.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_17** | `86.0s` | `59.0s` | `27.0s` | `2 (1)` | `1` | `[TPL-D4]` | Remediación (1 fallos) |
| **Shard Author shard_01** | `85.0s` | `68.0s` | `17.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_22** | `85.0s` | `56.0s` | `29.0s` | `2 (1)` | `1` | `[TPL-MS-CONDITIONAL-DISTRACTOR], [INVARIANT], [TPL-DEGENERATE-LITERAL-COND]` | Remediación (1 fallos) |
| **Shard Author shard_02** | `83.0s` | `66.0s` | `17.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_18** | `83.0s` | `71.0s` | `12.0s` | `1 (0)` | `2` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_15** | `78.0s` | `64.0s` | `14.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_09** | `77.0s` | `65.0s` | `12.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_14** | `74.0s` | `61.0s` | `13.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_20** | `71.0s` | `57.0s` | `14.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_16** | `71.0s` | `57.0s` | `14.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_07** | `69.0s` | `57.0s` | `12.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_13** | `68.0s` | `54.0s` | `14.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_19** | `66.0s` | `53.0s` | `13.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_23** | `65.0s` | `49.0s` | `16.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_24** | `64.0s` | `47.0s` | `17.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |

---

### Descomposición Temporal y Forense de Repair Engineers (Stage 3B Remediación)
- **Total Repair Engineers Auditados:** `2` | **Mediana de Pared:** `39.0s`

| Repair Engineer | Duración Total (s) | Pre-1st-Compile (s) | Post-1st-Compile (s) | Compiles (Fails) | Edits | Errores / Códigos | Diagnóstico Causa Raíz |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| **Repair Engineer Hab-07** | `39.0s` | `27.0s` | `12.0s` | `1 (0)` | `1` | `0 errores` | Parche aplicado exitosamente |
| **Repair Engineer C-05** | `37.0s` | `24.0s` | `13.0s` | `1 (0)` | `1` | `0 errores` | Parche aplicado exitosamente |