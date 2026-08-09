from django.db import transaction

from jobs.models import JobRole, Skill
from resume.validators import ResumeContentValidator
from courses.models import Course, CourseRecommendation

from .models import (
    ResumeAnalysis,
    ExtractedSkill,
    ATSScore,
    MissingSkill,
    Recommendation,
)

from .parser import ResumeParser
from .skill_extractor import SkillExtractor
from .ats_calculator import ATSCalculator

class ATSService:

    @staticmethod
    @transaction.atomic
    def analyze_resume(resume):

        # ---------- Extract Resume Text ----------

        text = ResumeParser.extract_text(
            resume.resume_file.path
        )

        is_valid_resume, validation_result = (
            ResumeContentValidator.validate(text)
        )

        if not is_valid_resume:
            raise ValueError(validation_result)

        found_skill_names = SkillExtractor.extract(text)

        analysis, _ = ResumeAnalysis.objects.update_or_create(
            resume=resume,
            defaults={
                "extracted_text": text,
                "total_skills": 0,
            }
        )

        # ---------- Clear Old Records ----------

        analysis.extracted_skills.all().delete()
        ATSScore.objects.filter(resume=resume).delete()

        # ---------- Save Extracted Skills ----------

        all_skills = Skill.objects.all()

        skill_map = {
            skill.name.lower(): skill
            for skill in all_skills
        }

        matched_skills = []

        for name in found_skill_names:

            skill = skill_map.get(name.lower())

            if skill:

                matched_skills.append(skill)

                ExtractedSkill.objects.create(
                    analysis=analysis,
                    skill=skill,
                    confidence_score=100
                )

        analysis.total_skills = len(matched_skills)
        analysis.save()

        # ---------- Calculate ATS for Every Job ----------

        # ---------- Calculate ATS for Every Job ----------

        jobs = JobRole.objects.all()

        for job in jobs:

            required_skill_objects = list(
                job.required_skills.select_related("skill")
            )

            required_skills = [
                obj.skill
                for obj in required_skill_objects
            ]

            score_data = ATSCalculator.calculate(
                found_skill_names,
                required_skill_objects,
                detected_sections=validation_result.get(
                    "detected_sections",
                    [],
                ),
                email_found=validation_result.get(
                    "email_found",
                    False,
                ),
                phone_found=validation_result.get(
                    "phone_found",
                    False,
                ),
            )

            ats = ATSScore.objects.create(
                resume=resume,
                job_role=job,
                score=score_data["final_score"],
                skill_score=score_data["skill_score"],
                section_score=score_data["section_score"],
                contact_score=score_data["contact_score"],
            )

            score = score_data["final_score"]

            # ---------- Missing Skills ----------

            found_lower = {
                skill_name.lower()
                for skill_name in found_skill_names
            }

            missing_skill_objects = []

            for skill in required_skills:

                if skill.name.lower() not in found_lower:

                    MissingSkill.objects.create(
                        ats_score=ats,
                        skill=skill,
                    )

                    missing_skill_objects.append(skill)
            # ---------- Course Recommendations ----------

            for priority, missing_skill in enumerate(
                missing_skill_objects,
                start=1,
            ):
                matching_courses = (
                    Course.objects
                    .filter(
                        skill=missing_skill,
                        is_active=True,
                    )
                    .order_by(
                        "-is_free",
                        "-rating",
                        "title",
                    )[:3]
                )

                for course in matching_courses:
                    CourseRecommendation.objects.create(
                        ats_score=ats,
                        course=course,
                        reason=(
                            f"{missing_skill.name} is a missing skill "
                            f"for the {job.title} role. This course can "
                            f"help you improve this skill."
                        ),
                        priority=priority,
                    )
            # ---------- Recommendation ----------

            if score < 60:

                Recommendation.objects.create(
                    ats_score=ats,
                    title="Improve Resume",
                    description="Add more required skills for this job role.",
                    priority=1
                )

            elif score < 80:

                Recommendation.objects.create(
                    ats_score=ats,
                    title="Good Resume",
                    description="Improve a few missing skills to increase ATS.",
                    priority=2
                )

            else:

                Recommendation.objects.create(
                    ats_score=ats,
                    title="Excellent Resume",
                    description="Your resume matches most job requirements.",
                    priority=3
                )

        return analysis 
