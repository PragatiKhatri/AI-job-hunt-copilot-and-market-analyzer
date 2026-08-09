from django.contrib import admin

from .models import Resume


@admin.register(Resume)
class ResumeAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "user",
        "original_filename",
        "file_type",
        "status",
        "file_size",
        "uploaded_at",
    )

    list_filter = (
        "status",
        "file_type",
        "uploaded_at",
    )

    search_fields = (
        "original_filename",
        "user__email",
        "user__full_name",
    )

    readonly_fields = (
        "user",
        "resume_file",
        "original_filename",
        "file_size",
        "file_type",
        "status",
        "uploaded_at",
        "updated_at",
    )

    ordering = (
        "-uploaded_at",
    )

    def has_add_permission(self, request):
        return False