import shutil
import tempfile

from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings
from django.urls import reverse

from accounts.models import User

from .forms import ResumeUploadForm
from .models import Resume


class ResumeTests(TestCase):

    def setUp(self):

        # -----------------------------------------
        # Temporary media folder for test files
        # -----------------------------------------

        self.temp_media = tempfile.mkdtemp()

        self.media_override = override_settings(
            MEDIA_ROOT=self.temp_media
        )

        self.media_override.enable()

        # -----------------------------------------
        # Users
        # -----------------------------------------

        self.user = User.objects.create_user(
            email="resumeuser@example.com",
            password="StrongPass123!",
            full_name="Resume User",
            phone_number="9876543210",
            country_code="+91",
        )

        self.other_user = User.objects.create_user(
            email="otheruser@example.com",
            password="StrongPass123!",
            full_name="Other User",
            phone_number="9999999999",
            country_code="+91",
        )

        # -----------------------------------------
        # Resume owned by first user
        # -----------------------------------------

        test_file = SimpleUploadedFile(
            "my_resume.pdf",
            b"Test resume file content",
            content_type="application/pdf",
        )

        self.resume = Resume.objects.create(
            user=self.user,
            resume_file=test_file,
            original_filename="my_resume.pdf",
            file_size=len(
                b"Test resume file content"
            ),
            file_type="pdf",
            status="completed",
        )

    def tearDown(self):

        self.media_override.disable()

        shutil.rmtree(
            self.temp_media,
            ignore_errors=True,
        )

    # =====================================================
    # LOGIN PROTECTION
    # =====================================================

    def test_resume_list_requires_login(self):

        response = self.client.get(
            reverse(
                "resume:resume_list"
            )
        )

        self.assertEqual(
            response.status_code,
            302,
        )

    # =====================================================
    # RESUME LIST
    # =====================================================

    def test_user_can_view_own_resume(self):

        self.client.login(
            email="resumeuser@example.com",
            password="StrongPass123!",
        )

        response = self.client.get(
            reverse(
                "resume:resume_list"
            )
        )

        self.assertEqual(
            response.status_code,
            200,
        )

        self.assertContains(
            response,
            "my_resume.pdf",
        )

    def test_user_cannot_see_other_users_resume(self):

        other_file = SimpleUploadedFile(
            "private_resume.pdf",
            b"Private resume content",
            content_type="application/pdf",
        )

        Resume.objects.create(
            user=self.other_user,
            resume_file=other_file,
            original_filename="private_resume.pdf",
            file_size=len(
                b"Private resume content"
            ),
            file_type="pdf",
            status="completed",
        )

        self.client.login(
            email="resumeuser@example.com",
            password="StrongPass123!",
        )

        response = self.client.get(
            reverse(
                "resume:resume_list"
            )
        )

        self.assertNotContains(
            response,
            "private_resume.pdf",
        )

        self.assertContains(
            response,
            "my_resume.pdf",
        )

    # =====================================================
    # DOWNLOAD SECURITY
    # =====================================================

    def test_user_can_download_own_resume(self):

        self.client.login(
            email="resumeuser@example.com",
            password="StrongPass123!",
        )

        response = self.client.get(
            reverse(
                "resume:download_resume",
                args=[self.resume.id],
            )
        )

        self.assertEqual(
            response.status_code,
            200,
        )

        self.assertEqual(
            response[
                "Content-Disposition"
            ],
            'attachment; filename="my_resume.pdf"',
        )

    def test_user_cannot_download_another_users_resume(self):

        self.client.login(
            email="otheruser@example.com",
            password="StrongPass123!",
        )

        response = self.client.get(
            reverse(
                "resume:download_resume",
                args=[self.resume.id],
            )
        )

        self.assertEqual(
            response.status_code,
            404,
        )

    # =====================================================
    # DELETE SECURITY
    # =====================================================

    def test_delete_resume_requires_post(self):

        self.client.login(
            email="resumeuser@example.com",
            password="StrongPass123!",
        )

        response = self.client.get(
            reverse(
                "resume:delete_resume",
                args=[self.resume.id],
            )
        )

        self.assertEqual(
            response.status_code,
            405,
        )

        self.assertTrue(
            Resume.objects.filter(
                id=self.resume.id
            ).exists()
        )

    def test_user_can_delete_own_resume(self):

        self.client.login(
            email="resumeuser@example.com",
            password="StrongPass123!",
        )

        response = self.client.post(
            reverse(
                "resume:delete_resume",
                args=[self.resume.id],
            )
        )

        self.assertEqual(
            response.status_code,
            302,
        )

        self.assertFalse(
            Resume.objects.filter(
                id=self.resume.id
            ).exists()
        )

    def test_user_cannot_delete_another_users_resume(self):

        self.client.login(
            email="otheruser@example.com",
            password="StrongPass123!",
        )

        response = self.client.post(
            reverse(
                "resume:delete_resume",
                args=[self.resume.id],
            )
        )

        self.assertEqual(
            response.status_code,
            404,
        )

        self.assertTrue(
            Resume.objects.filter(
                id=self.resume.id
            ).exists()
        )

    # =====================================================
    # FILE VALIDATION
    # =====================================================

    def test_invalid_file_extension_is_rejected(self):

        invalid_file = SimpleUploadedFile(
            "resume.txt",
            b"This is not a valid resume file.",
            content_type="text/plain",
        )

        form = ResumeUploadForm(
            files={
                "resume_file": invalid_file
            }
        )

        self.assertFalse(
            form.is_valid()
        )

        self.assertIn(
            "resume_file",
            form.errors,
        )

        self.assertIn(
            "Only PDF and DOCX files are allowed.",
            form.errors["resume_file"],
        )

    def test_file_larger_than_5mb_is_rejected(self):

        large_file = SimpleUploadedFile(
            "large_resume.pdf",
            b"x" * (
                5 * 1024 * 1024 + 1
            ),
            content_type="application/pdf",
        )

        form = ResumeUploadForm(
            files={
                "resume_file": large_file
            }
        )

        self.assertFalse(
            form.is_valid()
        )

        self.assertIn(
            "resume_file",
            form.errors,
        )

        self.assertIn(
            "Maximum file size is 5 MB.",
            form.errors["resume_file"],
        )