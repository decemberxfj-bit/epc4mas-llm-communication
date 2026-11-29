# Change record

## 2026-11-22: S3-A03-02 packaging

Prepared a new local review copy. Applied existing research bytes without changing scientific algorithms or original license/copyright text. Added six explanatory Markdown documents. This date is the packaging date, not an assertion that all research code was authored that day.

## Existing research change sets

- Compatibility: Linux wait-status handling, Bison conflict-diagnostic expectation, private variable declaration.
- M1: action-conditioned predecessors and communication command integration; safe command-string construction.
- M2: fixed-domain epistemic wrappers, KSafe/UCPre and layered winning computation.
- M3: rank/complete-Permit certificate construction, action diagnostics and export.

The exact original patch chain and cumulative source manifests are preserved under `mctk/build_context/historical_project/patches/`, relative to the unified repository root (`public_payload/`). They identify file changes, not individual hand-written authorship.

## Complete research source/integration change set (18 files)

The list comprises 11 new comm files and modifications to 7 pre-existing source/build-template files; it is not a list of 18 newly created files.

- `cudd-2.3.0.1/util/pipefork.c`
- `nusmv/Makefile.in`
- `nusmv/src/compile/compileInt.h`
- `nusmv/src/eckl/eckl.h`
- `nusmv/src/parser/grammar.y`
- `nusmv/src/parser/parserUtil.c`
- `nusmv/src/sm/smInit.c`
- `nusmv/src/comm/comm.c`
- `nusmv/src/comm/comm.h`
- `nusmv/src/comm/comm.make`
- `nusmv/src/comm/commCert.c`
- `nusmv/src/comm/commCert.h`
- `nusmv/src/comm/commCertCmd.c`
- `nusmv/src/comm/commCmd.c`
- `nusmv/src/comm/commEp.c`
- `nusmv/src/comm/commEp.h`
- `nusmv/src/comm/commEpCmd.c`
- `nusmv/src/comm/commInt.h`

The eleven comm additions are 49,340 bytes in total. Seven original files are modified. No algorithm or functional module was removed. The full current build-tree comparison additionally records nine generated text changes, 198 changed compiled artifacts, six added objects and one missing generated config.cache. These are not counted as research source changes. The nine generated text snapshots are retained only in the original S3-A03-02 internal review archive at `build_context/generated_research_snapshot/`; they are not included in the unified public repository. The original distribution versions remain in this source tree.

The original distribution's old compiled artifacts remain identifiable as original; no newly compiled binary is represented by this packaging operation.
