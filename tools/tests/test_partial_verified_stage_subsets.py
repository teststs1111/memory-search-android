import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
STAGES = ROOT / "app" / "src" / "main" / "assets" / "stages"
ALLOWED_REVIEW_STATUSES = {
    "visually_grounded_candidate",
    "visually_grounded_manual_red_label",
}


def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def expected_registered_items(candidate):
    review = candidate.get("visualReview", {})
    overlap_names = {
        name
        for pair in review.get("overlappingCandidatePairs", [])
        for name in pair
    }
    pending_names = set(review.get("edgeClippedItemNames", []))
    pending_names.update(review.get("nearEdgeItemNames", []))
    pending_names.update(review.get("missingCatalogItemNames", []))
    width = candidate["imageSize"]["width"]
    height = candidate["imageSize"]["height"]
    result = []
    for item in candidate["items"]:
        rect = item.get("sourceRect")
        bounds = item.get("bounds")
        if not rect or not bounds:
            continue
        if item.get("visualReviewStatus") not in ALLOWED_REVIEW_STATUSES:
            continue
        if str(item.get("status", "")).startswith("pending"):
            continue
        if item["itemName"] in overlap_names or item["itemName"] in pending_names:
            continue
        x1, y1, x2, y2 = rect
        if not (0 < x1 < x2 < width and 0 < y1 < y2 < height):
            continue
        expected = (x1 / width, y1 / height, x2 / width, y2 / height)
        actual = (
            bounds["left"], bounds["top"], bounds["right"], bounds["bottom"]
        )
        if any(abs(a - b) > 1e-6 for a, b in zip(actual, expected)):
            raise AssertionError(f"sourceRect/bounds mismatch: {item['itemName']}")
        result.append(item)
    return result


class PartialVerifiedStageSubsetTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog = read_json(STAGES / "item_catalogs.json")

    def test_chapters_six_to_ten_register_only_complete_non_overlapping_boxes(self):
        for chapter_number in range(6, 11):
            with self.subTest(chapter=chapter_number):
                stage_id = f"chapter_{chapter_number}"
                candidate_path = STAGES / f"{stage_id}_label_boxes.candidates.json"
                runtime_path = STAGES / f"{stage_id}.json"
                candidate = read_json(candidate_path)
                runtime = read_json(runtime_path)
                catalog_names = next(
                    chapter["itemNames"]
                    for chapter in self.catalog["chapters"]
                    if chapter["stageId"] == stage_id
                )
                expected = expected_registered_items(candidate)
                expected_names = [item["itemName"] for item in expected]
                runtime_items = runtime["items"]
                runtime_names = [item["itemName"] for item in runtime_items]

                self.assertEqual(candidate["runtimeEnabled"], False)
                self.assertNotEqual(candidate["dataStatus"], "verified")
                self.assertEqual(runtime["dataStatus"], "verified")
                self.assertEqual(runtime["registrationStatus"], "partial_verified_subset")
                self.assertEqual(
                    runtime["candidateSource"],
                    f"app/src/main/assets/stages/{stage_id}_label_boxes.candidates.json",
                )
                self.assertEqual(runtime["registeredItemCount"], len(runtime_items))
                self.assertEqual(runtime["catalogItemCount"], len(catalog_names))
                self.assertEqual(runtime_names, expected_names)
                self.assertEqual(
                    runtime["pendingItemNames"],
                    [name for name in catalog_names if name not in set(expected_names)],
                )

                candidate_by_name = {item["itemName"]: item for item in candidate["items"]}
                self.assertEqual(
                    len(runtime_items),
                    len({item["itemId"] for item in runtime_items}),
                )
                for item in runtime_items:
                    source = candidate_by_name[item["itemName"]]
                    x1, y1, x2, y2 = source["sourceRect"]
                    width = candidate["imageSize"]["width"]
                    height = candidate["imageSize"]["height"]
                    expected_values = (
                        (x1 + x2) / (2 * width),
                        (y1 + y2) / (2 * height),
                        (x2 - x1) / width,
                        (y2 - y1) / height,
                    )
                    actual_values = (
                        item["x"], item["y"], item["width"], item["height"]
                    )
                    for actual, expected_value in zip(actual_values, expected_values):
                        self.assertAlmostEqual(actual, expected_value, places=8)

    def test_no_runtime_item_participates_in_recorded_overlap(self):
        for chapter_number in range(6, 11):
            with self.subTest(chapter=chapter_number):
                stage_id = f"chapter_{chapter_number}"
                candidate = read_json(STAGES / f"{stage_id}_label_boxes.candidates.json")
                runtime = read_json(STAGES / f"{stage_id}.json")
                overlap_names = {
                    name
                    for pair in candidate.get("visualReview", {}).get(
                        "overlappingCandidatePairs", []
                    )
                    for name in pair
                }
                runtime_names = {item["itemName"] for item in runtime["items"]}
                self.assertTrue(runtime_names.isdisjoint(overlap_names))


if __name__ == "__main__":
    unittest.main()
