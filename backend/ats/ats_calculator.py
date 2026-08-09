class ATSCalculator:

    SKILL_WEIGHT = 0.70
    SECTION_WEIGHT = 0.20
    CONTACT_WEIGHT = 0.10

    TOTAL_RESUME_SECTIONS = 6


    @staticmethod
    def calculate_skill_score(
        found_skills,
        required_skills,
    ):
        """
        Calculate weighted skill-match score.

        required_skills can contain:
        - JobRequiredSkill objects
        - Skill objects
        """

        if not required_skills:
            return 0

        found_names = {
            skill.lower().strip()
            for skill in found_skills
        }

        total_weight = 0
        matched_weight = 0

        for required in required_skills:

            if hasattr(required, "skill"):

                skill = required.skill
                weight = required.weight or 1

            else:

                skill = required
                weight = 1

            skill_name = (
                skill.name
                .lower()
                .strip()
            )

            total_weight += weight

            if skill_name in found_names:
                matched_weight += weight

        if total_weight == 0:
            return 0

        score = (
            matched_weight
            / total_weight
        ) * 100

        return round(score, 2)


    @classmethod
    def calculate_section_score(
        cls,
        detected_sections,
    ):
        """
        Calculate resume section completeness.

        Supported sections:
        Skills
        Education
        Experience
        Projects
        Summary
        Certifications
        """

        if not detected_sections:
            return 0

        detected_count = len(
            set(detected_sections)
        )

        detected_count = min(
            detected_count,
            cls.TOTAL_RESUME_SECTIONS,
        )

        score = (
            detected_count
            / cls.TOTAL_RESUME_SECTIONS
        ) * 100

        return round(score, 2)


    @staticmethod
    def calculate_contact_score(
        email_found,
        phone_found,
    ):
        """
        Contact score:

        Email + Phone = 100
        Only one      = 50
        Neither       = 0
        """

        if email_found and phone_found:
            return 100

        if email_found or phone_found:
            return 50

        return 0


    @classmethod
    def calculate_final_score(
        cls,
        skill_score,
        section_score,
        contact_score,
    ):
        """
        Final ATS Score:

        Skills   = 70%
        Sections = 20%
        Contact  = 10%
        """

        final_score = (
            (skill_score * cls.SKILL_WEIGHT)
            +
            (section_score * cls.SECTION_WEIGHT)
            +
            (contact_score * cls.CONTACT_WEIGHT)
        )

        return round(
            final_score,
            2,
        )


    @classmethod
    def calculate(
        cls,
        found_skills,
        required_skills,
        detected_sections=None,
        email_found=False,
        phone_found=False,
    ):
        """
        Complete ATS calculation.

        Returns component scores + final score.
        """

        skill_score = (
            cls.calculate_skill_score(
                found_skills,
                required_skills,
            )
        )

        section_score = (
            cls.calculate_section_score(
                detected_sections or []
            )
        )

        contact_score = (
            cls.calculate_contact_score(
                email_found,
                phone_found,
            )
        )

        final_score = (
            cls.calculate_final_score(
                skill_score,
                section_score,
                contact_score,
            )
        )

        return {
            "skill_score": skill_score,
            "section_score": section_score,
            "contact_score": contact_score,
            "final_score": final_score,
        }