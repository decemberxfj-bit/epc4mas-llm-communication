# MCTK license scope and research-extension provenance

Prepared under S3-P04-LICENSE-PACKAGE-01, 2026-11-23. This file records the project owner's approved distribution arrangement and the retained original notices. It does not replace any upstream license, grant a new license, or authorize publication. Separate final review and GitHub/Zenodo publication authorization remain necessary.

Paths are relative to the future repository root. This document is intended to reside in `licenses/`; its source references resolve against the locked P01-revised public payload. No scientific source or historical license text is changed by this index.

## Historical basis

The baseline is `MCTK-1.0.1.tar.gz`, SHA-256 `fd186373f45c4132344334b9ef6ff878bc077f1a314352198b1c2e8ed5dd6e51`. The integrated directory is `mctk/MCTK-1.0.1-research-extension/`, a research extension rather than an official upstream release.

The original MCTK header in `nusmv/src/eckl/ecklEval.c:14–39` names Xiangyu Luo and the Multi-Agent System Research Group in Sun Yat-sen University and retains its GNU Lesser version 2-or-later wording. Original NuSMV files retain their own named holders and wording. The bundled `nusmv/LGPL-2.1:2–12` identifies version 2.1, February 1999. These historical statements remain together; this index does not silently normalize them to a new SPDX version or create a root LGPL file.

The original knowledge-computation kernel remains original MCTK code, reused by the research extension. It is not claimed as a new research invention.

## Approved research arrangement: 28 entries

The project owner's approved arrangement covers 11 new comm files, 7 modified original source/build files, 3 historical build scripts and 7 historical patches. The research additions and modifications follow MCTK's existing arrangement under that decision. They are not assigned MIT or the documentation/data CC BY 4.0 scheme.

Original upstream text in modified files and patch contexts retains its own notices and rights. In particular, counting `cudd-2.3.0.1/util/pipefork.c` among the seven modified files does not relicense its original CUDD utility contents under a blanket MCTK license. Its original revision and named-contributor comments remain unchanged. The same separation applies to upstream text embedded in patches.

No personal hand-written authorship is inferred from the author order. Artifact identities, source bytes and existing headers remain intact. No SPDX or new copyright header is inserted.

| Group | Entries | Treatment |
|---|---:|---|
| New comm modules | 11 | Research additions under the approved MCTK arrangement; original kernel separate |
| Modified original files | 7 | Research changes under that arrangement; original notices preserved |
| Historical build scripts | 3 | Approved research integration arrangement |
| Historical patches | 7 | Approved arrangement; original context/notice boundaries retained |
| Total | 28 | No new grant by this preparation |

### Exact file identities

