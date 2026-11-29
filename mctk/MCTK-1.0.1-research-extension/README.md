# MCTK-1.0.1-Research-Extension

Local author-review candidate, prepared 2026-11-22. This is a research extension based on the exact MCTK 1.0.1 source distribution, **not an official MCTK release**. No GitHub or Zenodo publication has occurred.

The existing MCTK/NuSMV parser, FSM, BDD/ADD, temporal model checking and knowledge kernel are retained. The research adds fixed-original-domain communication operators, nonempty all-successor safety, KSafe, UCPre, fixed-point layers, first-entry rank, and the complete Permit certificate **relative to the prescribed rank criterion**. It reuses the original knowledge computation; it does not claim a new general strategy-synthesis algorithm or global maximal permissiveness.

This source snapshot includes all eleven comm modules and seven pre-existing source/build-template modifications, including compatibility, registration, parser-command handling and interface changes. Original third-party directories remain present. Details: RESEARCH_EXTENSION.md, CHANGELOG.md and SOURCE_PROVENANCE.md.

## License inheritance

Under the project owner's S3-A03-02 decision, original MCTK and the research additions/modifications follow MCTK's existing license arrangement. The original text in nusmv/LGPL-2.1 and the existing file notices are preserved. NuSMV, CUDD, MTR, ST and other bundled components retain their own original texts and notices. LICENSES_AND_NOTICES_INDEX.md is an index, not a replacement license. No original copyright holder or personal contributor is invented or reassigned.

## Important build identity

The original archive contained object files, static libraries, generated parsers/configuration, and executables. They remain here as **original distribution members**, not as a newly built research executable. In particular, the retained nusmv/NuSMV is the original supplied executable and must not be used as evidence of the comm implementation. No build was performed in this packaging task.

Use BUILD_AND_REPRODUCTION.md and the exact historical build inputs at `mctk/build_context/historical_project/`, relative to the unified repository root, to create a separate clean working copy. Here the repository root is the frozen `public_payload/` directory; this source tree is at `mctk/MCTK-1.0.1-research-extension/`. Do not treat incremental make against retained old config.status/object files as a validated research build. Thirteen original relative symbolic links are preserved; extraction must preserve Unix symlinks. A Windows extractor that converts them to ordinary text does not reproduce this tree.

## Scope

The original S3-A03-02 internal review archive contains a full file-level comparison distinguishing research source changes, generated build text, binary outputs and a cache omitted in the research build. Those internal comparison reports are not included in this public source directory. No original functionality or third-party component has been deleted. Models, saved results and Python references are outside this MCTK source subtree; selected materials are in the unified repository's `models/`, `verification/`, `scripts/`, `runtime/` and related directories. This source subtree does not itself reproduce them or grant permission to call a service. Original model algorithms, limits and experimental data were not modified.

The original S3-A03-02 archive is an internal review delivery. These six explanatory documents are ARTIFACT_PREPARATION_OUTPUT prepared or organized with Codex assistance from owner-provided facts and archived evidence; they are not raw research records. Individual text contributions are not established. Their future public-candidate scope is accepted by PUBLICATION_SCOPE_FREEZE_20261123; final author text approval and actual release authorization remain pending.
