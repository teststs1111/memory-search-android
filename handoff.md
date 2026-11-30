# Coordinate registration handoff

Last reviewed: 2026-11-30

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
- Chapter 9 remains candidate-only: 28 complete boxes, three edge-clipped boxes (クッション, プリン, 作業用手袋), two near-edge mappings (ヘッドホン, タブレット), and missing catalog item ランチ. The two extra annotated labels 救急箱 and ハサミ remain recorded separately. Eleven axis-aligned overlap pairs remain unadjusted.
- `app/src/main/assets/stages/chapter_9.json` remains empty and awaiting verification. No Chapter 9 coordinates are enabled at runtime.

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
- Repeated independent web searches using each chapter title and the affected item names did not locate another hosted copy or wider source image for Chapters 6–10. This is a search result, not proof that no private/community copy exists.
- The page's upload-history link and revision-history link were opened again and both returned HTTP 403. Older attachment versions and prior page revisions remain inaccessible through the public endpoints.
- Revalidated the Chapter 6 and 7 candidate JSON geometry on the 563×1000 basis: Chapter 6 has 32 unique catalog entries with sourceRect/bounds consistency and 27 complete / 5 edge-pending; Chapter 7 has 35 unique entries with sourceRect/bounds consistency and 25 complete / 10 edge-pending. Their runtime datasets remain empty and their candidate files remain runtime-disabled.
- Reopened the Chapter 8 annotated/clean pair and reviewed its candidate records: 26 complete, six edge-clipped pending, catalog item ネジ missing from the annotation, and extra annotation label ポップコーン. No candidate coordinates were changed. Chapter 8 runtime data remains empty.
- Added a `sourceAudit` provenance block to the Chapter 6, 7, and 8 candidate JSON files. These metadata-only commits preserve every existing candidate rectangle, pending status, overlap record, and runtime dataset. No gameplay or OCR matching code was changed.
- Chapters 9 and 10 source pairs were also reopened. Their existing review records remain unchanged: Chapter 9 retains three edge-clipped, two near-edge, and missing ランチ; Chapter 10 retains three edge-clipped, one near-edge, and missing バケツ. No alternative source was found in this pass.
- No real-device test or live-game coordinate alignment is claimed.

## Next work

1. Continue with Chapter 9's unresolved source cases, then Chapter 10, using the same alternate-source search. Do not estimate missing rectangle edges or promote candidates without a complete reference.
2. If no better source appears, keep the affected items pending and keep Chapters 6–10 runtime datasets empty. Preserve the Chapter 5 baseline and all runtime matching/highlight behavior.
3. Revisit any item only when a wider annotated reference or user-provided exact source becomes available; a live-game screenshot is required only to validate actual screen alignment, not to invent missing annotation-frame geometry.
