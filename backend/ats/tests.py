from types import SimpleNamespace

from django.test import TestCase

from .ats_calculator import ATSCalculator


class ATSCalculatorTests(TestCase):

    def make_required_skill(
        self,
        name,
        weight,
    ):
        skill = SimpleNamespace(
            name=name
        )

        return SimpleNamespace(
            skill=skill,
            weight=weight,
        )

    def test_weighted_skill_score(self):

        required_skills = [
            self.make_required_skill(
                "Python",
                10,
            ),
            self.make_required_skill(
                "Django",
                8,
            ),
            self.make_required_skill(
                "Git",
                2,
            ),
        ]

        found_skills = [
            "Python",
            "Git",
        ]

        score = (
            ATSCalculator
            .calculate_skill_score(
                found_skills,
                required_skills,
            )
        )

        # Matched:
        # Python = 10
        # Git = 2
        #
        # Total = 20
        #
        # 12 / 20 × 100 = 60%

        self.assertEqual(
            score,
            60.0,
        )

    def test_skill_matching_is_case_insensitive(self):

        required_skills = [
            self.make_required_skill(
                "Python",
                10,
            )
        ]

        score = (
            ATSCalculator
            .calculate_skill_score(
                ["PYTHON"],
                required_skills,
            )
        )

        self.assertEqual(
            score,
            100.0,
        )

    def test_no_required_skills_returns_zero(self):

        score = (
            ATSCalculator
            .calculate_skill_score(
                ["Python"],
                [],
            )
        )

        self.assertEqual(
            score,
            0,
        )

    def test_section_score_for_three_sections(self):

        sections = [
            "skills",
            "education",
            "projects",
        ]

        score = (
            ATSCalculator
            .calculate_section_score(
                sections
            )
        )

        # 3 / 6 = 50%

        self.assertEqual(
            score,
            50.0,
        )

    def test_all_sections_returns_100(self):

        sections = [
            "skills",
            "education",
            "experience",
            "projects",
            "summary",
            "certifications",
        ]

        score = (
            ATSCalculator
            .calculate_section_score(
                sections
            )
        )

        self.assertEqual(
            score,
            100.0,
        )

    def test_contact_score_with_email_and_phone(self):

        score = (
            ATSCalculator
            .calculate_contact_score(
                email_found=True,
                phone_found=True,
            )
        )

        self.assertEqual(
            score,
            100,
        )

    def test_contact_score_with_only_email(self):

        score = (
            ATSCalculator
            .calculate_contact_score(
                email_found=True,
                phone_found=False,
            )
        )

        self.assertEqual(
            score,
            50,
        )

    def test_contact_score_with_no_contact(self):

        score = (
            ATSCalculator
            .calculate_contact_score(
                email_found=False,
                phone_found=False,
            )
        )

        self.assertEqual(
            score,
            0,
        )

    def test_final_ats_formula(self):

        score = (
            ATSCalculator
            .calculate_final_score(
                skill_score=60,
                section_score=50,
                contact_score=100,
            )
        )

        # Skills:
        # 60 × 70% = 42
        #
        # Sections:
        # 50 × 20% = 10
        #
        # Contact:
        # 100 × 10% = 10
        #
        # Final = 62%

        self.assertEqual(
            score,
            62.0,
        )

    def test_complete_calculation_returns_breakdown(self):

        required_skills = [
            self.make_required_skill(
                "Python",
                10,
            ),
            self.make_required_skill(
                "Django",
                10,
            ),
        ]

        result = ATSCalculator.calculate(
            found_skills=["Python"],
            required_skills=required_skills,
            detected_sections=[
                "skills",
                "education",
                "projects",
            ],
            email_found=True,
            phone_found=True,
        )

        self.assertEqual(
            result["skill_score"],
            50.0,
        )

        self.assertEqual(
            result["section_score"],
            50.0,
        )

        self.assertEqual(
            result["contact_score"],
            100,
        )

        self.assertEqual(
            result["final_score"],
            55.0,
        )