| Artifact ID | Group | Repository-relative file | SHA-256 |
|---|---|---|---|
| S3U-B-0001 | HISTORICAL_PATCH | [mctk/build_context/historical_project/patches/compat/0001-linux-wait-status.patch](../mctk/build_context/historical_project/patches/compat/0001-linux-wait-status.patch) | `a0b86b627c31415c673d871800fe2418992e1246db742206f025d32b7196a261` |
| S3U-B-0002 | HISTORICAL_PATCH | [mctk/build_context/historical_project/patches/compat/0002-bison-conflict-diagnostic.patch](../mctk/build_context/historical_project/patches/compat/0002-bison-conflict-diagnostic.patch) | `613286089ecd1967c8e3f27cc24d5d287885b9d27e1adb47c5d7ad37fc4ee1ce` |
| S3U-B-0003 | HISTORICAL_PATCH | [mctk/build_context/historical_project/patches/compat/0003-private-variable-names.patch](../mctk/build_context/historical_project/patches/compat/0003-private-variable-names.patch) | `e723ba71b5f7842d6f6074268db938c8a43ab71c63f9aa5b808ebba66ebd8a16` |
| S3U-B-0004 | HISTORICAL_PATCH | [mctk/build_context/historical_project/patches/m1/0001-action-predecessors.patch](../mctk/build_context/historical_project/patches/m1/0001-action-predecessors.patch) | `e9647f98b0c00b586937a96c3a3007135ec0bc4b9e9b134d8886be635fd6730e` |
| S3U-B-0005 | HISTORICAL_PATCH | [mctk/build_context/historical_project/patches/m1/0002-safe-command-string-builder.patch](../mctk/build_context/historical_project/patches/m1/0002-safe-command-string-builder.patch) | `c2b314985e2ae6542387b559d922f665e8cf2ab51c41ba5c8eaa937d54c841c1` |
| S3U-B-0007 | HISTORICAL_PATCH | [mctk/build_context/historical_project/patches/m2/0001-fixed-domain-epistemic-synthesis.patch](../mctk/build_context/historical_project/patches/m2/0001-fixed-domain-epistemic-synthesis.patch) | `fe9a7d9710fd5cc3aa2c93ae53cb10cbb287e0a1e9b2c9dc0af55cd286f5951b` |
| S3U-B-0009 | HISTORICAL_PATCH | [mctk/build_context/historical_project/patches/m3/0001-progress-certificates-and-export.patch](../mctk/build_context/historical_project/patches/m3/0001-progress-certificates-and-export.patch) | `a2aca492e4ad75e20ab715f15d4c3c34112681c0fb3ec5248b9b6244c02f6446` |
| S3U-B-0011 | HISTORICAL_BUILD_SCRIPT | [mctk/build_context/historical_project/scripts/build_m3.sh](../mctk/build_context/historical_project/scripts/build_m3.sh) | `c3f4c4ada517f08fb90a2eac2ba22b99be22411982f331795f426cc89aaaf70d` |
| S3U-B-0012 | HISTORICAL_BUILD_SCRIPT | [mctk/build_context/historical_project/scripts/build_mctk.sh](../mctk/build_context/historical_project/scripts/build_mctk.sh) | `2144e136e87d3186bf3e1d06fffa9dd1e38fcc4c5871c9eb950ddfacae5675b3` |
| S3U-B-0013 | HISTORICAL_BUILD_SCRIPT | [mctk/build_context/historical_project/scripts/compile_m3_tree.sh](../mctk/build_context/historical_project/scripts/compile_m3_tree.sh) | `720ba92070e659f3a4a0e562d7667a3189d04e89f94345b3620be33102ea7f01` |
| S3U-B-0361 | MODIFIED_ORIGINAL_FILE | [mctk/MCTK-1.0.1-research-extension/cudd-2.3.0.1/util/pipefork.c](../mctk/MCTK-1.0.1-research-extension/cudd-2.3.0.1/util/pipefork.c) | `deb55b238414b23cd0c422b5996d546bfcf75e88ac2af376d8dd2dff60ebb802` |
| S3U-B-0386 | MODIFIED_ORIGINAL_FILE | [mctk/MCTK-1.0.1-research-extension/nusmv/Makefile.in](../mctk/MCTK-1.0.1-research-extension/nusmv/Makefile.in) | `214e8d1fd36d9b9e2ccb2336f5dbfd09a687df402261595732297db7d1fc3bd0` |
| S3R-0177 | COMM_NEW_FILE | [mctk/MCTK-1.0.1-research-extension/nusmv/src/comm/comm.c](../mctk/MCTK-1.0.1-research-extension/nusmv/src/comm/comm.c) | `2587206fb5be6342e6ecfcd4b98fafad52c58011a0ee8b89dbfe8ab9d363e74c` |
| S3R-0178 | COMM_NEW_FILE | [mctk/MCTK-1.0.1-research-extension/nusmv/src/comm/comm.h](../mctk/MCTK-1.0.1-research-extension/nusmv/src/comm/comm.h) | `c7b3ddd5264b8006b2c2f73bf4a7a2d5cbe6145f11081b26ad96d41dc46cfb90` |
| S3R-0179 | COMM_NEW_FILE | [mctk/MCTK-1.0.1-research-extension/nusmv/src/comm/comm.make](../mctk/MCTK-1.0.1-research-extension/nusmv/src/comm/comm.make) | `58e01eea85aea5fd9ec934e1755b20dfdb4accd4d0e28f84f41efa52376bd8b5` |
| S3R-0180 | COMM_NEW_FILE | [mctk/MCTK-1.0.1-research-extension/nusmv/src/comm/commCert.c](../mctk/MCTK-1.0.1-research-extension/nusmv/src/comm/commCert.c) | `fadb70f84d4f5916466f5caba7d9ce69cda9fbcd341ac493a71d28c447c20eec` |
| S3R-0181 | COMM_NEW_FILE | [mctk/MCTK-1.0.1-research-extension/nusmv/src/comm/commCert.h](../mctk/MCTK-1.0.1-research-extension/nusmv/src/comm/commCert.h) | `d9c79b788ac1631cc43563df08ad6a4f3aa0f34367af1a006a49c34f56860357` |
| S3R-0182 | COMM_NEW_FILE | [mctk/MCTK-1.0.1-research-extension/nusmv/src/comm/commCertCmd.c](../mctk/MCTK-1.0.1-research-extension/nusmv/src/comm/commCertCmd.c) | `c9034bbe18393b6961df7882179ad23d4b02d0e1da03077c497da46ad3ac4002` |
| S3R-0183 | COMM_NEW_FILE | [mctk/MCTK-1.0.1-research-extension/nusmv/src/comm/commCmd.c](../mctk/MCTK-1.0.1-research-extension/nusmv/src/comm/commCmd.c) | `d4d202330ad4ee834d9b308af440dee37ff6aae6587b89c0c89ddf85fc87a611` |
| S3R-0184 | COMM_NEW_FILE | [mctk/MCTK-1.0.1-research-extension/nusmv/src/comm/commEp.c](../mctk/MCTK-1.0.1-research-extension/nusmv/src/comm/commEp.c) | `9e600701b7b25486af05bc8dc62a9daa1ef656c4f9655bb2db9ffd6f3786ffe4` |
| S3R-0185 | COMM_NEW_FILE | [mctk/MCTK-1.0.1-research-extension/nusmv/src/comm/commEp.h](../mctk/MCTK-1.0.1-research-extension/nusmv/src/comm/commEp.h) | `3404a6448b9ca16ce3d5f94a7320c3ef24e548cc2e413869842c173ca46febc6` |
| S3R-0186 | COMM_NEW_FILE | [mctk/MCTK-1.0.1-research-extension/nusmv/src/comm/commEpCmd.c](../mctk/MCTK-1.0.1-research-extension/nusmv/src/comm/commEpCmd.c) | `50df03e35c2e8a0793a09920110fc8afca30f9176589a848bdbef60adc02a3f1` |
| S3R-0187 | COMM_NEW_FILE | [mctk/MCTK-1.0.1-research-extension/nusmv/src/comm/commInt.h](../mctk/MCTK-1.0.1-research-extension/nusmv/src/comm/commInt.h) | `1e2cdca91f74d361a9fa1b1e19d38a2be7bf48a87fa0bc57342259742e741d02` |
| S3U-B-1162 | MODIFIED_ORIGINAL_FILE | [mctk/MCTK-1.0.1-research-extension/nusmv/src/compile/compileInt.h](../mctk/MCTK-1.0.1-research-extension/nusmv/src/compile/compileInt.h) | `4bd5c01effd81b623f5c17837b82d767b63d9d2eb1f8acb369e2c851f7c56341` |
| S3U-B-1185 | MODIFIED_ORIGINAL_FILE | [mctk/MCTK-1.0.1-research-extension/nusmv/src/eckl/eckl.h](../mctk/MCTK-1.0.1-research-extension/nusmv/src/eckl/eckl.h) | `a9c9b1820c1a2d522c90f3d8610cb8e25da8e5dff205efc4ded64fc3c9189cf3` |
| S3U-B-1233 | MODIFIED_ORIGINAL_FILE | [mctk/MCTK-1.0.1-research-extension/nusmv/src/parser/grammar.y](../mctk/MCTK-1.0.1-research-extension/nusmv/src/parser/grammar.y) | `957610f83f28805aaf84a56f7e3edffd24966c0fb0ae80f666f06c78af88dee2` |
| S3U-B-1242 | MODIFIED_ORIGINAL_FILE | [mctk/MCTK-1.0.1-research-extension/nusmv/src/parser/parserUtil.c](../mctk/MCTK-1.0.1-research-extension/nusmv/src/parser/parserUtil.c) | `bd39050b9b1291452ccf8d5a86666351d4aa5c19051a1d880865b67453b7dc87` |
| S3U-B-1302 | MODIFIED_ORIGINAL_FILE | [mctk/MCTK-1.0.1-research-extension/nusmv/src/sm/smInit.c](../mctk/MCTK-1.0.1-research-extension/nusmv/src/sm/smInit.c) | `160dfa2da7017cfcf58ed2aef6df89311d3868b530b8ebfd06519f024c7d37f6` |

