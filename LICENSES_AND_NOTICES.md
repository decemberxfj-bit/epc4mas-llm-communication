# Licenses and notices — final candidate index

This is a multi-license research-artifact candidate. No single root LICENSE covers the repository. This index explains the approved arrangements for the supplied core files; it does not replace component terms or assert that a public distribution or new license grant has taken place.

## Exact per-artifact scope

| Arrangement | Entries | Scope |
|---|---:|---|
| MIT | 1165 | 43 independent Python research files, 447 executable SMV models, 671 model-checking queries, four runtime JSON files |
| CC-BY-4.0 | 1681 | 1664 independent research data/document files, three B source manifests, six B auxiliary documents and eight C historical-audit documents |
| MCTK inherited arrangement | 28 | 11 comm files, seven accepted original source/build modifications, three historical build scripts, seven research patches |
| Original MCTK/NuSMV file terms | 930 | Existing component-specific terms and notices |
| Original CUDD component file terms | 374 | 361 regular files and 13 original Unix symbolic links |
| Other original bundled component terms | 1 | Original mixed-component source archive |
| Total | 4179 | 4166 regular files and 13 symbolic links |

The exact core scope is [PUBLIC_LICENSE_MAP.csv](PUBLIC_LICENSE_MAP.csv): 4,179 data rows retaining the original artifact IDs, repository-relative paths, entry types, SHA-256 identities and approved license categories. Each row points to an available legal text or scope/notice index. For a symbolic link, SHA-256 covers the original link-target bytes, not the referenced file. This is not a parent-directory blanket license. The eleven release-support files, including this index and the CSV itself, are outside those core rows; the map does not assign them a new license. Complete contribution and review records remain outside the public candidate.

## MIT

`licenses/MIT.txt` contains the complete standard MIT text with the five authors' confirmed 2026 joint copyright notice. The wording is recorded in `COPYRIGHT_AND_ATTRIBUTION.md`. No placeholder remains. This does not attribute each file's handwritten implementation to all five people or relicense a third-party dependency.

The four runtime JSON files are `models/m5/certificate_binding.json`, `models/m5/contract.json`, `models/m5/engine_contract.json` and `models/m6/protocol.json`, relative to the accepted public payload root.

## CC BY 4.0

`licenses/CC-BY-4.0.txt` is the unchanged full official English Legal Code, including the original accompanying information. The five confirmed collection attribution subjects are Xingwang Xu, Chaoyu Han, Rong Zhou, Donghua Li, and Yuye Lv. The collection wording does not establish individual-file authorship. Attribution and modification guidance is in `COPYRIGHT_AND_ATTRIBUTION.md`.

The three source manifests are under `mctk/build_context/historical_project/patches/{m1,m2,m3}/source_manifest.json`. The 14 auxiliary and historical-audit documents retain their Codex-assisted preparation provenance and the file identities accepted by the responsible author during P01. This does not imply that every listed research author individually drafted or separately reviewed every document. `data/m6_3/study_protocol.json` remains a CC BY research protocol. No CC BY scheme is extended to software code or third-party components.

## MCTK and original components

The 28 research entries follow the responsible author's accepted MCTK original-license inheritance arrangement. The component and file-level boundaries remain in `licenses/MCTK_LICENSE_SCOPE.md` and `licenses/THIRD_PARTY_NOTICES_INDEX.md`, retained byte-for-byte from the accepted P04 preparation package.

The original `mctk/MCTK-1.0.1-research-extension/nusmv/LGPL-2.1` remains unchanged. There is no new root LGPL replacing it. NuSMV, CUDD, MTR, ST and other bundled components retain their original texts. `mctk/MCTK-1.0.1-research-extension/cudd-2.3.0.1/util/pipefork.c` is counted among the seven accepted modifications but its original CUDD declarations are not overwritten by that category. Optional bundled/component information does not establish a mandatory runtime dependency.

## License for the seven publication-support documents

The five authors have jointly approved **CC BY 4.0** (SPDX: `CC-BY-4.0`) as the license arrangement for the original content in these seven publication-support files:

