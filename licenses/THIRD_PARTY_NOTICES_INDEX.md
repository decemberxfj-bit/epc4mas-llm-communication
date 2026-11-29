# Third-party notices index

Prepared for S3-P04-LICENSE-PACKAGE-01 on 2026-11-23. This is a location/preservation index, not a substitute license or a fresh legal-status review. The complete original files retain their terms. The owner's existing distribution decision and the third-party boundaries remain in place. This preparation does not authorize publication.

This document is intended for `licenses/` at the future repository root. Source links target the locked P01-revised payload under `mctk/MCTK-1.0.1-research-extension/`. Historical original contact and source-control text remains in those files; it does not assert new research authorship or project contact information.

## Components and use boundaries

| Component | Exact historical evidence | Presence/use boundary |
|---|---|---|
| MCTK | `nusmv/src/eckl/ecklEval.c:14–39`, `eckl.h:13–38` | Original author/group and GNU Lesser version 2-or-later wording; original epistemic kernel retained and reused |
| NuSMV | `nusmv/README:68–104`, `src/mc/mcInt.h:13–37`, `Makefile.in:14–38` | Bundled base engine; original named holders and notices retained |
| Bundled LGPL text | `nusmv/LGPL-2.1:2–12` | Exact original version 2.1 text, not a blanket license for the entire third-party tree |
| CUDD | `cudd-2.3.0.1/cudd/cudd.h:19–28`; `nusmv/README:102–104` | Bundled DD library; NuSMV README expressly separates it from LGPL. Directory label is 2.3.0.1; `CUDD_VERSION` at `cudd.h:46` is 2.3.0 |
| CUDD file-specific notices | `cuddAddOp.c:11–23`, `cuddBddOp.c:11–23` | Original ITC-IRST/CMU educational/research wording retained, not replaced by modern terms or re-evaluated here |
| MTR | `mtr/mtr.h:21–30` | Colorado notice retained; `-lmtr` appears in NuSMV's static link recipe |
| ST | `st/st.h:1–12`, `st/st.c:1–12` | Original revision text retained; no license inferred from an absent grant in these headers. `-lst` appears in the recipe |
| cudd_util | `util/pipefork.c:1–29`, `util/util.h:1–18` | Revision/contributor/interface text preserved; `-lcudd_util` appears in the recipe. Accepted pipefork compatibility modification does not override upstream content |
| DDDMP | `dddmp/README:1–13,20–27`, `dddmp/dddmp.h:11–14,20–32` | Bundled DDDMP-1.0 and Politecnico di Torino material; separate target described. Bundling does not establish that comm algorithms call it |
| Mnemosyne | `mnemosyne/mnemosyne.h:3–28`; toolkit `README:47–53` | DEC redistribution/acknowledgment/disclaimer text retained; optional leak-check integration, not automatically a required comm dependency |
| SIS interfaces | `sis/cuddBdd.h:7–35` | Colorado/ucb interface material retained; external SIS system not asserted to be included or required |
| SIM/RBC | `nusmv/src/sim/sim.h:13–41`, `nusmv/src/rbc/rbc.h:13–41` | Genova/GNU Lesser text retained; bundled SAT/RBC capability, not evidence that every BDD experiment invokes it |
| zChaff information | `nusmv/README.zChaff:1–11,18–36` | Original text says solver is not included, default linking ignores it and separate acquisition is optional. Original noncommercial wording retained |

The historical Mnemosyne software was developed by Digital Equipment Corporation. Its original notice and acknowledgment requirements remain in the source; this statement concerns the third-party material, not research authorship.

`nusmv/Makefile.in:47` lists packages; line 196 lists CUDD/MTR/ST/cudd_util libraries; lines 379–383 consume the link variables. These are static recipe facts, not a newly executed build. Bundling, a link recipe, optional availability and actual historical invocation are not interchangeable.

## Exact notice-source identities

