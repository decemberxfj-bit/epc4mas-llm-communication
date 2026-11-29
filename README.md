# Epistemic Progress Certificates

Research artifacts for **Epistemic Progress Certificates for Finite Multi-Agent Communication: An MCTK-Based Study with LLM Integration**.

This publicly distributed collection provides code, finite models, model-checking queries, selected saved results, and historical build evidence. [v1.0.1](https://github.com/decemberxfj-bit/epc4mas-llm-communication/releases/tag/v1.0.1) is a documentation-only patch release that aligns the publication status and citation metadata. Its 4,179 core artifacts, eleven support-file paths, thirteen symbolic links, research results, and file-specific license arrangements are unchanged from v1.0.0. This version is archived in [Zenodo record 24648180](https://zenodo.org/records/24648180) with version DOI [10.5281/zenodo.24648180](https://doi.org/10.5281/zenodo.24648180). The [concept DOI](https://doi.org/10.5281/zenodo.24642138) represents all versions. This post-release citation update on main does not rewrite the v1.0.1 tag or its archive.

The research constructs conservative sufficient progress certificates for finite, turn-based multi-agent communication with current observations and a fixed original epistemic domain. AllPost requires an enabled action and safety of every successor; KSafe and UCPre enforce the specified observation constraints. The first-entry rank and Permit representation support a finite-success argument. Permit is complete **with respect to the prescribed first-entry rank condition**. This is not a complete general uniform-strategy synthesis algorithm or an end-to-end guarantee for arbitrary LLM internals, networks or services.

## Materials and entry points

All paths below are relative to this repository root.

| Path | What it contains |
|---|---|
| [models/](models/) | Communication models, configurations and frozen expected results; begin with [the original communication model](models/m0/graph_communication.smv) and [the self-contained message model](models/m2/graph_self_contained.smv). Historical snapshots remain separate. |
| [scripts/](scripts/), [runtime/](runtime/) | Independent Python references, checking and analysis code, and communication-controller modules; [check_m3_certificate.py](scripts/check_m3_certificate.py) is a certificate-checking entry point, with its declared input requirements. |
| [verification/](verification/) | Model-checking inputs, saved outputs and finite comparison evidence; examples are [the saved M0 summary](verification/results/m0/summary.json) and [the perfect-recall comparison results](verification/P1_01A_perfect_recall_quantifier_alignment/results.json). |
| [data/](data/) | Two selected M6.3 task/protocol files, including [study_protocol.json](data/m6_3/study_protocol.json). This is not the complete historical experiment dataset. |
| [experiments/](experiments/) | Eleven selected saved result files, including [pilot statistics](experiments/results/m6/m6-1-check01/pilot_statistics.json); full historical service logs are not supplied. |
| [mctk/MCTK-1.0.1-research-extension/](mctk/MCTK-1.0.1-research-extension/) | The integrated research source tree, original components and notices, eleven added comm modules, and seven accepted source/build modifications. It is a research extension, not an official MCTK release. |
| [mctk/build_context/historical_project/](mctk/build_context/historical_project/) | The original source archive, seven historical patches, three source manifests and three build scripts. |
| [evidence/mctk-historical-build/](evidence/mctk-historical-build/) | Eight historical build/execution summaries and selected evidence, with their limitations. |

The extension reuses the original MCTK knowledge-computation kernel and the NuSMV/CUDD infrastructure. Its added communication operators, fixed-domain wrappers, fixed-point construction, rank, Permit, certificate checks and export commands are described in [RESEARCH_EXTENSION.md](mctk/MCTK-1.0.1-research-extension/RESEARCH_EXTENSION.md). The inherited knowledge kernel is not claimed as a new invention.

The six MCTK auxiliary documents and eight historical-evidence documents retain their accepted versions. They are Codex-assisted preparation or audit documents based on the responsible author's facts and decisions, not original experiment logs. Historical preparation labels and explicitly internal references in those preserved documents describe their source context; they do not supply additional public files or supersede this collection's current scope.

## Checking saved results and attempting a build

Reading saved results is distinct from executing the model checker. The collection contains 4,179 core entries and eleven release-support files. Core reproduction classifications remain: R1 = 17, R2 = 1,450, R3 = 0, R4 = 2,712, R5 = 0. Support documents are not included in those research counts.

R1 denotes a statically assessed, limited independently executable scope with the recorded dependencies; it is not a fresh execution in this preparation. R2 requires compatible external tools and configuration, not an out-of-the-box guarantee. R4 denotes static inspection of saved materials, not complete historical replay. The absence of R5-classified files does not make remote model responses reproducible. Of the 43 independent Python files, seventeen have a limited statically closed scope; the other 26 full workflows still have input, layout or binding gaps. Inspect each script's imports, arguments and input assumptions before attempting to run it.

For build provenance, read [the historical environment summary](evidence/mctk-historical-build/build_environment.md) and [BUILD_AND_REPRODUCTION.md](mctk/MCTK-1.0.1-research-extension/BUILD_AND_REPRODUCTION.md). The historical target was 32-bit i386 on a Linux/WSL2 x86_64 host, using GCC with `-m32`. A compatible compiler, 32-bit headers and libraries, GNU build tools, Bison and Flex are still needed. No new or modern-environment build is claimed by this collection preparation.

To attempt a future build, make a **new working copy** of [mctk/build_context/historical_project/](mctk/build_context/historical_project/). From the root of that copy, the recorded interface is:

```bash
bash scripts/build_m3.sh NEW_TAG
```

Here `scripts/build_m3.sh` is relative to that working-copy root. `NEW_TAG` is a new tag satisfying the script's rules, with no pre-existing build/result destination. The script first checks that its destinations do not exist, creates its build/results directories and starts the log, timestamp and environment records. It then verifies the original archive SHA-256, records input hashes, and extracts while excluding old compiled products and caches. It applies compat, M1, M2 and M3 in order and calls the compile script. The historical `--prepare-only` option stops after M2, before M3. **Do not apply these patches again to the already integrated source tree.** This command is documented from the existing script; it was not executed in preparing this collection.

After a separately recorded successful build, model/query selection, paths, partitions, parameters and certificate bindings still require checking against the intended snapshot. Build success alone is not reproduction of the paper's experiments. New outputs belong in a separate location; do not overwrite saved evidence or change scientific inputs to satisfy an identity check.

Original executables retained in the upstream distribution are not the historical M3 research executable, which is not included here. Its recorded SHA-256 is `8428a40ad58fb93ecef0241ac168bf9fcf79674239957c18d7bc2d4e9e916f49`. The [execution identity summary](evidence/mctk-historical-build/experiment_execution_identity.json) identifies that binary and eleven comm files. It does not provide an execution-time cryptographic binding of every file in the source tree. Historical compilation and saved results do not replace mathematical proofs.

## Model services and experimental limits

The M5.5 Pilot used GLM-5.3 for teacher and student roles. M6.3 was a student development pretest using DeepSeek-V4.1-Flash without teacher discussion. M6.4 used GLM-5.3 teachers through Zhipu AI's BigModel Open Platform commercial paid API and a DeepSeek-V4.1-Flash student deployed on the National Supercomputing Center in Shenzhen intranet. These are separate service platforms. See [MODEL_PROVENANCE.md](MODEL_PROVENANCE.md) for batch-specific details.

The Center has allowed corresponding author **Xingwang Xu** to provide controlled invocation support for external researchers using the intranet DeepSeek service. Researchers may contact him to arrange access. **Calls require payment**, and arrangements remain subject to security requirements, resource availability and the applicable access procedure. No public endpoint, free or immediate access, permanent historical deployment, or identical future responses is promised. Prices and payment arrangements are not specified here.

All teacher and student roles were performed by LLMs; no real human students or student answer sheets were involved. All sixteen historical formal communication completions involved program substitution; autonomous teacher completion was zero. This collection makes no new performance or transfer-improvement claim. ChatGPT and OpenAI Codex assisted the research and manuscript work; they are not paper authors.

Raw LLM requests/responses, complete internal execution and build logs, 711 pending materials, internal review packages, service credentials, internal endpoints, weights and deployment topology are excluded. Some processed data also remain outside the approved scope. The presence of an analysis script does not imply its full historical input dataset is included. See [CODE_AND_DATA_AVAILABILITY.md](CODE_AND_DATA_AVAILABILITY.md).

## Licenses, attribution and citation

This is a multi-license collection. Read [LICENSES_AND_NOTICES.md](LICENSES_AND_NOTICES.md), [COPYRIGHT_AND_ATTRIBUTION.md](COPYRIGHT_AND_ATTRIBUTION.md), and [PUBLIC_LICENSE_MAP.csv](PUBLIC_LICENSE_MAP.csv) for the approved arrangements and exact 4,179-entry core scope. The map retains separate MCTK and third-party categories, and hashes symbolic-link target bytes rather than dereferenced content. It does not apply a single license to the project or assign a new license to release-support documents. The responsible author authorized public distribution of this accepted scope on 29 November 2026; the original licenses and file-specific boundaries remain unchanged.

[CITATION.cff](CITATION.cff) identifies the v1.0.1 collection, confirmed author order, release date and actual version DOI [10.5281/zenodo.24648180](https://doi.org/10.5281/zenodo.24648180). Cite this version DOI for the archived documentation snapshot. The concept DOI [10.5281/zenodo.24642138](https://doi.org/10.5281/zenodo.24642138) represents all versions. The tag retains its pre-archival DOI-free citation file; this main-branch metadata update records the subsequently assigned DOI without changing the tag. These artifact identifiers do not assert publication of the accompanying paper.