1. [README.md](README.md)
2. [CITATION.cff](CITATION.cff)
3. [MODEL_PROVENANCE.md](MODEL_PROVENANCE.md)
4. [CODE_AND_DATA_AVAILABILITY.md](CODE_AND_DATA_AVAILABILITY.md)
5. [LICENSES_AND_NOTICES.md](LICENSES_AND_NOTICES.md)
6. [COPYRIGHT_AND_ATTRIBUTION.md](COPYRIGHT_AND_ATTRIBUTION.md)
7. [PUBLIC_LICENSE_MAP.csv](PUBLIC_LICENSE_MAP.csv)

The arrangement applies only to original explanatory text, expression, document organization, and the original selection and arrangement of the license map, to the extent the authors hold the relevant rights. Collection attribution is to Xingwang Xu, Chaoyu Han, Rong Zhou, Donghua Li, and Yuye Lv; it does not assert individual-file authorship. See the full [CC BY 4.0 Legal Code](licenses/CC-BY-4.0.txt) and the collection-attribution guidance in [COPYRIGHT_AND_ATTRIBUTION.md](COPYRIGHT_AND_ATTRIBUTION.md).

This scope does not extend to underlying facts, official MIT or Creative Commons legal texts, MCTK/NuSMV/CUDD or other third-party source code, third-party copyright and NOTICE statements, original upstream licenses, or quoted third-party material. The map's own original selection and arrangement are distinct from the licenses of the 4,179 core artifacts it describes. Those core categories and counts remain unchanged; the seven support documents are not added to the 1,681 core CC BY entries.

The four retained files `licenses/MIT.txt`, `licenses/CC-BY-4.0.txt`, `licenses/MCTK_LICENSE_SCOPE.md` and `licenses/THIRD_PARTY_NOTICES_INDEX.md` remain outside the earlier seven-file decision. Their original bytes, legal texts and notices remain unchanged. The original explanatory content in the latter two indexes is covered by the separate supplemental arrangement below; the official legal texts in `licenses/MIT.txt` and `licenses/CC-BY-4.0.txt` are not included in that arrangement.

These are final license arrangements prepared in a local candidate. This preparation does not perform a public distribution or an actual new license grant; application accompanies separately authorized formal distribution. Original third-party rights and terms remain unaffected.

## Supplemental license for the two P04 explanatory indexes

Under a separate author-confirmed decision, the five authors have jointly approved **CC BY 4.0** (SPDX: `CC-BY-4.0`) as the license arrangement for original content in these two explanatory indexes:

1. [licenses/MCTK_LICENSE_SCOPE.md](licenses/MCTK_LICENSE_SCOPE.md)
2. [licenses/THIRD_PARTY_NOTICES_INDEX.md](licenses/THIRD_PARTY_NOTICES_INDEX.md)

This supplemental arrangement applies only to original explanatory text, expression, organization, selection and arrangement, to the extent the authors hold the relevant rights. Collection attribution is to Xingwang Xu, Chaoyu Han, Rong Zhou, Donghua Li, and Yuye Lv; it does not assert that every author individually drafted or separately reviewed either index. See the full [CC BY 4.0 Legal Code](licenses/CC-BY-4.0.txt) and the collection-attribution guidance in [COPYRIGHT_AND_ATTRIBUTION.md](COPYRIGHT_AND_ATTRIBUTION.md).

Underlying facts, official MIT or Creative Commons legal texts, third-party source code, copyright and NOTICE statements, original upstream licenses, and quoted third-party materials are outside this supplemental scope. The indexes do not relicense the components or materials they describe. Their original contents and third-party notices remain unchanged.

This separate two-file arrangement supplements the earlier seven-file decision. The eleven support files therefore comprise nine files with an original-content CC BY arrangement and two retained official legal-text files. The 4,179 core-artifact rows and their license categories remain unchanged; the nine support files are not added to the 1,681 core CC BY entries.

## Use and publication status

Choose terms by the actual file and component; these bookkeeping categories do not create a homogeneous license for the whole third-party tree. SPDX candidate identifiers are only MIT and CC-BY-4.0 where already assigned. No new headers or per-file SPDX declarations are inserted.

Confirmed scope and wording are distinct from applying a new research license through formal distribution. This local candidate does not assert an authorized public release. Existing upstream licenses remain in place. Actual publication requires separate authorization; the index and map do not override or replace any original terms.

Paths in PUBLIC_LICENSE_MAP.csv and the scope descriptions above are relative to this candidate repository root. The core research files are supplied at those paths. Component indexes retained under `licenses/` specify their repository-root reference convention. Internal audit manifests and complete review archives are not part of this public candidate.
