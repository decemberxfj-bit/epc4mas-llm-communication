# Licenses and notices index

This is an index, not a replacement license. The research extension follows the project owner's S3-A03-02 distribution decision: original MCTK and the research modifications/extensions are to be handled under MCTK's existing license arrangement in accordance with the owner's approved distribution principle; bundled third-party components retain their own original notices and license texts. This candidate has not been published.

The baseline is the exact `MCTK-1.0.1.tar.gz` archive, SHA-256 `fd186373f45c4132344334b9ef6ff878bc077f1a314352198b1c2e8ed5dd6e51`. We have not substituted modern license texts or reclassified the legal status of the original distribution.

## Original notice locations

All paths below are relative to the research source-tree root. Consult the files themselves for their complete original terms. The list identifies important locations. The mechanical evidence inventory in the original S3-A03-02 internal review archive separately indexes 338 text members matching notice-related terms; that inventory is not supplied in the unified public repository.

| Original component or material | Original locations retained | Preservation treatment |
|---|---|---|
| MCTK epistemic implementation | `nusmv/src/eckl/ecklEval.c`, `nusmv/src/eckl/ecklInt.h`, `nusmv/src/eckl/eckl.h` | Existing author/copyright/license comments retained; the original knowledge kernel is not claimed as new research code |
| Bundled LGPL text | `nusmv/LGPL-2.1` | Exact original bytes; SHA-256 `5bbcbb737e60fe9deba08ecbd00920cfcc3403ba2e534c64fdeea49d6bb87509` |
| NuSMV implementation and distribution documentation | `nusmv/README`, `nusmv/Makefile.in`, `nusmv/src/mc/mcInt.h`, `nusmv/src/compile/compileInt.h`, `nusmv/src/dd/dd.h` and other original source headers | Preserve original statements and named holders. Headers refer to GNU Lesser version 2 or later; the archive contains the LGPL-2.1 text. Neither wording is rewritten or silently standardized |
| CUDD core | `cudd-2.3.0.1/README`, `cudd-2.3.0.1/cudd/cudd.h`, `cudd-2.3.0.1/cudd/cuddAPI.c`, `cudd-2.3.0.1/cudd/cuddAddOp.c`, `cudd-2.3.0.1/cudd/cuddBddOp.c` and other original members | File-specific statements remain intact; no blanket MCTK license is applied to CUDD |
| MTR | `cudd-2.3.0.1/mtr/mtr.h`, `cudd-2.3.0.1/mtr/mtrBasic.c`, `cudd-2.3.0.1/mtr/mtrGroup.c` | Original file notices retained |
| ST | `cudd-2.3.0.1/st/st.h`, `cudd-2.3.0.1/st/st.c` | Original files and revision/notice text retained; no substitute license invented |
| Utility library | `cudd-2.3.0.1/util/` | Original notices retained; `cudd-2.3.0.1/util/pipefork.c` contains the previously recorded Linux compatibility change, with no newly inserted copyright assertion |
| DDDMP | `cudd-2.3.0.1/dddmp/README`, `cudd-2.3.0.1/dddmp/dddmp.h` and other members | Original distribution contents and statements retained |
| Mnemosyne | `cudd-2.3.0.1/mnemosyne/mnemosyne.h` and other members | Original DEC-related notice text retained |
| SIS interfaces | `cudd-2.3.0.1/sis/cuddBdd.h` and other members | Original file-specific statements retained; no claim that the external SIS system is bundled |
| SIM/RBC | `nusmv/src/sim/sim.h`, `nusmv/src/rbc/rbc.h` and other members | Original Genova and GNU Lesser statements retained |
| Optional zChaff information | `nusmv/README.zChaff` | Original information retained. This does not mean zChaff source is present; the baseline describes an optional separately obtained component |

The original archive contains **no separate file named `LICENSE`, `COPYING`, or `COPYRIGHT`**. Its one standalone license-named regular member is `nusmv/LGPL-2.1`; other notices occur inside source files and distribution documentation. We do not create replacement files under those names or correct historical spelling in the original README.

## Research changes

The eleven new `nusmv/src/comm/` files and the research integration/compatibility modifications have separately recorded provenance. Under the owner's decision they inherit the MCTK arrangement; this document does not assert individual hand-written authorship, transfer third-party copyright, or erase original notices. The original source files and research algorithms have not been edited during packaging.

See the public documents `RESEARCH_EXTENSION.md` and `SOURCE_PROVENANCE.md` in this directory for the scope of the research modifications and the distinction between research changes and generated build artifacts. The detailed file-level difference manifests and mechanical preservation report are retained only in the original S3-A03-02 internal review archive and are not included in the unified public repository. Original/generated files must not be confused with a newly validated build.

This index records preservation and the owner's distribution instructions only. It does not repeat the earlier legal compatibility review, does not replace the underlying terms, and does not authorize GitHub or Zenodo publication.
