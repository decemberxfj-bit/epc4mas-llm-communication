# Historical build lineage — public candidate

MCTK 1.0.1 original archive → compat → M1 → M2 → M3 → historical M3 build → historical binary → recorded M6.2 execution.

Original archive SHA-256: `fd186373f45c4132344334b9ef6ff878bc077f1a314352198b1c2e8ed5dd6e51`.

Patch identifiers below are relative to `mctk/build_context/historical_project/patches/` from the unified repository root (`public_payload/`). Original `build.log`, `build_inputs.sha256`, `compile.log` and full `execution.json` references identify internal historical records in the S3-A03-03 review archive, not files included in this public evidence directory.

| Order | Patch (relative identifier) | SHA-256 |
|---|---|---|
| 1 | compat/0001-linux-wait-status.patch | `a0b86b627c31415c673d871800fe2418992e1246db742206f025d32b7196a261` |
| 2 | compat/0002-bison-conflict-diagnostic.patch | `613286089ecd1967c8e3f27cc24d5d287885b9d27e1adb47c5d7ad37fc4ee1ce` |
| 3 | compat/0003-private-variable-names.patch | `e723ba71b5f7842d6f6074268db938c8a43ab71c63f9aa5b808ebba66ebd8a16` |
| 4 | m1/0001-action-predecessors.patch | `e9647f98b0c00b586937a96c3a3007135ec0bc4b9e9b134d8886be635fd6730e` |
| 5 | m1/0002-safe-command-string-builder.patch | `c2b314985e2ae6542387b559d922f665e8cf2ab51c41ba5c8eaa937d54c841c1` |
| 6 | m2/0001-fixed-domain-epistemic-synthesis.patch | `fe9a7d9710fd5cc3aa2c93ae53cb10cbb287e0a1e9b2c9dc0af55cd286f5951b` |
| 7 | m3/0001-progress-certificates-and-export.patch | `a2aca492e4ad75e20ab715f15d4c3c34112681c0fb3ec5248b9b6244c02f6446` |

The original build.log records patch applications in this order; build_inputs.sha256 contains the original archive plus seven patch hashes. Their current hashes agree with the S3-A03-02 recorded inputs and the patch inputs listed by the historical M6.2 execution record. These are existing records; no patch was reapplied in this task.

The original compile log, finished timestamp and binary identity record support the historical build chain. M6.2 records the same binary SHA-256. Eleven comm source files are directly hashed in that execution record and match the current research files and S3-A03-02 integrated source. The seven changed original source/build-template files are not individually listed as source keys in execution.json; four also have indirect links through recorded source manifests. These links are not a complete-source-tree compilation or execution attestation.

S3-A03-02 is a later static source-integration package. It preserves original distribution members and applies existing research source changes. It did not build a new research binary. Its original supplied executable is not the M3 research executable identified here. This archive only reads and cross-checks evidence and must not be described as rebuilding that package or rerunning M6.2.
