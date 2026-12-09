# Coordinate registration handoff

Last reviewed: 2026-12-02

## Repository guardrails

- Repository: `teststs1111/memory-search-android`
- Working branch: `fix/geometry-aware-two-line-ocr`
- Keep `main` unchanged. Do not merge, close, or open another PR.
- Existing draft PR: [#1 — explicit per-item rules for two-line reference OCR](https://github.com/teststs1111/memory-search-android/pull/1)
- Runtime OCR reads the three single-line labels in the bottom target strip only. Reference-image two-line parsing is separate.
- Gameplay must map recognized names to pre-registered coordinates. Do not add per-play board/frame/label coordinate detection.
- Chapters 1–4 remain deferred.

## Chapter 5 baseline

- Runtime dataset: `app/src/main/assets/stages/chapter_5.json`, 34 items, `dataStatus: verified`.
- Reference pair: `reference/chapter_05/annotated.jpg` and `reference/chapter_05/base.jpg`, 563×1000 coordinate basis.
- The user's requested 双眼鏡 correction is currently `sourceRect: [446, 568, 542, 608]`, normalized bounds `left=0.7922, top=0.568, right=0.9627, bottom=0.608`. This aligns with the visible purple label rectangle in the committed annotated reference; the other 33 candidate boxes were preserved.
- Re-opened the original annotated source on 2026-11-30 and visually confirmed that the complete purple backing is visible and inset from the right edge. The candidate file now records the exact source URL, rectangle, and review provenance; no arbitrary clamping or changes to the other 33 boxes were made.
- The Chapter 5 source-image alignment is reviewed offline only. Actual phone overlay alignment and live OCR behavior have not been device-verified.

## Chapter 6 review

- Chapter: 第6章「学園の中庭」.
- Reference pair: `reference/chapter_06/annotated.jpg` and `reference/chapter_06/base.jpg`, both 1404×2496. Candidate `imageSize`/`sourceRect` use the original 563×1000 coordinate basis; the render tool maps the normalized bounds onto the larger source pair after checking the matching aspect ratio.
- Catalog and candidate list contain 32 items in the same order.
- The 32 label identities/placements were reviewed against the annotated image and clean base at the same scale. 27 candidate boxes have complete visible boundaries.
- Five boxes touch the image boundary and remain pending because the full label-frame extent cannot be established from this image:
  - バードフィーダー (right edge)
  - ハンカチ (right edge)
  - スクールバッグ (right edge)
  - 鉢植え (left edge)
  - ラケット (right edge)
- Fourteen overlapping candidate pairs are recorded in `chapter_6_label_boxes.candidates.json`; these are retained for review and were not automatically adjusted.
- The latest branch detector run (45767830077) associated 32/32 seeds, but its preview rectangles are oversized/contaminated by nearby scene objects. No detector bounds were copied into the coordinate candidates. 水筒 is a red annotated label and its candidate remains visually grounded from the annotated image.
- Every candidate's normalized bounds exactly match its integer `sourceRect` against the 563×1000 reference.
- `app/src/main/assets/stages/chapter_6.json` remains `awaiting_coordinate_verification` with an empty `items` array. No Chapter 6 coordinates are enabled at runtime.
- The source image itself is edge-cropped for the five pending labels. Search for an uncropped/alternate reference before promoting those five; do not infer missing frame edges.


## Chapter 7 review

- Chapter: 第7章「心理評価センター」.
- Reference pair: `reference/chapter_07/annotated.jpg` and `reference/chapter_07/base.jpg`, both 1206×2144. Candidate coordinates use the established 563×1000 normalized basis and retain the actual source dimensions in metadata.
- Added `app/src/main/assets/stages/chapter_7_label_boxes.candidates.json` with all 35 catalog items in catalog order. Coordinates were manually traced from the annotated label backings and compared with the clean base; the OCR text-region diagnostic and connected-component detector were not used as coordinate sources.
- 25 candidate boxes have complete visible boundaries. Ten remain explicitly pending because the backing rectangle touches an image edge: ビーチボール, 壊れたロボット, 卓上カレンダー, ハサミ, ストップウォッチ, メガネ, ゴーグル, ルービックキューブ, 救急箱, ボールペン.
- 26 intersections are recorded between axis-aligned candidate bounds. Several source labels are rotated or adjacent; no overlap was auto-corrected. These overlaps are review metadata, not evidence that the original label backings physically overlap.
- The earlier OCR diagnostic found only 14 merged regions and four catalog matches; it remains diagnostic-only. A separate annotation-fill detector was added for visual diagnostics, but its components were not copied into candidate coordinates.
- `app/src/main/assets/stages/chapter_7.json` remains `awaiting_coordinate_verification` with an empty `items` array. No Chapter 7 coordinates are enabled at runtime.
- Added candidate-review tests and a clean-base/annotated comparison renderer. The Chapter 7 review workflow is branch-only, read-only, and uploads previews as an artifact.

## Workflow safety and validation

- Chapter 6 render and detector workflows previously checked out/pushed `main` with `contents: write`. They must remain branch-only, read-only, and artifact-upload-only on this working branch.
- Added a same-scale annotated/base comparison preview and focused Chapter 6 candidate-review tests.
- At commit `cc598825ffa0481324053294687b61793841ef8a`, the catalog validator, stage validator, Kotlin unit tests, debug APK build, 17 Python detector/review tests, Chapter 6 detection job, and Chapter 6 render/comparison job succeeded. The Chapter 5 ML Kit instrumented job was still running at last check; earlier run 45724732757 failed after the test started with an instrumentation process crash, so no emulator OCR pass is claimed.
- No real-device test has been performed.

## Chapter 8 review

- Chapter: 第8章「ゲームセンター(閉店)」.
- The original annotated and clean JPEG pair was fetched unchanged from the atwiki attachment URLs recorded in `app/src/main/assets/stages/chapter_8_label_boxes.candidates.json`. Both files are 1206×2144; their SHA-256 hashes are stored with the candidate data and checked by the review workflow.
- Added 33 catalog-ordered entries to `chapter_8_label_boxes.candidates.json`. 32 have manually traced candidate rectangles in the established 563×1000 coordinate basis; 26 have complete visible boundaries and six remain pending because their label backings touch an image edge: 星型クッション, ゲーム機張り紙, 作業用手袋, ドライバー, レンチ, ハンマー.
- The reference image contains a visible ポップコーン annotation label that is not in the Chapter 8 catalog, while the catalog item ネジ has no matching annotation label. Both discrepancies are recorded explicitly. No coordinate was invented for ネジ and the catalog was not silently changed.
- Twenty-one intersections between axis-aligned candidate bounds are recorded. Some are expected from rotated/adjacent label backings; none were auto-corrected.
- Candidate boxes were rendered against both the annotated and clean images at the same source dimensions. The preview confirms the 32 traced boxes map to the corresponding visible scene regions; this is an offline visual review, not a device alignment test.
- `app/src/main/assets/stages/chapter_8.json` remains `awaiting_coordinate_verification` with an empty `items` array. No Chapter 8 coordinates are enabled at runtime.
- Added seven focused Chapter 8 review tests; all seven passed locally. Added a branch-only, read-only review workflow that downloads and hash-checks the original pair, runs all Python tests plus catalog/dataset validators, renders the comparison, and uploads the sources/previews as an artifact.
- No real-device test has been performed.

## Chapter 9 review confirmation

- The existing Chapter 9 candidate dataset and aligned annotated/base comparison were rechecked from the exact source pair. The latest review workflow run 45963659191 completed successfully; artifact 15181338666 contains the source pair and comparison.
- Chapter 9 has 28 complete candidate boxes, three edge-clipped boxes (クッション, プリン, 作業用手袋), two near-edge mappings (ヘッドホン, タブレット), and missing catalog item ランチ. The two extra annotated labels 救急箱 and ハサミ remain recorded separately. Eleven axis-aligned overlap pairs are recorded; four were subsequently accepted as minor after crop review (see 2026-12-02 Chapter 9 overlap review below).
- The candidate file remains runtime-disabled. The separate `chapter_9.json` dataset now contains a 19-item partial verified subset; all other names remain pending. No Chapter 9 live-game/device alignment is claimed.

## Chapter 10 review

- Chapter: 第10章「第２沿岸区域」.
- Exact atwiki source pair: annotated `reference/chapter_10/annotated.jpg` (2016×2520; SHA-256 `c10ffa2a046edbe6bb0b948d3a4ad27fbb3ca48fbc0898dba8709971fcc199ac`) and clean base `reference/chapter_10/base.jpg` (1404×2496; SHA-256 `a7596c060e330d5f69b3e079a5218a00487b6b83747bfdef94d634b4a453cc55`).
- The annotated image was aligned to the clean base with SIFT/RANSAC: 3302 good matches, 3244 inliers, 0.982435 inlier ratio. Candidate rectangles were traced from the visible annotation backings, mapped through the homography, and normalized to the 563×1000 coordinate basis.
- Added 35 catalog-ordered candidate records. 30 boxes have complete visible boundaries; three are edge-clipped (トランシーバー and ロープ at the left edge, レンチ at the bottom edge); 木片 maps within six basis pixels of the clean base's right edge and remains near-edge pending; the catalog item バケツ has no distinct visible annotation backing. 青いバケツ is recorded with reference-only lines `バケツ` / `青`.
- Nineteen axis-aligned candidate overlaps are recorded without automatic correction. The detector was not used as a coordinate source.
- `app/src/main/assets/stages/chapter_10.json` remains `awaiting_coordinate_verification` with an empty `items` array. The Chapter 10 candidate file is explicitly runtime-disabled. No Chapter 10 coordinates are enabled for gameplay.

## Validation after Chapter 10 candidate registration

- Chapter 10 review workflow run [46115768670](https://github.com/teststs1111/memory-search-android/actions/runs/46115768670) completed successfully; artifact 15251711627 contains the original reference pair and aligned comparison preview.
- Chapter 10 focused Python tests: 7/7 passed. OCR catalog validation passed for 10 chapters / 328 labels. Stage dataset validation passed with Chapter 10 still runtime-disabled.
- Main validation run [46115768596](https://github.com/teststs1111/memory-search-android/actions/runs/46115768596): catalog validation, stage dataset validation, Kotlin unit tests, Debug APK build, and APK artifact upload all succeeded. The separate Chapter 5 ML Kit instrumented emulator job was still in progress at the last check; no success is claimed for that job.
- The first Chapter 10 review workflow attempt exposed a missing inactive-candidate `source` field. The candidate records were corrected to match the repository validator (`annotated` for visible labels; `not_found_in_annotated_reference` plus pending status for バケツ), and the subsequent review workflow passed.
- The public Chapter 10 atwiki page lists only the annotated and clean-base attachments. Its attachment-history and revision-history links returned 403, so no older/full alternative image was recovered.


## 2026-11-29 source audit: Chapters 6–7

- Re-opened the public source page [記憶探索](https://w.atwiki.jp/eden_jp/pages/46.html). Its current attachment list exposes one annotated image and one clean image for each chapter, with no additional uncropped variant listed:
  - Chapter 6: annotated `attach/46/153/第6章.jpeg`; clean `attach/46/149/第6章無加工.jpeg`.
  - Chapter 7: annotated `attach/46/154/第7章.jpeg`; clean `attach/46/150/第7章無加工.jpeg`.
  - Chapter 8: annotated `attach/46/155/第8章.jpeg`; clean `attach/46/152/第8章無加工.jpeg`.
  - Chapter 9: annotated `attach/46/156/第9章.jpeg`; clean `attach/46/151/第9章無加工.jpeg`.
  - Chapter 10: annotated `attach/46/157/第10章.jpeg`; clean `attach/46/158/第10章無加工.jpeg`.
- The page's upload-history endpoint (`/attach_backup/46.html`) and revision-history endpoint (`/backupx/46/list.html`) both returned HTTP 403. Older uploads cannot be inspected through those public links at this time.
- Re-opened the Chapter 6 and Chapter 7 annotated/clean pairs from the page and confirmed that the existing edge-clipped review lists match the visible source. Chapter 6 remains at 27 complete candidates / 5 pending; Chapter 7 remains at 25 complete candidates / 10 pending. No coordinate values were changed or promoted in this audit.
- This source-page audit is provenance only; it does not establish live-game screen alignment or authorize runtime coordinates.


## 2026-11-30 source audit: Chapters 6–10

- Re-opened the live [記憶探索 source page](https://w.atwiki.jp/eden_jp/pages/46.html) and directly opened the annotated and clean image links for Chapters 6–10. The current page lists one annotated image and one clean image per chapter; no additional uncropped attachment is listed. The source page identifies Chapter 6 as 学園の中庭, Chapter 7 as 心理評価センター, Chapter 8 as ゲームセンター(閉店), Chapter 9 as 第１補給倉庫前, and Chapter 10 as 第２沿岸区域.
- Targeted web searches combining each chapter title with representative unresolved item names did not locate another hosted copy or wider source image for Chapters 6–10. This is not proof that no private/community copy exists.
- The page's upload-history link and revision-history link were opened again and both returned HTTP 403. Older attachment versions and prior page revisions remain inaccessible through the public endpoints.
- Revalidated the Chapter 6 and 7 candidate JSON geometry on the 563×1000 basis: Chapter 6 has 32 unique catalog entries with sourceRect/bounds consistency and 27 complete / 5 edge-pending; Chapter 7 has 35 unique entries with sourceRect/bounds consistency and 25 complete / 10 edge-pending. Their runtime datasets remain empty and their candidate files remain runtime-disabled.
- Reopened the Chapter 8 annotated/clean pair and reviewed its candidate records: 26 complete, six edge-clipped pending, catalog item ネジ missing from the annotation, and extra annotation label ポップコーン. No candidate coordinates were changed. Chapter 8 runtime data remains empty.
- Added a `sourceAudit` provenance block to the Chapter 6, 7, and 8 candidate JSON files. These metadata-only commits preserve every existing candidate rectangle, pending status, overlap record, and runtime dataset. No gameplay or OCR matching code was changed.
- Chapters 9 and 10 source pairs were also reopened. Their existing review records remain unchanged: Chapter 9 retains three edge-clipped, two near-edge, and missing ランチ; Chapter 10 retains three edge-clipped, one near-edge, and missing バケツ. No alternative source was found in this pass.
- No real-device test or live-game coordinate alignment is claimed.

## 2026-12-01 partial verified registration: Chapters 6–10

- Rechecked the working branch and PR before writing. PR #1 remains open and unmerged; all changes in this run target only `fix/geometry-aware-two-line-ocr`.
- Reviewed the committed Chapter 6 and Chapter 7 annotated/clean image pairs again at original dimensions (1404×2496 and 1206×2144 respectively). Chapters 8–10 retain the prior same-scale comparison review and source-pair provenance recorded above.
- Promoted a conservative subset of complete label boxes into the runtime datasets. A candidate was eligible only when its full backing rectangle was visually grounded, its sourceRect/bounds matched on the 563×1000 normalized basis, it did not touch an image edge, it was not marked near-edge or missing, and it did not participate in any recorded axis-aligned overlap pair.
- Registered verified subsets: Chapter 6 16/32, Chapter 7 8/35, Chapter 8 15/33, Chapter 9 14/34, Chapter 10 7/35 (60 items total). Each runtime dataset is explicitly marked `registrationStatus: partial_verified_subset`; `pendingItemNames` lists every catalog item not yet registered.
- All edge-clipped, near-edge, missing-reference, and candidates involved in unaccepted overlap pairs remain candidate-only. Candidate files remain `runtimeEnabled: false`; Chapter 6 gained explicit `acceptedMinorOverlapPairs` review metadata, but no candidate sourceRect was changed and detector output was never used as a coordinate source. The accepted exceptions are limited to visually distinct label backings whose axis-aligned bounds intersect only slightly.
- Chapter 6/7 original annotated and clean image pairs are committed under `reference/chapter_06` and `reference/chapter_07` and were inspected during this run. Chapters 8–10 use the source-pair reviews and mapped coordinates documented in their candidate files and prior handoff sections.
- Runtime coordinates are generated as normalized box centers and dimensions from each selected candidate sourceRect. The existing exact-name StageTargetResolver already returns only saved items and silently omits unregistered names; a focused Kotlin test now locks in that partial-dataset behavior. No OCR matching, target-strip detection, overlay placement logic, or gameplay-time coordinate detection was changed.
- Added `tools/tests/test_partial_verified_stage_subsets.py` to validate catalog order, sourceRect/bounds consistency, edge exclusions, overlap exclusions, runtime subset membership, and normalized center/size conversion for Chapters 6–10.
- No live-game/device coordinate alignment has been tested. The coordinates are grounded against the reference-image clean base only; device alignment remains a later real-device check.
- Chapter 9 review workflow run [46593821696](https://github.com/teststs1111/memory-search-android/actions/runs/46593821696) completed successfully after the partial-subset changes. It ran 43 Python tests (one skipped because its reference image is supplied by a dedicated workflow), passed OCR catalog validation (10 chapters / 328 labels), passed stage dataset validation, rendered the same-scale comparison, and uploaded artifact 15460711686.
- The first Chapter 9 review attempt exposed stale review assertions that still required empty runtime datasets. Updated the Chapter 6–10 candidate-review tests to assert the explicit partial verified subsets. The Chapter 9 and Chapter 10 renderers now accept only the corresponding `partial_verified_subset` runtime dataset with a matching registered count and candidate-source path.
- The Chapter 10 original-reference fetch workflow run [46593821803](https://github.com/teststs1111/memory-search-android/actions/runs/46593821803) completed successfully. A pull-request trigger was added to the Chapter 10 review workflow so its renderer and source-hash validation can run on PR updates; no completed Chapter 10 review result is confirmed yet.
- The separate full branch validation (Kotlin unit tests and debug APK build) was not observable in the available run results for this pass, so no success is claimed for those jobs.

## 2026-12-02 Chapter 6 overlap triage and Chapter 7 review

- Rechecked the working branch at `db3de75abbdeb2711a0d271dc5929bb5161f7a7c`; PR #1 remains open/draft and unmerged. Chapter 6 is now 16/32 after six visually grounded items were added: バスケット, 風車, サッカーボール, 円盤, キャンディ, and 水筒. Their coordinates are calculated from unchanged candidate sourceRects.
- Recomputed all 14 Chapter 6 axis-aligned candidate-bound intersections directly from the stored integer `sourceRect` values on the 563×1000 basis. Generated a same-scale crop sheet from the exact annotated/base pair and visually reviewed each pair. Six pairs were accepted as minor, visually distinct backing rectangles: バスケット/風車 (6×4 px), 風車/双眼鏡 (2×10 px), サッカーボール/円盤 (34×3 px), 円盤/キャンディ (4×28 px), 円盤/紙飛行機 (12×14 px), and 水筒/スニーカー (55×2 px). The other eight pairs remain pending; this includes all material intersections and ラケット/スニーカー because ラケット is edge-clipped.
- The remaining eight pairs have a larger intersection in at least one rectangle. Several labels are rotated or placed very close together, so these axis-aligned intersections are a triage metric only; they do not prove the visible colored backing polygons physically overlap. No box was shrunk, shifted, or promoted based on the percentage metric.
- Updated the Chapter 6 review workflow artifact to include the exact annotated/base source pair, candidate JSON, and runtime subset alongside the comparison previews. The source pair was used to create the overlap crop sheet and visually review all 14 pairs. The earlier artifact [15576832648](https://github.com/teststs1111/memory-search-android/actions/runs/46823569691) predates the final 16-item/9-decimal runtime dataset. The Chapter 6 render workflow path filter now includes `chapter_6.json`, so the next run will publish the exact current subset. The six accepted intersections are explicitly recorded in `visualReview.acceptedMinorOverlapPairs`; candidates with any unaccepted overlap remain pending.
- Shared branch validation run [46824209061](https://github.com/teststs1111/memory-search-android/actions/runs/46824209061) completed the catalog checks, dataset validation, Kotlin unit tests, Debug APK build, and APK upload successfully. The separate Chapter 5 ML Kit instrumented job was still running at the last poll; no instrumented OCR result is claimed. The first 16-item subset attempt exposed six-decimal rounding; runtime centers/sizes were restored to nine decimals and the unit tests then passed. Chapter 6's focused detector workflow [46824209122](https://github.com/teststs1111/memory-search-android/actions/runs/46824209122) also passed and uploaded review-only diagnostics artifact 15576771708.
- Chapter 9 and Chapter 10 review workflows [46824214792](https://github.com/teststs1111/memory-search-android/actions/runs/46824214792) and [46824214728](https://github.com/teststs1111/memory-search-android/actions/runs/46824214728) completed successfully on the current branch head. The Chapter 8 review workflow's earlier failure [46593650407](https://github.com/teststs1111/memory-search-android/actions/runs/46593650407) came from running the entire test suite without Chapter 9's separately downloaded source pair; its Chapter 8 image download itself is defined and hash-pinned. The workflow is now scoped to Chapter 8 and shared subset tests so unrelated image-dependent tests do not block it.
- Chapter 7's 26 overlap pairs were reviewed in same-scale annotated/base crops. No additional item could be safely added: every apparently minor-overlap participant also has another unaccepted overlap or is edge-clipped. Its 8/35 runtime subset remains unchanged.
- No real-device test or live-game coordinate alignment is claimed.

## 2026-12-02 Chapter 8 overlap review

- The Chapter 8 source pair was downloaded in review workflow [46824749368](https://github.com/teststs1111/memory-search-android/actions/runs/46824749368), hash-checked against the candidate metadata, and rendered into a same-scale annotated/base comparison. Artifact 15576014641 contains the exact pair, candidate JSON, and comparison preview.
- Reviewed all 21 Chapter 8 AABB overlap pairs using per-pair crops. Four pairs have visually distinct complete backing rectangles with only narrow edge intersections and were explicitly accepted: キーホルダー/ラッキーボックス (5×19 px), バスケットボール/ゲームカード (1×37 px), ゲームカード/懐中電灯 (9×30 px), and 薬莢/ネジ入れ (40×1 px). These are recorded in `visualReview.acceptedMinorOverlapPairs`; no sourceRect was altered.
- Six items were added to the Chapter 8 runtime subset: キーホルダー, ラッキーボックス, バスケットボール, 懐中電灯, 薬莢, and ネジ入れ. Chapter 8 is now 15/33. The other 17 overlap pairs remain unaccepted; any candidate participating in one of those pairs remains pending, as do all six edge-clipped candidates and missing catalog item ネジ.
- The Chapter 8 review workflow was scoped to its own candidate and shared-subset tests after the previous all-tests run tried to execute image-dependent Chapter 9 tests without that chapter's downloaded source pair. The current Chapter 8 review workflow [46824749368](https://github.com/teststs1111/memory-search-android/actions/runs/46824749368) passed tests, catalog/dataset validators, rendering, and artifact upload.
- No Chapter 8 runtime OCR or live-device coordinate alignment was tested.

## 2026-12-02 Chapter 9 overlap review

- Rechecked the working branch at `d8b425bd2ac5f4fc7c0e29df51230e2f59bd5739` and confirmed PR #1 remains open and unmerged. The Chapter 9 source pair was downloaded from the hash-pinned atwiki URLs and visually reviewed from the current review artifact [15577112486](https://github.com/teststs1111/memory-search-android/actions/runs/46825289793).
- Reviewed all 11 candidate AABB intersections with same-scale crops from the exact annotated/base pair. Four pairs have distinct complete visible label backing rectangles and only narrow AABB edge/corner intersections, so they were explicitly accepted without changing any sourceRect: 懐中電灯/ペットボトル (4×23 px; 2.5372% / 3.4769%), 懐中電灯/牛乳瓶 (4×14 px; 1.5444% / 1.5326%), 牛乳瓶/缶詰 (3×2 px; 0.1642% / 0.4208%), and ビニールテープ/スプーン (24×2 px; 1.1483% / 2.8402%).
- The other seven pairs remain unaccepted and their participants remain pending: リンゴ/ほうき, ヘッドホン/タブレット, 木製スタンプ/トランシーバー, リュック/スニーカー, 鍵/プリン, プリン/弁当箱, and スプーン/作業用手袋. In particular, the backpack/sneaker backings visibly overlap; the 木製スタンプ/トランシーバー intersection is substantial; and the clipped プリン / 作業用手袋 candidates cannot be promoted.
- Five additional items were registered from unchanged, visually grounded sourceRects: 懐中電灯, ペットボトル, 牛乳瓶, 缶詰, and ビニールテープ. Chapter 9 is now 19/34. スプーン remains pending because its other overlap with edge-clipped 作業用手袋 is unaccepted. Candidate data stays runtime-disabled; no detector output or gameplay-time coordinate detection was used.
- Added focused tests for the exact accepted-pair set and recomputed intersection metrics. The shared partial-subset test continues to derive the eligible set from accepted/unaccepted overlap metadata, edge/near-edge status, and sourceRect geometry.
- No runtime OCR, overlay code, or device alignment was changed or tested.

## Next work

1. Review Chapter 10's 19 AABB overlap pairs using same-scale crops; accept only individually grounded, visually distinct label backings with narrow intersections.
2. Continue searching for uncropped alternatives for edge-clipped and missing labels across Chapters 6–10. Do not fill missing bounds from scene objects or detector confidence.
3. Preserve the 65 registered items across Chapters 6–10 and the Chapter 5 baseline. Chapters 1–4 remain deferred. Do not change runtime matching or add per-play coordinate detection.


## 2026-12-03 consistency audit and Chapter 10 overlap gate

- Confirmed the working branch exists as `fix/geometry-aware-two-line-ocr`; PR #1 remains open and unmerged. No changes were made to `main`. The available branch-search response identifies the branch but does not expose its head SHA; the repository's recent-commit search returned default-branch history, so that list was not treated as proof of this branch's HEAD.
- Re-read the five candidate/runtime JSON pairs and recomputed the eligibility rule from each candidate's explicit accepted overlap pairs, edge/near-edge/missing lists, visual-review status, and normalized sourceRect/bounds. Runtime membership matches the computed eligible set exactly for every chapter: Ch6 16/32, Ch7 8/35, Ch8 15/33, Ch9 19/34, Ch10 7/35. Total is 65 registered items across Chapters 6–10. This corrects the stale 60-item total in the earlier 2026-12-02 handoff paragraph; the later chapter-by-chapter counts and actual JSON files already represent 65.
- Chapter 10 has 19 AABB overlap pairs and currently no accepted minor-overlap pairs. Recomputed the safe subset from its metadata: exactly seven runtime items (ショベル, 工具箱, サーフボード, 赤パラソル, 浮き輪, ペットボトル, スイムフィン). All 28 remaining catalog names are pending. This matches `chapter_10.json`; no candidate or runtime coordinate was changed.
- Rechecked Chapter 10 candidate provenance: source pair hashes and SIFT/RANSAC alignment metadata are present; detector output is explicitly not used as coordinate source. However, the original image bytes are not available in the current repository-file response, and the image host is inaccessible to the available page viewer in this run. Therefore no visual overlap pair was newly accepted. All 19 pairs remain review-gated; no speculative promotion was made.
- The partial-subset validator's eligibility algorithm was independently mirrored against all five current candidate/runtime pairs; all five counts and ordered runtime name lists matched. This was a data audit, not a fresh execution of the repository's Python/Kotlin CI.
- Next safe task: obtain the exact Chapter 10 annotated/base image pair through the existing hash-pinned review workflow artifact, inspect all 19 same-scale crops, and accept only visually distinct complete backings with narrow AABB intersections. If the artifact cannot be retrieved, leave Chapter 10 at 7/35 and proceed to provenance/overlap audit of Chapter 7 without altering its eight registered items.


## 2026-12-04 Chapter 10 source-artifact overlap review

- Reconfirmed branch head before work: `fix/geometry-aware-two-line-ocr` at `12c864e4d0f41a116ce20f2588418a58abf6d316`. PR #1 remains open, draft, and unmerged. No writes were made to `main`.
- Retrieved the exact Chapter 10 review artifact `15691464939` from workflow run [47051724210](https://github.com/teststs1111/memory-search-android/actions/runs/47051724210). The ZIP contains the hash-pinned annotated source, clean base, candidate JSON, and same-scale comparison preview. Inspected the full comparison and generated a crop sheet for all 19 stored AABB overlap pairs from the clean base.
- The image evidence confirms that AABB intersection is only a triage signal: several intersections arise from nearby/rotated label areas, but the cropped clean-base scene alone does not consistently establish two distinct complete label-backings inside both mapped rectangles. Larger ambiguous cases include サングラス/缶ジュース, 缶ジュース/青いバケツ, ドライバー/レンチ, and 釣り竿/砂の城. Edge/near-edge cases remain excluded. No pair met the strict approval criterion in this review, so `acceptedMinorOverlapPairs` remains empty; no sourceRect was changed and no additional runtime item was promoted.
- Chapter 10 remains 7/35 runtime items: ショベル, 工具箱, サーフボード, 赤パラソル, 浮き輪, ペットボトル, スイムフィン. The other 28 names remain pending; candidate JSON remains `runtimeEnabled: false`.
- Current branch validation run [47051716480](https://github.com/teststs1111/memory-search-android/actions/runs/47051716480): catalog validation, stage dataset validation, Kotlin unit tests, Debug APK build, and APK upload all succeeded. The separate `reference-image-mlkit` job failed at “Run Japanese ML Kit OCR against Chapter 5 reference image”; the failure is isolated to that instrumented OCR step, and no ML Kit success or device validation is claimed.
- Chapter 9 review [47051724441](https://github.com/teststs1111/memory-search-android/actions/runs/47051724441), Chapter 10 review [47051724210](https://github.com/teststs1111/memory-search-android/actions/runs/47051724210), and Chapter 9/10 source-fetch workflows [47051724513](https://github.com/teststs1111/memory-search-android/actions/runs/47051724513) / [47051724416](https://github.com/teststs1111/memory-search-android/actions/runs/47051724416) completed successfully. This is repository CI and offline source review only; no live-game overlay alignment was tested.
- Next work: investigate the failed Chapter 5 instrumented OCR job from its uploaded test report and emulator log without changing runtime semantics; then continue the next unresolved overlap audit in chapter order. Keep Chapter 10 at 7/35 unless stronger source evidence supports a complete distinct backing rectangle.


## 2026-12-05 Chapter 5 ML Kit failure diagnosis

- Reconfirmed the active working branch via the latest successful Chapter 9/10 review workflow runs: `fix/geometry-aware-two-line-ocr`, head SHA `d5308cc7fb5f5eadeef90dce922e675c6e6e4cad`. PR #1 remains open, draft, and unmerged. No changes were made to `main`.
- Retrieved and inspected instrumented-test artifact `15694778277` from branch validation run [47051716480](https://github.com/teststs1111/memory-search-android/actions/runs/47051716480). The test did not crash or time out: it completed OCR in 291.915 seconds and failed the assertion at `Chapter5ReferenceOcrInstrumentedTest.kt:56` because `輸送書類` was absent from the exact-name matches.
- The raw ML Kit output contains two separate blocks: `輸送` at approximately x=304..423, y=2294..2369 and `富類` at x=299..423, y=2369..2429. The intended lower row is visibly misrecognized as `富類` rather than the expected `書類`. The upper/lower geometry is consistent with a stacked pair, but the current explicit pattern only accepts `輸送` + `書類`; therefore the geometry gate is not the failing condition. The test's other target, `バリケード`, is present in two OCR blocks (`パリ` and `ケード`) but was not reached as an assertion because the first assertion fails.
- The log also contains unrelated Google Play services / emulator timeout warnings, but the test reaches a deterministic JUnit assertion with full OCR diagnostics. The primary observed failure is a Japanese glyph substitution in the second row, not an instrumentation process crash.
- No matcher alias was added in this run: accepting `富類` as `書類` without a narrowly scoped reference-only rule and regression test could create an unsafe false positive. Runtime bottom-strip OCR semantics and all coordinate datasets remain unchanged.
- Current CI evidence from run [47051716480](https://github.com/teststs1111/memory-search-android/actions/runs/47051716480): catalog validation, dataset validation, Kotlin unit tests, Debug APK build, and APK artifact upload succeeded; the separate ML Kit instrumented reference-image test failed as described above. The latest Chapter 9 and Chapter 10 review workflows [47282536329](https://github.com/teststs1111/memory-search-android/actions/runs/47282536329) and [47282536360](https://github.com/teststs1111/memory-search-android/actions/runs/47282536360) completed successfully, including source download/hash checks, focused review tests, validators, comparison rendering, and artifact upload.
- Coordinate status is unchanged: Chapters 6–10 retain 65 registered items (16/32, 8/35, 15/33, 19/34, 7/35). Chapter 10 remains 7/35; no new overlap was approved. The next coordinate task remains Chapter 7's unresolved overlap audit after preserving Chapter 6's prior 14-pair review. No live-game/device coordinate alignment has been tested.


## 2026-12-06 follow-up: Chapter 7 review gate and ML Kit rerun log

- Re-read the branch handoff and Chapter 7 candidate/runtime datasets on `fix/geometry-aware-two-line-ocr`. Chapter 7 remains 8/35; the ten edge-clipped names and all 26 AABB intersections remain recorded. Its runtime subset contains only the eight previously verified names. No candidate or runtime coordinate was changed because the exact Chapter 7 image bytes/crop artifact could not be retrieved in this run; the public image host is inaccessible to the available fetcher and no matching branch artifact run ID was exposed by the repository tools. No overlap was promoted from rectangle arithmetic alone.
- Revalidated the candidate policy against the current Chapter 7 JSON: the 26 intersecting pairs involve 25 distinct names; all ten edge-clipped entries are separately pending. The current runtime list is disjoint from every unaccepted overlap participant and every edge-clipped item. This is a metadata consistency check, not a new visual approval.
- Inspected the full GitHub Actions job log for branch-validation run [47487398767](https://github.com/teststs1111/memory-search-android/actions/runs/47487398767). The ordinary validation job succeeded: catalog validation, stage validation, Kotlin unit tests, and Debug APK build/upload all passed. The separate `reference-image-mlkit` job failed. Its log shows the instrumented test was marked FAILED, followed by Gradle reporting that the instrumentation process crashed; therefore this run must not be described as only a clean assertion failure or as a successful OCR run. The uploaded test-report artifact is [15919846211](https://github.com/teststs1111/memory-search-android/actions/runs/47487398767/artifacts/15919846211); its JUnit XML and logcat are the next evidence needed to distinguish the assertion failure from the subsequent process termination. The prior run's observed `輸送` + `富類` glyph substitution remains a hypothesis for this rerun, not a confirmed diagnosis of run 47487398767.
- No OCR matcher alias, runtime behavior, coordinate, or overlay code was changed. No device test or live-game alignment is claimed.
- Next safe work: retrieve artifact 15919846211 and inspect the actual JUnit XML/logcat; in parallel, obtain the Chapter 7 hash-pinned source pair through its dedicated review workflow/artifact. Keep Chapter 7 at 8/35 until image crops can be visually reviewed. Continue chapters in order and preserve all pending statuses.

## 2026-12-07 Chapter 5 ML Kit artifact reinspection

- Reconfirmed the working branch name fix/geometry-aware-two-line-ocr. The Chapter 5 instrumented-test artifact 15919846211 belongs to workflow run [47487398767](https://github.com/teststs1111/memory-search-android/actions/runs/47487398767), whose metadata records head branch fix/geometry-aware-two-line-ocr and head SHA 8bb241d5d300604460955f1c62bca1500b07702a. The artifact is the exact test output for that commit.
- Downloaded and inspected the ZIP. JUnit XML records one failed test, zero assertion details, and explicitly says: Instrumentation run failed due to Process crashed. The test process started at 06:23:04 and the test case ran for 281.843 seconds; Gradle reports total case time 310.238 seconds. The result textproto reports INSTRUMENTATION_FAILED, not a structured assertion failure.
- The test logcat shows severe emulator-wide instability during the same test window: repeated unrelated process SIGKILL exits, Bluetooth native SIGABRTs, Google Play services Chimera proxy failures, a Google Play services persistent-process fatal exception caused by a PID/security failure, and extensive system-server/Binder monitor contention. The instrumentation runner process PID 3684 is itself killed by SIGKILL at 06:27:45.637. This is the direct recorded mechanism behind the instrumentation process crash.
- Captured device meminfo reports approximately 2.53 GB MemTotal and 1.45 GB MemAvailable, with 1.87 GB swap free. This completion-time snapshot does not prove an OOM event; no explicit low-memory-killer/OOM-kill record for the instrumentation PID was found. Evidence supports emulator/system-image instability or process termination during a long ML Kit run, but does not establish memory exhaustion as the cause.
- The previous run's 輸送 + 富類 recognition output belongs to a different run and must not be treated as the result of this rerun. This artifact contains no usable OCR assertion message; the HTML/JUnit failure body is empty. No OCR text-level diagnosis can be made for run 47487398767.
- No code, candidate coordinate, runtime dataset, OCR matcher, or gameplay behavior was changed. This is a log/artifact diagnosis only. No real-device test or live-game alignment is claimed.
- Next safe validation: isolate the instrumented job with a dedicated emulator profile and fewer background Google services, and capture per-test process/memory diagnostics before interpreting OCR output. Do not add a text alias based on the previous run's separate 富類 result. Coordinate work remains unchanged at 65/169 across Chapters 6–10 (16/32, 8/35, 15/33, 19/34, 7/35); Chapter 7 remains next in overlap-review order.


## 2026-12-08 Chapter 7 artifact reinspection and Chapter 5 ML Kit rerun

- Reconfirmed branch `fix/geometry-aware-two-line-ocr` at `f1142b9d6d7bc557ee040907a69d6607570603eb`; PR #1 remains open and unmerged. All writes in this run target this branch only.
- Retrieved the exact Chapter 7 review artifact `15459723320` from workflow run [46593647216](https://github.com/teststs1111/memory-search-android/actions/runs/46593647216). It contains the hash-pinned annotated/base pair, full same-scale candidate comparison, fill-mask diagnostic, and candidate JSON. Inspected the full comparison and diagnostic preview. The ten edge-clipped candidates remain correctly marked pending. The 26 AABB intersections remain a conservative gate: the comparison shows several rotated/adjacent label regions and intersections where the clean scene does not independently establish two distinct complete backing rectangles. No additional pair met the approval criterion; Chapter 7 stays at 8/35 and no sourceRect or runtime coordinate was changed.
- The fill-mask/component preview is diagnostic only: its yellow regions include scene objects and broad areas, so it is not a valid source for replacing manually traced annotation rectangles. Detector/component output was not promoted into candidate coordinates.
- Retrieved and inspected the latest Chapter 5 ML Kit artifact `16037330290` from run [47764273682](https://github.com/teststs1111/memory-search-android/actions/runs/47764273682). JUnit XML reports one failed test, zero structured assertion details, and `Instrumentation run failed due to Process crashed`; the testcase duration is 48.198 seconds (suite duration 85.634 seconds). The captured logcat shows extensive system_server/Binder monitor contention and unrelated background service failures, including Bluetooth service death and tombstoned Google service processes. It does not contain a usable OCR output/assertion body for this run. The device meminfo snapshot reports 1,516,200 kB MemAvailable, but this is only a snapshot and does not rule out transient pressure; no explicit OOM-kill record for the test process was found. Therefore this run does not establish either a Japanese glyph-recognition failure or OOM as the cause. The previous 輸送 + 富類 result belongs to a different run and is not attributed to this one.
- The ordinary validation job in run [47764273682](https://github.com/teststs1111/memory-search-android/actions/runs/47764273682) succeeded: OCR catalog validation, stage dataset validation, Kotlin unit tests, Debug APK build, and APK upload. Only the separate `reference-image-mlkit` job failed. This was GitHub Actions emulator testing, not a real-device test.
- Coordinate status remains unchanged at 65/169 across Chapters 6–10: Ch6 16/32, Ch7 8/35, Ch8 15/33, Ch9 19/34, Ch10 7/35. Chapter 5 baseline, including its 34 existing boxes, remains unchanged. Candidate files remain runtime-disabled; no per-play coordinate detection, live bottom-label OCR semantics, or three-target highlight behavior was changed.
- Next work: continue with Chapter 6's remaining unaccepted overlap pairs in chapter order, using same-scale per-pair crops from its exact annotated/base pair. Keep any pair pending unless both complete label backings are visually distinct. Separately isolate the Chapter 5 instrumented test environment and capture an OCR dump before asserting, so a future failure can distinguish model output from instrumentation termination.
- No real-device alignment or live gameplay test has been performed.


## 2026-12-09 Chapter 6 remaining-overlap crop audit

- Reconfirmed the actual branch ref through the GitHub branches API: `fix/geometry-aware-two-line-ocr` at `4be9079ac63f3acab128659535fbbb971ff607fc`. PR #1 remains open, draft, and unmerged; no changes were made to `main`.
- Retrieved the Chapter 6 same-scale review artifact `15577152506` from render workflow [46825284381](https://github.com/teststs1111/memory-search-android/actions/runs/46825284381). The archive contains the original annotated/base pair, candidate JSON, full comparison, and candidate-box preview. Rechecked the pair's source dimensions (1404×2496) against the 563×1000 coordinate basis and reviewed the eight overlap pairs not already in `acceptedMinorOverlapPairs` using side-by-side annotated/clean crops.
- No additional pair met the existing strict acceptance rule. Specific reasons: バケツ／ネズミぬいぐるみ has a 6-pixel-high but 78-pixel-wide AABB intersection (468 px²; 13.3% / 8.7% of the boxes), so the glow rectangles still overlap materially; ネズミぬいぐるみ／鈴 overlaps 25×40 px (18.5% / 40.1%); 双眼鏡／傘 overlaps 43×33 px (30.5% / 45.2%); 紙飛行機／虫メガネ overlaps 70×11 px (14.4% / 21.8%); スニーカー／ヘッドホン overlaps 64×22 px (30.5% / 24.7%); 虫メガネ／カチューシャ overlaps 25×15 px (10.6% / 8.5%) without enough separation margin to waive the gate; カチューシャ／サンドイッチ overlaps 86×23 px (44.6% / 34.5%). ラケット／スニーカー is also excluded because ラケット is edge-clipped and cannot be promoted even though its intersection is only 49×3 px.
- This crop review distinguishes the clean scene objects from the annotated label backing rectangles; it does not justify shrinking or moving the sourceRect values. The six previously accepted minor pairs remain the only accepted exceptions. No candidate rectangle was changed and no additional runtime coordinate was promoted.
- Independently revalidated Chapter 6 data: 32 candidate records, 32 unique item IDs and names, all normalized bounds exactly match their integer sourceRect on the 563×1000 basis, 14 AABB intersection pairs, six accepted minor pairs, five edge-clipped entries, and 16 runtime entries with 16 pending names. The runtime subset contains no participant in an unaccepted overlap pair and remains `partial_verified_subset`. Candidate file remains `runtimeEnabled: false`.
- Chapter 6 therefore remains 16/32. This is an offline reference-image review only; it does not establish device-screen alignment or gameplay accuracy. No runtime OCR, exact-name matching, three-target highlight behavior, or gameplay-time coordinate detection was changed. No real-device test was performed.
- Next coordinate task: proceed to Chapter 7's 26 overlap pairs in order, using its exact hash-pinned annotated/base artifact. Preserve its current 8/35 subset unless individual crops support a clearly complete, distinct label backing.
