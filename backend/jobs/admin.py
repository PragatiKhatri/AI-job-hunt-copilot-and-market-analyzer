from django.contrib import admin

from .models import (
    SkillCategory,
    Skill,
    JobRole,
    JobRequiredSkill,
)


@admin.register(SkillCategory)
class SkillCategoryAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "name",
    )

    search_fields = (
        "name",
    )

    ordering = (
        "name",
    )


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "name",
        "category",
    )

    list_filter = (
        "category",
    )

    search_fields = (
        "name",
        "category__name",
    )

    ordering = (
        "name",
    )


class JobRequiredSkillInline(admin.TabularInline):

    model = JobRequiredSkill

    extra = 0

    autocomplete_fields = (
        "skill",
    )

    fields = (
        "skill",
        "weight",
    )


@admin.register(JobRole)
class JobRoleAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "title",
        "required_skill_count",
    )

    search_fields = (
        "title",
        "description",
    )

    ordering = (
        "title",
    )

    inlines = (
        JobRequiredSkillInline,
    )

    @admin.display(
        description="Required Skills"
    )
    def required_skill_count(self, obj):

        return obj.required_skills.count()


@admin.register(JobRequiredSkill)
class JobRequiredSkillAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "job_role",
        "skill",
        "weight",
    )

    list_filter = (
        "job_role",
        "skill__category",
        "weight",
    )

    search_fields = (
        "job_role__title",
        "skill__name",
    )

    autocomplete_fields = (
        "job_role",
        "skill",
    )

    ordering = (
        "job_role__title",
        "-weight",
        "skill__name",
    )