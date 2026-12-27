import copy
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import benchmark as bm  # noqa: E402
import build  # noqa: E402

BROKERS = ROOT / "editions/2026-10-05-insurance-brokers"


def derived(edition, surface="all", scope="all"):
    meta, _, cells = bm.load_edition(ROOT / "editions" / edition)
    row = next(r for r in cells if r["surface"] == surface and r["scope"] == scope)
    return bm.derive(meta, row)


class PublishedNumbers(unittest.TestCase):
    """Numbers already published in the source studies must come out the same."""

    def check(self, row, **expected):
        self.assertEqual({k: row[k] for k in expected}, expected)

    def test_law_firms(self):
        self.check(derived("2026-09-21-law-firms"), mentions="29", distinct_companies="24", runs_valid="5")

    def test_geo_agencies(self):
        self.check(derived("2026-10-01-geo-agencies"), runs_total="30", runs_valid="28", mentions="156",
                   distinct_companies="41", companies_for_half_of_mentions="6")
        for surface, distinct in {"chatgpt": "7", "gemini": "15", "perplexity": "16", "claude": "16",
                                  "google_ai_mode": "17"}.items():
            self.check(derived("2026-10-01-geo-agencies", surface), distinct_companies=distinct)

    def test_insurance_brokers(self):
        self.check(derived("2026-10-05-insurance-brokers"), runs_total="100", runs_valid="91",
                   distinct_companies="160", companies_per_valid_response="5.2")
        # The source study shows 5.5 (Perplexity) and 4.3 (Claude): the exact means are
        # 5.55 and 4.35, and this repository rounds halves up. See docs/verification.md.
        published = {"chatgpt": ("20", "45", "4.8", "90.0"), "gemini": ("11", "41", "6.8", "100.0"),
                     "perplexity": ("20", "51", "5.6", "100.0"), "google_ai_mode": ("20", "55", "5.1", "100.0"),
                     "claude": ("20", "49", "4.4", "90.0")}
        for surface, (valid, distinct, mean, share) in published.items():
            self.check(derived("2026-10-05-insurance-brokers", surface), runs_valid=valid,
                       distinct_companies=distinct, companies_per_valid_response=mean,
                       pct_with_recommendation=share)


class Rules(unittest.TestCase):
    def setUp(self):
        self.meta, self.header, self.cells = bm.load_edition(BROKERS)
        self.meta, self.cells = copy.deepcopy(self.meta), copy.deepcopy(self.cells)

    def errors(self):
        return " ".join(bm.validate_meta(self.meta, BROKERS.name)
                        or bm.validate_cells(self.meta, self.header, self.cells))

    def test_all_editions_are_valid(self):
        for folder in bm.edition_dirs():
            self.assertEqual(bm.validate_edition(folder), [], folder.name)

    def test_company_name_is_rejected(self):
        self.cells[0]["mention_counts"] = "Some Broker"
        self.assertIn("no names", self.errors())

    def test_valid_plus_invalid(self):
        self.cells[0]["runs_invalid"] = "8"
        self.assertIn("valid + invalid", self.errors())

    def test_surfaces_must_add_up(self):
        row = next(r for r in self.cells if r["surface"] == "chatgpt")
        row.update(responses_with_recommendation="19", responses_without_name="1")
        self.assertIn("do not add up", self.errors())

    def test_company_counts_once_per_answer(self):
        self.cells[0]["mention_counts"] = "92" + self.cells[0]["mention_counts"][2:]
        self.assertIn("once per answer", self.errors())

    def test_future_date(self):
        self.meta["date_end"] = "2999-01-01"
        self.assertIn("future", self.errors())

    def test_conflict_of_interest_is_required(self):
        self.meta["conflict_of_interest"] = " "
        self.assertIn("conflict_of_interest", self.errors())

    def test_design_must_match_runs(self):
        self.meta["runs_per_prompt"] = 3
        self.assertIn("the design declares 150", self.errors())

    def test_unmeasured_source_stays_empty(self):
        row = derived("2026-11-13-website-creation", "claude")
        self.assertEqual(row["responses_with_source"], "")
        self.assertEqual(row["src_press"], "")

    def test_pilot_has_no_concentration(self):
        row = derived("2026-09-21-law-firms")
        self.assertEqual((row["hhi"], row["top_company_share_pct"]), ("", ""))

    def test_pilot_has_no_comparability_group(self):
        self.assertEqual(derived("2026-09-21-law-firms")["comparability_group"], "")

    def test_a_different_design_changes_the_group(self):
        before = bm.comparability_group(self.meta)
        self.meta["runs_per_prompt"] = 3
        self.assertNotEqual(before, bm.comparability_group(self.meta))

    def test_rounding(self):
        self.assertEqual([bm.pct(1, 3), bm.pct(2, 3), bm.pct(1, 8), bm.pct(0, 5), bm.pct(1, 0)],
                         ["33.3", "66.7", "12.5", "0.0", ""])


class Files(unittest.TestCase):
    def test_generated_files_are_up_to_date(self):
        for name, text in build.outputs().items():
            self.assertEqual((ROOT / name).read_text(encoding="utf-8"), text, name)

    def test_dictionary_covers_every_column(self):
        lines = (ROOT / "data/dictionary.csv").read_text(encoding="utf-8").splitlines()[1:]
        self.assertEqual([line.split(",")[0] for line in lines], bm.BENCHMARK_COLUMNS)


if __name__ == "__main__":
    unittest.main()
