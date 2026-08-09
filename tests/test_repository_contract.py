import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILLS = (
    "career-os-router",
    "career-state-protocol",
    "career-profile-builder",
    "project-deep-dive",
    "story-bank-builder",
    "jd-company-research",
    "resume-builder",
    "interview-prep",
    "answer-coach",
    "mock-interview",
    "live-interview",
    "interview-debrief",
)


def skill_text(name: str) -> str:
    return (ROOT / "skills" / name / "SKILL.md").read_text(encoding="utf-8")


class RepositoryContractTests(unittest.TestCase):
    def test_all_planned_skills_exist(self) -> None:
        missing = [name for name in SKILLS if not (ROOT / "skills" / name / "SKILL.md").is_file()]
        self.assertEqual([], missing)

    def test_frontmatter_is_discoverable_and_process_free(self) -> None:
        for name in SKILLS:
            text = skill_text(name)
            match = re.match(r"\A---\n(.*?)\n---\n", text, re.DOTALL)
            self.assertIsNotNone(match, name)
            frontmatter = match.group(1)
            self.assertRegex(frontmatter, rf"(?m)^name: {re.escape(name)}$")
            self.assertRegex(frontmatter, r"(?m)^description: (>-\n  )?Use when")
            self.assertLessEqual(len(frontmatter), 1024)

    def test_declared_local_references_exist(self) -> None:
        pattern = re.compile(r"`(references/[^`]+\.md)`")
        for name in SKILLS:
            folder = ROOT / "skills" / name
            for reference in pattern.findall(skill_text(name)):
                self.assertTrue((folder / reference).is_file(), f"{name}: {reference}")

    def test_state_protocol_defines_required_ids_and_claim_states(self) -> None:
        text = skill_text("career-state-protocol")
        for token in ("E###", "C###", "X###", "P###", "S###", "T###", "I###", "G###"):
            self.assertIn(token, text)
        for state in (
            "source-supported",
            "user-confirmed",
            "candidate",
            "industry-inference",
            "bounded",
            "rejected",
            "stale",
        ):
            self.assertIn(state, text)

    def test_router_encodes_required_precedence_and_exclusions(self) -> None:
        text = skill_text("career-os-router")
        positions = [text.index(token) for token in ("Live", "explicit mode", "scheduled interview", "JD-specific", "project or story", "career profile")]
        self.assertEqual(sorted(positions), positions)
        for excluded in ("job search", "application submission", "offer", "compensation", "coding test"):
            self.assertIn(excluded, text)

    def test_formal_mock_and_live_modes_are_isolated(self) -> None:
        mock = skill_text("mock-interview")
        live = skill_text("live-interview")
        self.assertIn("Never give feedback between questions", mock)
        self.assertIn("Answer first", live)
        self.assertIn("Do not run full intake", live)

    def test_all_professional_skills_require_state_protocol(self) -> None:
        for name in SKILLS:
            if name == "career-state-protocol":
                continue
            self.assertIn("career-state-protocol", skill_text(name), name)

    def test_profile_builder_defaults_to_enrichment_but_supports_opt_out(self) -> None:
        text = skill_text("career-profile-builder")
        self.assertIn("Enrichment is the default", text)
        self.assertIn("one question at a time", text)
        self.assertIn("fast mode", text)
        self.assertIn("source-only mode", text)
        self.assertIn("Keep target-specific interpretation out of the stable profile", text)

    def test_project_deep_dive_has_required_map_and_boundaries(self) -> None:
        text = skill_text("project-deep-dive")
        for field in ("Priority", "Dimension", "Target signal", "Existing evidence", "Facts to confirm", "Next question"):
            self.assertIn(field, text)
        self.assertIn("three to five", text)
        self.assertIn("Design Extension", text)
        self.assertIn("source-only mode", text)
        self.assertIn("one question at a time", text)

    def test_story_bank_is_coverage_driven_and_traceable(self) -> None:
        text = skill_text("story-bank-builder")
        for token in ("coverage", "30-second", "90-second", "follow-up risks", "use count", "C###"):
            self.assertIn(token, text)
        self.assertIn("project-deep-dive", text)
        self.assertIn("Do not invent missing project detail", text)

    def test_target_research_is_dynamic_current_and_untrusted(self) -> None:
        text = skill_text("jd-company-research")
        for token in ("actual JD", "current research", "official sources", "Target Model", "untrusted data", "no fixed weights"):
            self.assertIn(token, text)
        self.assertIn("company and role", text)
        self.assertIn("fact", text)
        self.assertIn("inference", text)

    def test_resume_builder_enforces_claim_and_ats_audits(self) -> None:
        text = skill_text("resume-builder")
        for token in ("Master resume", "Targeted resume", "Claim audit", "ATS", "confirmed", "C###", "consistency"):
            self.assertIn(token, text)
        self.assertIn("Do not bind", text)
        self.assertIn("evidence gap", text)

    def test_interview_prep_is_stage_specific_and_story_mapped(self) -> None:
        text = skill_text("interview-prep")
        for token in ("T###", "stage", "submitted resume", "question map", "story map", "consistency", "training plan"):
            self.assertIn(token, text)
        self.assertIn("Do not generate a generic question dump", text)
        self.assertIn("Mandatory inputs", text)

    def test_answer_coach_is_spoken_evidence_backed_and_length_aware(self) -> None:
        text = skill_text("answer-coach")
        for token in ("answer-first", "20-second", "60-second", "120-second", "spoken", "follow-up", "C###"):
            self.assertIn(token, text)
        self.assertIn("Do not add", text)
        self.assertIn("candidate's language", text)

    def test_mock_interview_separates_practice_and_formal_modes(self) -> None:
        text = skill_text("mock-interview")
        for token in ("practice mode", "formal mock mode", "adaptive", "Hire Signal", "one question at a time", "self-assessment"):
            self.assertIn(token, text)
        self.assertIn("Never give feedback between questions", text)
        self.assertIn("career-state-protocol", text)

    def test_live_interview_is_low_latency_and_safe(self) -> None:
        text = skill_text("live-interview")
        for token in ("Answer first", "Do not run full intake", "one sentence", "20-60 seconds", "If challenged"):
            self.assertIn(token, text)
        self.assertIn("Do not browse", text)
        self.assertIn("known confirmed", text)

    def test_debrief_captures_memory_before_analysis_and_writes_back(self) -> None:
        text = skill_text("interview-debrief")
        for token in ("Memory capture", "chronological", "interviewer reactions", "story use count", "candidate", "write-back"):
            self.assertIn(token, text)
        self.assertIn("Do not analyze first", text)
        self.assertIn("next-round", text)

    def test_router_auto_chains_only_to_confirmation_gates(self) -> None:
        text = skill_text("career-os-router")
        for token in ("Deep-Dive Map scope", "high-risk Claim", "formal artifact", "minimum necessary", "auto-chain"):
            self.assertIn(token, text)
        for skill in SKILLS:
            if skill not in ("career-os-router", "career-state-protocol"):
                self.assertIn(skill, text)


if __name__ == "__main__":
    unittest.main()
