from django.contrib import admin

from .models import User


@admin.register(User)
class UserAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "full_name",
        "email",
        "country_code",
        "phone_number",
        "role",
        "is_active",
        "is_staff",
        "created_at",
    )

    list_filter = (
        "role",
        "is_active",
        "is_staff",
        "created_at",
    )

    search_fields = (
        "full_name",
        "email",
        "phone_number",
    )

    ordering = (
        "-created_at",
    )

    readonly_fields = (
        "password",
        "last_login",
        "created_at",
        "updated_at",
    )

    fieldsets = (
        (
            "Basic Information",
            {
                "fields": (
                    "full_name",
                    "email",
                    "country_code",
                    "phone_number",
                )
            },
        ),
        (
            "Account Access",
            {
                "fields": (
                    "role",
                    "is_active",
                    "is_staff",
                )
            },
        ),
        (
            "Security Information",
            {
                "fields": (
                    "password",
                    "last_login",
                )
            },
        ),
        (
            "System Information",
            {
                "fields": (
                    "created_at",
                    "updated_at",
                )
            },
        ),
    )

    def has_add_permission(self, request):
        return False