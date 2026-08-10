import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILLS = sorted((ROOT / "skills").glob("*/SKILL.md"))


class ReleaseContractTests(unittest.TestCase):
    def test_release_documents_exist(self) -> None:
        for path in (
            "README.md",
            "README_CN.md",
            "README_EN.md",
            "CHANGELOG.md",
            "docs/architecture.md",
            "docs/career-state.md",
            "docs/migration.md",
            "docs/evaluation.md",
        ):
            self.assertTrue((ROOT / path).is_file(), path)

    def test_readmes_link_every_skill(self) -> None:
        for readme_name in ("README.md", "README_CN.md"):
            text = (ROOT / readme_name).read_text(encoding="utf-8")
            for skill in SKILLS:
                name = skill.parent.name
                self.assertIn(f"skills/{name}/SKILL.md", text, f"{readme_name}: {name}")

    def test_bilingual_readmes_are_cross_linked(self) -> None:
        english = (ROOT / "README.md").read_text(encoding="utf-8")
        chinese = (ROOT / "README_CN.md").read_text(encoding="utf-8")
        legacy_english = (ROOT / "README_EN.md").read_text(encoding="utf-8")
        self.assertIn("README_CN.md", english)
        self.assertIn("README.md", chinese)
        self.assertIn("README.md", legacy_english)

    def test_skill_core_files_remain_compact(self) -> None:
        for skill in SKILLS:
            words = re.findall(r"\S+", skill.read_text(encoding="utf-8"))
            self.assertLessEqual(len(words), 500, f"{skill}: {len(words)} words")

    def test_no_personal_candidate_data_is_committed(self) -> None:
        forbidden = (
            "\u5d14\u6e5b\u6797",
            "cuizhan" + "lin@",
            "Zhanlin" + " Cui resume",
        )
        for path in ROOT.rglob("*"):
            if not path.is_file() or ".git" in path.parts:
                continue
            try:
                text = path.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                continue
            for token in forbidden:
                self.assertNotIn(token, text, str(path))

    def test_evaluation_suite_has_broad_scenario_coverage(self) -> None:
        scenarios = list((ROOT / "evals" / "scenarios").glob("*.md"))
        self.assertGreaterEqual(len(scenarios), 13)
        self.assertTrue((ROOT / "evals" / "scenarios" / "career-state-protocol.md").is_file())
        self.assertTrue((ROOT / "evals" / "scenarios" / "end-to-end.md").is_file())

    def test_release_records_static_and_behavioral_status_honestly(self) -> None:
        result = ROOT / "evals" / "results" / "v0.1.0-static.md"
        microtests = ROOT / "evals" / "scenarios" / "high-risk-microtests.md"
        self.assertTrue(result.is_file())
        self.assertTrue(microtests.is_file())
        text = result.read_text(encoding="utf-8")
        self.assertIn("Static contract status: PASS", text)
        self.assertIn("Behavioral forward-test status: NOT RUN", text)


if __name__ == "__main__":
    unittest.main()
