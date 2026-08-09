from django.contrib import admin

from .models import (
    ResumeAnalysis,
    ExtractedSkill,
    ATSScore,
    MissingSkill,
    Recommendation,
)


@admin.register(ResumeAnalysis)
class ResumeAnalysisAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "resume",
        "total_skills",
        "analyzed_at",
    )

    search_fields = (
        "resume__original_filename",
        "resume__user__email",
    )

    readonly_fields = (
        "resume",
        "extracted_text",
        "total_skills",
        "analyzed_at",
    )

    ordering = (
        "-analyzed_at",
    )

    def has_add_permission(self, request):
        return False


@admin.register(ExtractedSkill)
class ExtractedSkillAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "analysis",
        "skill",
        "confidence_score",
        "created_at",
    )

    search_fields = (
        "skill__name",
        "analysis__resume__original_filename",
    )

    list_filter = (
        "skill__category",
    )

    readonly_fields = (
        "analysis",
        "skill",
        "confidence_score",
        "created_at",
    )

    ordering = (
        "-created_at",
    )

    def has_add_permission(self, request):
        return False


@admin.register(ATSScore)
class ATSScoreAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "resume",
        "job_role",
        "score",
        "skill_score",
        "section_score",
        "contact_score",
        "created_at",
    )

    list_filter = (
        "job_role",
        "created_at",
    )

    search_fields = (
        "resume__original_filename",
        "resume__user__email",
        "job_role__title",
    )

    readonly_fields = (
        "resume",
        "job_role",
        "score",
        "skill_score",
        "section_score",
        "contact_score",
        "created_at",
    )

    ordering = (
        "-created_at",
    )

    def has_add_permission(self, request):
        return False


@admin.register(MissingSkill)
class MissingSkillAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "ats_score",
        "skill",
    )

    list_filter = (
        "skill__category",
    )

    search_fields = (
        "skill__name",
        "ats_score__resume__original_filename",
        "ats_score__job_role__title",
    )

    readonly_fields = (
        "ats_score",
        "skill",
    )

    def has_add_permission(self, request):
        return False


@admin.register(Recommendation)
class RecommendationAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "ats_score",
        "title",
        "priority",
    )

    list_filter = (
        "priority",
    )

    search_fields = (
        "title",
        "description",
        "ats_score__resume__original_filename",
        "ats_score__job_role__title",
    )

    readonly_fields = (
        "ats_score",
        "title",
        "description",
        "priority",
    )

    ordering = (
        "priority",
        "id",
    )

    def has_add_permission(self, request):
        return False