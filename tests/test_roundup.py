import importlib.util
import json
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
DATA = ROOT / "data" / "providers_2026.json"


def load_module(name: str, path: pathlib.Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(module)
    return module


class RoundupTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.readme = README.read_text(encoding="utf-8")
        cls.data = json.loads(DATA.read_text(encoding="utf-8"))
        cls.benchmark = load_module("cost_benchmark", ROOT / "scripts" / "cost_benchmark.py")
        cls.demo = load_module("fetch_listingrail_demo", ROOT / "scripts" / "fetch_listingrail_demo.py")

    def test_disclosure_is_up_front(self):
        self.assertIn("Disclosure: I built and run Listingrail", self.readme[:1500])
        self.assertIn("Listingrail", self.data["disclosure"])

    def test_no_em_or_en_dashes(self):
        for path in (README, DATA):
            text = path.read_text(encoding="utf-8")
            self.assertNotIn("\u2014", text, path.name)
            self.assertNotIn("\u2013", text, path.name)

    def test_no_banned_hype_words(self):
        lowered = self.readme.lower()
        for word in ("delve", "seamless", "leverage", "game-changer", "unlock", "tapestry"):
            self.assertNotIn(word, lowered, word)

    def test_required_competitors_present(self):
        slugs = {p["slug"] for p in self.data["providers"]}
        expected = {
            "listingrail",
            "realtyapi",
            "rentcast",
            "realie",
            "attom",
            "batchdata",
            "housecanary",
            "mashvisor",
            "zillow_group",
            "apify_maxcopell_zillow",
            "scrapfly",
        }
        self.assertTrue(expected.issubset(slugs), expected - slugs)

    def test_every_provider_has_source_and_checked_date(self):
        for provider in self.data["providers"]:
            self.assertTrue(provider.get("sources"), provider["slug"])
            self.assertEqual(provider.get("checked"), "2026-12-16", provider["slug"])
            for url in provider["sources"]:
                self.assertTrue(url.startswith("https://"), url)

    def test_benchmark_math(self):
        rows = self.benchmark.benchmark_rows(self.data)
        by_key = {(r["slug"], r["label"]): r["cost_per_1000"] for r in rows}

        self.assertEqual(by_key[("listingrail", "Starter")], 1.96)
        self.assertEqual(by_key[("listingrail", "Growth")], 1.66)
        self.assertEqual(by_key[("apify_maxcopell_zillow", "FREE tier")], 2.30)
        self.assertEqual(by_key[("apify_maxcopell_zillow", "GOLD tier")], 1.30)
        self.assertEqual(by_key[("realtyapi", "PRO")], 2.45)
        self.assertEqual(by_key[("rentcast", "Foundation")], 74.00)
        self.assertEqual(by_key[("realie", "Tier 1")], 40.00)
        self.assertEqual(by_key[("batchdata", "Growth")], 10.00)
        self.assertEqual(by_key[("housecanary", "Pro + Basic API calls")], 479.00)
        self.assertEqual(by_key[("mashvisor", "Professional")], 207.50)

    def test_benchmark_table_matches_readme(self):
        rendered = self.benchmark.render_markdown(self.data)
        for line in rendered.splitlines():
            if line.startswith("|") and "---" not in line:
                self.assertIn(line, self.readme, line)

    def test_quote_only_providers_have_no_tiers(self):
        for provider in self.data["providers"]:
            if provider["slug"] in {"attom", "zillow_group", "scrapfly"}:
                self.assertEqual(provider.get("tiers"), [])

    def test_zillow_official_access_facts(self):
        zillow = next(p for p in self.data["providers"] if p["slug"] == "zillow_group")
        self.assertIn("invite only", zillow["access"])
        self.assertIn("no published price", zillow["tradeoffs"].lower())
        self.assertIn("No API pricing is published", zillow["entry_paid"])

    def test_realie_excludes_mls_listings(self):
        realie = next(p for p in self.data["providers"] if p["slug"] == "realie")
        self.assertIn("MLS listings and listing photos are excluded", realie["what_it_returns"])

    def test_demo_validator(self):
        good = {
            "demo": True,
            "listings": [{"source": "zillow", "title": "A home", "url": "https://example.com"}],
        }
        self.assertEqual(self.demo.validate_demo(good), [])
        self.assertTrue(self.demo.validate_demo({"demo": True, "listings": []}))
        bad = {"demo": False, "listings": [{"source": "zillow", "url": "https://example.com"}]}
        problems = self.demo.validate_demo(bad)
        self.assertTrue(any("demo flag" in p for p in problems))
        self.assertTrue(any("missing title" in p for p in problems))

    def test_cited_roundups_are_listed(self):
        urls = {item["url"] for item in self.data["cited_roundups"]}
        self.assertEqual(len(urls), 3)
        for url in urls:
            self.assertIn(url, self.readme)


if __name__ == "__main__":
    unittest.main()
