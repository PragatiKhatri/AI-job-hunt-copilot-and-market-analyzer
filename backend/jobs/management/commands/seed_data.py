from django.core.management.base import BaseCommand

from jobs.models import (
    SkillCategory,
    Skill,
    JobRole,
    JobRequiredSkill,
)


class Command(BaseCommand):

    help = "Seed skill categories, skills, job roles and weighted requirements."

    def handle(self, *args, **kwargs):

        # =====================================================
        # SKILL CATEGORIES
        # =====================================================

        category_names = [
            "Programming",
            "Web Development",
            "Databases",
            "Data Science",
            "Machine Learning & AI",
            "Tools & Version Control",
        ]

        categories = {}

        for name in category_names:
            category, _ = SkillCategory.objects.get_or_create(
                name=name
            )

            categories[name] = category

        # =====================================================
        # SKILLS
        # =====================================================

        skills_by_category = {

            "Programming": [
                "Python",
                "Java",
                "PHP",
            ],

            "Web Development": [
                "Django",
                "Flask",
                "FastAPI",
                "HTML",
                "CSS",
                "JavaScript",
                "Bootstrap",
                "REST API",
            ],

            "Databases": [
                "SQL",
                "MySQL",
                "PostgreSQL",
                "Database Design",
            ],

            "Data Science": [
                "Pandas",
                "NumPy",
                "Matplotlib",
                "Statistics",
                "Data Visualization",
                "Excel",
                "Power BI",
                "Tableau",
            ],

            "Machine Learning & AI": [
                "Machine Learning",
                "Scikit-learn",
                "TensorFlow",
                "PyTorch",
                "NLP",
                "spaCy",
            ],

            "Tools & Version Control": [
                "Git",
                "GitHub",
                "Postman",
            ],
        }

        skill_objects = {}

        for category_name, skill_names in skills_by_category.items():

            category = categories[category_name]

            for skill_name in skill_names:

                skill, _ = Skill.objects.get_or_create(
                    name=skill_name,
                    defaults={
                        "category": category
                    }
                )

                # Keep category correct even if skill existed earlier
                if skill.category_id != category.id:
                    skill.category = category
                    skill.save(
                        update_fields=["category"]
                    )

                skill_objects[skill_name] = skill

        # =====================================================
        # JOB ROLE DEFINITIONS
        # =====================================================

        job_roles = {

            "Python Developer": {
                "description": (
                    "Develop backend applications, APIs and automation "
                    "solutions using Python and modern frameworks."
                ),
                "skills": {
                    "Python": 10,
                    "Django": 9,
                    "REST API": 9,
                    "SQL": 8,
                    "MySQL": 7,
                    "Git": 5,
                    "GitHub": 4,
                    "JavaScript": 4,
                    "HTML": 3,
                    "CSS": 3,
                },
            },

            "Django Developer": {
                "description": (
                    "Build secure and scalable web applications using "
                    "Django, databases and REST APIs."
                ),
                "skills": {
                    "Python": 10,
                    "Django": 10,
                    "REST API": 9,
                    "SQL": 8,
                    "PostgreSQL": 8,
                    "MySQL": 7,
                    "Git": 5,
                    "GitHub": 4,
                    "HTML": 4,
                    "JavaScript": 4,
                },
            },

            "Backend Developer": {
                "description": (
                    "Design and develop server-side systems, APIs, "
                    "databases and application logic."
                ),
                "skills": {
                    "Python": 9,
                    "Django": 8,
                    "FastAPI": 8,
                    "REST API": 10,
                    "SQL": 9,
                    "PostgreSQL": 8,
                    "MySQL": 7,
                    "Database Design": 7,
                    "Git": 5,
                    "Postman": 5,
                },
            },

            "Full Stack Developer": {
                "description": (
                    "Develop complete web applications including frontend, "
                    "backend, APIs and database integration."
                ),
                "skills": {
                    "HTML": 9,
                    "CSS": 9,
                    "JavaScript": 10,
                    "Bootstrap": 6,
                    "Python": 8,
                    "Django": 8,
                    "REST API": 8,
                    "SQL": 7,
                    "MySQL": 7,
                    "Git": 5,
                },
            },

            "Web Developer": {
                "description": (
                    "Create responsive and functional web applications "
                    "using frontend and backend technologies."
                ),
                "skills": {
                    "HTML": 10,
                    "CSS": 10,
                    "JavaScript": 10,
                    "Bootstrap": 7,
                    "Python": 6,
                    "Django": 6,
                    "PHP": 6,
                    "SQL": 6,
                    "MySQL": 6,
                    "Git": 4,
                },
            },

            "REST API Developer": {
                "description": (
                    "Design, build and test secure REST APIs for "
                    "web and mobile applications."
                ),
                "skills": {
                    "Python": 9,
                    "REST API": 10,
                    "FastAPI": 9,
                    "Django": 8,
                    "Postman": 8,
                    "SQL": 7,
                    "PostgreSQL": 7,
                    "Git": 5,
                    "GitHub": 4,
                    "Database Design": 5,
                },
            },

            "Data Analyst": {
                "description": (
                    "Analyze business data, generate insights and create "
                    "reports and dashboards for decision making."
                ),
                "skills": {
                    "SQL": 10,
                    "Excel": 10,
                    "Pandas": 9,
                    "Power BI": 9,
                    "Python": 8,
                    "Statistics": 8,
                    "Data Visualization": 8,
                    "NumPy": 7,
                    "Tableau": 7,
                    "MySQL": 6,
                },
            },

            "Data Scientist": {
                "description": (
                    "Apply statistics, programming and machine learning "
                    "to extract insights and build predictive models."
                ),
                "skills": {
                    "Python": 10,
                    "Pandas": 9,
                    "NumPy": 9,
                    "Statistics": 10,
                    "Machine Learning": 10,
                    "Scikit-learn": 9,
                    "SQL": 7,
                    "Data Visualization": 7,
                    "Matplotlib": 7,
                    "Git": 4,
                },
            },

            "Machine Learning Engineer": {
                "description": (
                    "Develop and integrate machine learning models into "
                    "real-world applications and services."
                ),
                "skills": {
                    "Python": 10,
                    "Machine Learning": 10,
                    "Scikit-learn": 9,
                    "TensorFlow": 9,
                    "PyTorch": 8,
                    "Pandas": 8,
                    "NumPy": 8,
                    "Statistics": 7,
                    "Git": 5,
                    "REST API": 5,
                },
            },

            "AI / NLP Engineer": {
                "description": (
                    "Build intelligent NLP-based systems for text analysis, "
                    "classification and language processing."
                ),
                "skills": {
                    "Python": 10,
                    "NLP": 10,
                    "spaCy": 9,
                    "Machine Learning": 9,
                    "Scikit-learn": 8,
                    "Pandas": 7,
                    "NumPy": 7,
                    "REST API": 6,
                    "Git": 5,
                    "Statistics": 6,
                },
            },

            "Database Developer": {
                "description": (
                    "Design, develop and optimize relational databases "
                    "for reliable application data management."
                ),
                "skills": {
                    "SQL": 10,
                    "MySQL": 9,
                    "PostgreSQL": 9,
                    "Database Design": 10,
                    "Python": 6,
                    "Django": 5,
                    "REST API": 4,
                    "Git": 4,
                    "GitHub": 3,
                    "Excel": 3,
                },
            },

            "Software Developer": {
                "description": (
                    "Develop maintainable software applications using "
                    "programming, databases, APIs and development tools."
                ),
                "skills": {
                    "Python": 9,
                    "Java": 7,
                    "SQL": 8,
                    "Git": 7,
                    "GitHub": 6,
                    "REST API": 6,
                    "Database Design": 6,
                    "JavaScript": 5,
                    "HTML": 4,
                    "CSS": 4,
                },
            },
        }

        # =====================================================
        # CREATE / UPDATE JOB ROLES
        # =====================================================

        created_roles = 0
        updated_roles = 0
        updated_requirements = 0

        for role_title, role_data in job_roles.items():

            role, created = JobRole.objects.get_or_create(
                title=role_title,
                defaults={
                    "description": role_data["description"]
                }
            )

            if created:
                created_roles += 1

            elif role.description != role_data["description"]:
                role.description = role_data["description"]
                role.save(
                    update_fields=["description"]
                )
                updated_roles += 1

            # =================================================
            # REQUIRED SKILLS + WEIGHTS
            # =================================================

            for skill_name, weight in role_data["skills"].items():

                skill = skill_objects[skill_name]

                required_skill, created = (
                    JobRequiredSkill.objects.get_or_create(
                        job_role=role,
                        skill=skill,
                        defaults={
                            "weight": weight
                        }
                    )
                )

                if not created and required_skill.weight != weight:

                    required_skill.weight = weight

                    required_skill.save(
                        update_fields=["weight"]
                    )

                    updated_requirements += 1

        # =====================================================
        # OUTPUT
        # =====================================================

        self.stdout.write("")

        self.stdout.write(
            self.style.SUCCESS(
                "Master data seeded successfully."
            )
        )

        self.stdout.write(
            f"Job roles created: {created_roles}"
        )

        self.stdout.write(
            f"Job roles updated: {updated_roles}"
        )

        self.stdout.write(
            f"Skill weights updated: {updated_requirements}"
        )

        self.stdout.write(
            f"Total job roles configured: {len(job_roles)}"
        )