## Original-distribution boundaries

The inherited whitelist records 930 `ORIGINAL_MCTK_NUSMV_FILE_TERMS` entries, 374 `ORIGINAL_CUDD_COMPONENT_FILE_TERMS` entries including 13 Unix links, and one original archive under `ORIGINAL_BUNDLED_COMPONENT_FILE_TERMS`. These are bookkeeping categories, not homogeneous newly granted licenses. The seven changed original files are counted in the 28 research-arrangement entries above. The original archive is a mixed-material container, not a relicensed research file.

NuSMV, CUDD, MTR, ST, the CUDD utility library, DDDMP, Mnemosyne, SIM/RBC and SIS-related interfaces retain their own original text. Optional zChaff information does not mean the solver is bundled or required. See the [third-party notices index](THIRD_PARTY_NOTICES_INDEX.md) for exact source locations, line evidence and hashes.

The B-group preparation documents and other documents remain separately classified under the approved CC BY 4.0 document scheme. Directory placement inside the source tree does not make such a document MCTK code.

## Preservation and verification limits

Static comparison confirms 1,298 retained original regular files: 1,291 unchanged originals and 7 accepted modified originals. All 13 original link targets are retained. In the inherited 338-file notice-marker inventory, all original notice lines and notice-bearing C comments are preserved; 332 complete files are original-byte-identical. This inventory includes descriptive text and is not a legal classification.

The original `nusmv/LGPL-2.1` remains byte-identical: SHA-256 `5bbcbb737e60fe9deba08ecbd00920cfcc3403ba2e534c64fdeea49d6bb87509`. No original notice was removed, replaced or rewritten. No modern license was substituted. This is static preservation verification, with no new build, scientific experiment, service request or publication.
