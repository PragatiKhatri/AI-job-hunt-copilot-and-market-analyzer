from django.test import TestCase
from django.urls import reverse

from .models import User


class AccountsTests(TestCase):

    def setUp(self):

        self.user = User.objects.create_user(
            email="testuser@example.com",
            password="StrongPass123!",
            full_name="Test User",
            phone_number="9876543210",
            country_code="+91",
        )

    def test_user_created_successfully(self):

        self.assertEqual(
            self.user.email,
            "testuser@example.com",
        )

        self.assertTrue(
            self.user.check_password(
                "StrongPass123!"
            )
        )

    def test_login_with_valid_credentials(self):

        response = self.client.post(
            reverse("login"),
            {
                "email": "testuser@example.com",
                "password": "StrongPass123!",
            },
        )

        self.assertEqual(
            response.status_code,
            302,
        )

        self.assertEqual(
            response.url,
            reverse("dashboard"),
        )

    def test_login_with_invalid_password(self):

        response = self.client.post(
            reverse("login"),
            {
                "email": "testuser@example.com",
                "password": "WrongPassword123!",
            },
        )

        self.assertEqual(
            response.status_code,
            200,
        )

        self.assertContains(
            response,
            "Invalid email or password.",
        )

    def test_profile_requires_login(self):

        response = self.client.get(
            reverse("profile")
        )

        self.assertEqual(
            response.status_code,
            302,
        )

    def test_logged_in_user_can_open_profile(self):

        self.client.login(
            email="testuser@example.com",
            password="StrongPass123!",
        )

        response = self.client.get(
            reverse("profile")
        )

        self.assertEqual(
            response.status_code,
            200,
        )

    def test_profile_can_update_name_and_phone(self):

        self.client.login(
            email="testuser@example.com",
            password="StrongPass123!",
        )

        response = self.client.post(
            reverse("profile"),
            {
                "full_name": "Updated User",
                "country_code": "+91",
                "phone_number": "9999999999",
            },
        )

        self.assertEqual(
            response.status_code,
            302,
        )

        self.user.refresh_from_db()

        self.assertEqual(
            self.user.full_name,
            "Updated User",
        )

        self.assertEqual(
            self.user.phone_number,
            "9999999999",
        )

    def test_profile_does_not_change_email(self):

        self.client.login(
            email="testuser@example.com",
            password="StrongPass123!",
        )

        self.client.post(
            reverse("profile"),
            {
                "full_name": "Test User",
                "country_code": "+91",
                "phone_number": "9876543210",
                "email": "hacker@example.com",
            },
        )

        self.user.refresh_from_db()

        self.assertEqual(
            self.user.email,
            "testuser@example.com",
        )