The original SHA identifies the corresponding member of the locked MCTK 1.0.1 tar. The candidate SHA identifies the accepted P01-revised payload. A changed file hash is compatible with preserved original notices in the seven accepted modified files. Line ranges refer to the candidate source. Paths in this table are relative to the research source-tree root.

| Component | File / lines | Original SHA-256 | Candidate SHA-256 |
|---|---|---|---|
| MCTK | [nusmv/src/eckl/ecklEval.c](../mctk/MCTK-1.0.1-research-extension/nusmv/src/eckl/ecklEval.c); 14–39 | `f9856275edfbac61f32111c4b6f5cedde22fcb2685b461e6c58857bf07c36e9b` | `f9856275edfbac61f32111c4b6f5cedde22fcb2685b461e6c58857bf07c36e9b` |
| MCTK | [nusmv/src/eckl/eckl.h](../mctk/MCTK-1.0.1-research-extension/nusmv/src/eckl/eckl.h); 13–38 | `70aab3fe8b8571803e2fb8fcd7eea23c32760c86658d70290bc17aee92bce10d` | `a9c9b1820c1a2d522c90f3d8610cb8e25da8e5dff205efc4ded64fc3c9189cf3` |
| LGPL text | [nusmv/LGPL-2.1](../mctk/MCTK-1.0.1-research-extension/nusmv/LGPL-2.1); 2–12 | `5bbcbb737e60fe9deba08ecbd00920cfcc3403ba2e534c64fdeea49d6bb87509` | `5bbcbb737e60fe9deba08ecbd00920cfcc3403ba2e534c64fdeea49d6bb87509` |
| NuSMV | [nusmv/README](../mctk/MCTK-1.0.1-research-extension/nusmv/README); 18–26, 68–104 | `b34138da73e6b1476e73b8d0adcc9674eae75214cb5c64725b5bf4be1dbab2f3` | `b34138da73e6b1476e73b8d0adcc9674eae75214cb5c64725b5bf4be1dbab2f3` |
| NuSMV | [nusmv/src/mc/mcInt.h](../mctk/MCTK-1.0.1-research-extension/nusmv/src/mc/mcInt.h); 13–37 | `cf1847fc5c5f302cfda4d63fcd37df13d9e745bafdf16e72cef2156d28296a36` | `cf1847fc5c5f302cfda4d63fcd37df13d9e745bafdf16e72cef2156d28296a36` |
| NuSMV | [nusmv/Makefile.in](../mctk/MCTK-1.0.1-research-extension/nusmv/Makefile.in); 14–38, 47, 196, 379–383 | `73b67dc7ac1d91b5f559c094e49fba1806a66e4506c0dd7224fbcbf42966c170` | `214e8d1fd36d9b9e2ccb2336f5dbfd09a687df402261595732297db7d1fc3bd0` |
| NuSMV | [nusmv/src/compile/compileInt.h](../mctk/MCTK-1.0.1-research-extension/nusmv/src/compile/compileInt.h); 12–38 | `5df3f4cfa74cde81c90a013748f47f3520c47ca958d35935b3cfc5dc90464238` | `4bd5c01effd81b623f5c17837b82d767b63d9d2eb1f8acb369e2c851f7c56341` |
| NuSMV | [nusmv/src/parser/grammar.y](../mctk/MCTK-1.0.1-research-extension/nusmv/src/parser/grammar.y); 12–38 | `deb10a6249602ab49752f8d976bde051ed94cd83b4643dbe19407db6ed00212d` | `957610f83f28805aaf84a56f7e3edffd24966c0fb0ae80f666f06c78af88dee2` |
| NuSMV | [nusmv/src/parser/parserUtil.c](../mctk/MCTK-1.0.1-research-extension/nusmv/src/parser/parserUtil.c); 14–40 | `1871a96707ad41218d78fa6a36507bb86398a145822ba82cabd2b0e286019f27` | `bd39050b9b1291452ccf8d5a86666351d4aa5c19051a1d880865b67453b7dc87` |
| NuSMV | [nusmv/src/sm/smInit.c](../mctk/MCTK-1.0.1-research-extension/nusmv/src/sm/smInit.c); 9–35 | `67b6e54604bc208f418873132052c4b74940172e49b038d5a87fb73f14abacf6` | `160dfa2da7017cfcf58ed2aef6df89311d3868b530b8ebfd06519f024c7d37f6` |
| CUDD | [cudd-2.3.0.1/README](../mctk/MCTK-1.0.1-research-extension/cudd-2.3.0.1/README); 3–14, 33–36, 47–53 | `ad706c35b68d83a01de29731c688de3017e5b8ef54f7d84a1a0e9e024608bae5` | `ad706c35b68d83a01de29731c688de3017e5b8ef54f7d84a1a0e9e024608bae5` |
| CUDD | [cudd-2.3.0.1/cudd/cudd.h](../mctk/MCTK-1.0.1-research-extension/cudd-2.3.0.1/cudd/cudd.h); 19–28, 37–46 | `4df3809f046dfb292c9901bd6946331bedf584aba2eb953084bff46d46d28288` | `4df3809f046dfb292c9901bd6946331bedf584aba2eb953084bff46d46d28288` |
| CUDD special original notices | [cudd-2.3.0.1/cudd/cuddAddOp.c](../mctk/MCTK-1.0.1-research-extension/cudd-2.3.0.1/cudd/cuddAddOp.c); 11–23 | `822b3190782877ef2733fd97be3fbd2c997c1e662170dc5c21468fcc989cea20` | `822b3190782877ef2733fd97be3fbd2c997c1e662170dc5c21468fcc989cea20` |
| CUDD special original notices | [cudd-2.3.0.1/cudd/cuddBddOp.c](../mctk/MCTK-1.0.1-research-extension/cudd-2.3.0.1/cudd/cuddBddOp.c); 11–23 | `05a074ab17666148093b972f8c4f850c75bd74d23638e224c343ce9d6c9e78e6` | `05a074ab17666148093b972f8c4f850c75bd74d23638e224c343ce9d6c9e78e6` |
| MTR | [cudd-2.3.0.1/mtr/mtr.h](../mctk/MCTK-1.0.1-research-extension/cudd-2.3.0.1/mtr/mtr.h); 21–30 | `2f49e5d0ff9bd44ff5140cbd1ba42b221f03dd21bf64bb944e0dbbf8af03f028` | `2f49e5d0ff9bd44ff5140cbd1ba42b221f03dd21bf64bb944e0dbbf8af03f028` |
| ST | [cudd-2.3.0.1/st/st.h](../mctk/MCTK-1.0.1-research-extension/cudd-2.3.0.1/st/st.h); 1–12 | `ec9b700de2caa1efb41f63dd3ec6df2e5999827db3a5e20086f8d8e271852b95` | `ec9b700de2caa1efb41f63dd3ec6df2e5999827db3a5e20086f8d8e271852b95` |
| ST | [cudd-2.3.0.1/st/st.c](../mctk/MCTK-1.0.1-research-extension/cudd-2.3.0.1/st/st.c); 1–12 | `b0722c0589f7cf4174633ccf1131cc9d8d514ed72a511ca271d4b109b007cc1c` | `b0722c0589f7cf4174633ccf1131cc9d8d514ed72a511ca271d4b109b007cc1c` |
| cudd_util | [cudd-2.3.0.1/util/pipefork.c](../mctk/MCTK-1.0.1-research-extension/cudd-2.3.0.1/util/pipefork.c); 1–29, 43–47 | `05ed5bae670b157bcfbc13a0cd0ab5412edec4fd2163848ddc1232c4b5b6da94` | `deb55b238414b23cd0c422b5996d546bfcf75e88ac2af376d8dd2dff60ebb802` |
| cudd_util | [cudd-2.3.0.1/util/util.h](../mctk/MCTK-1.0.1-research-extension/cudd-2.3.0.1/util/util.h); 1–18 | `c176d9542efdb48f9225039f5a0e09c9d76d625601f627105f716110d3995140` | `c176d9542efdb48f9225039f5a0e09c9d76d625601f627105f716110d3995140` |
| DDDMP | [cudd-2.3.0.1/dddmp/README](../mctk/MCTK-1.0.1-research-extension/cudd-2.3.0.1/dddmp/README); 1–13, 20–27 | `e81209f601046a220d634085c14651e9895c73c4cbd0898e28610eb25fa0e44b` | `e81209f601046a220d634085c14651e9895c73c4cbd0898e28610eb25fa0e44b` |
| DDDMP | [cudd-2.3.0.1/dddmp/dddmp.h](../mctk/MCTK-1.0.1-research-extension/cudd-2.3.0.1/dddmp/dddmp.h); 11–14, 20–32 | `83ab56f23e4c22826abcda8ddf5d463df1f8be35b879eebca0da793cd5b429f8` | `83ab56f23e4c22826abcda8ddf5d463df1f8be35b879eebca0da793cd5b429f8` |
| Mnemosyne | [cudd-2.3.0.1/mnemosyne/mnemosyne.h](../mctk/MCTK-1.0.1-research-extension/cudd-2.3.0.1/mnemosyne/mnemosyne.h); 3–28 | `79111f970151fb617b56d83c6b25eee1088439d95708ea8a5a98ff4ff31b3fcd` | `79111f970151fb617b56d83c6b25eee1088439d95708ea8a5a98ff4ff31b3fcd` |
| SIS interface | [cudd-2.3.0.1/sis/cuddBdd.h](../mctk/MCTK-1.0.1-research-extension/cudd-2.3.0.1/sis/cuddBdd.h); 7–35 | `a90ce95230022fabfdc88c17bc725c9b1ad805d0f504486d591e4fd3b3693af1` | `a90ce95230022fabfdc88c17bc725c9b1ad805d0f504486d591e4fd3b3693af1` |
| SIM | [nusmv/src/sim/sim.h](../mctk/MCTK-1.0.1-research-extension/nusmv/src/sim/sim.h); 13–41 | `72dbb756d2eec97af11700dc0e2d6485497c0a05ae5d911ac6b95a5cd2acaddd` | `72dbb756d2eec97af11700dc0e2d6485497c0a05ae5d911ac6b95a5cd2acaddd` |
| RBC | [nusmv/src/rbc/rbc.h](../mctk/MCTK-1.0.1-research-extension/nusmv/src/rbc/rbc.h); 13–41 | `c715038e8a7937c4f0b396ca66411f3bede5d274bf5f942a0edb682a77c8b7fd` | `c715038e8a7937c4f0b396ca66411f3bede5d274bf5f942a0edb682a77c8b7fd` |
| zChaff optional information | [nusmv/README.zChaff](../mctk/MCTK-1.0.1-research-extension/nusmv/README.zChaff); 1–11, 18–36 | `381bfa7d12635cf4555d12567c59c8a414f26c2956ac2d860c887b317263de14` | `381bfa7d12635cf4555d12567c59c8a414f26c2956ac2d860c887b317263de14` |

The only standalone license-named original regular member is `nusmv/LGPL-2.1`. No separate original files named `LICENSE`, `COPYING` or `COPYRIGHT` occur in the locked archive. Other notices occur inside source/documentation files; absent filenames do not erase them. Original spelling in the README is retained.

No MIT, Apache, CC BY or single MCTK/LGPL label is applied to the entire third-party tree. The [MCTK scope](MCTK_LICENSE_SCOPE.md) distinguishes the 28 research-arrangement entries from original upstream contents.
