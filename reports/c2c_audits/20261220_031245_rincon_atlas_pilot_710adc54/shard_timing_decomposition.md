### Descomposición Temporal y Forense Multi-Shard (`Pre` vs `Post` 1st Compile)
- **Total Shards Auditados:** `8` | **Mediana de Pared:** `109.0s`
- **Gold Standard Clean-Room:** `Shard Author shard_02` (`79.0s`, 0 fallos, 0 ediciones post-escritura)

| Shard | Duración Total (s) | Pre-1st-Compile (s) | Post-1st-Compile (s) | Compiles (Fails) | Edits | Errores / Códigos | Diagnóstico Causa Raíz |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| **Shard Author shard_07** | `234.0s` | `74.0s` | `160.0s` | `5 (4)` | `3` | `[TPL-STATIC-OPT], [INVARIANT], [TPL-D2]` | Remediación (4 fallos) |
| **Shard Author shard_06** | `121.0s` | `81.0s` | `40.0s` | `2 (1)` | `1` | `[TPL-STEM-SYMBOL-PARITY], [TPL-D4], [INVARIANT]` | Remediación (1 fallos) |
| **Shard Author shard_05** | `120.0s` | `74.0s` | `46.0s` | `2 (1)` | `1` | `[INVARIANT]` | Remediación (1 fallos) |
| **Shard Author shard_01** | `109.0s` | `68.0s` | `41.0s` | `2 (1)` | `1` | `[TPL-DYNAMIC-RATIONALE], [TPL-ORPHAN-VARS], [TPL-STEM-EQUATION-PARITY]` | Remediación (1 fallos) |
| **Shard Author shard_08** | `99.0s` | `58.0s` | `41.0s` | `2 (1)` | `2` | `[TPL-ORPHAN-VARS], [TPL-STEM-SYMBOL-PARITY], [TPL-MS-CONDITIONAL-DISTRACTOR]` | Remediación (1 fallos) |
| **Shard Author shard_03** | `80.0s` | `65.0s` | `15.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_04** | `80.0s` | `65.0s` | `15.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |
| **Shard Author shard_02** | `79.0s` | `64.0s` | `15.0s` | `1 (0)` | `0` | `0 errores` | Ejecución fluida (Pase limpio) |

---

### Descomposición Temporal y Forense de Repair Engineers (Stage 3B Remediación)
- **Total Repair Engineers Auditados:** `3` | **Mediana de Pared:** `43.0s`

| Repair Engineer | Duración Total (s) | Pre-1st-Compile (s) | Post-1st-Compile (s) | Compiles (Fails) | Edits | Errores / Códigos | Diagnóstico Causa Raíz |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| **Repair Engineer shard_05 (C-01, C-02)** | `56.0s` | `37.0s` | `19.0s` | `1 (0)` | `1` | `0 errores` | Parche aplicado exitosamente |
| **Repair Engineer C-04** | `43.0s` | `27.0s` | `16.0s` | `1 (0)` | `1` | `0 errores` | Parche aplicado exitosamente |
| **Repair Engineer C-06** | `42.0s` | `26.0s` | `16.0s` | `1 (0)` | `1` | `0 errores` | Parche aplicado exitosamente |