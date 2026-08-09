from unittest.mock import patch

from django.contrib.auth import get_user_model
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase
from django.urls import reverse

from ats.models import ATSScore
from jobs.models import JobRole
from reports.models import Report
from resume.models import Resume


User = get_user_model()


class ReportGenerationTests(TestCase):

    def setUp(self):

        # -----------------------------------------------------
        # USER
        # -----------------------------------------------------

        self.user = User.objects.create_user(
            email="test@example.com",
            password="TestPass123!",
            full_name="Test User",
        )

        self.other_user = User.objects.create_user(
            email="other@example.com",
            password="TestPass123!",
            full_name="Other User",
        )

        # -----------------------------------------------------
        # RESUME
        # -----------------------------------------------------

        resume_file = SimpleUploadedFile(
            "resume.pdf",
            b"fake pdf content",
            content_type="application/pdf",
        )

        self.resume = Resume.objects.create(
            user=self.user,
            resume_file=resume_file,
            original_filename="resume.pdf",
            file_size=len(b"fake pdf content"),
            file_type="pdf",
            status="completed",
        )

        # -----------------------------------------------------
        # JOB ROLES
        # -----------------------------------------------------

        self.web_role = JobRole.objects.create(
            title="Web Developer",
            description="Web development role",
        )

        self.python_role = JobRole.objects.create(
            title="Python Developer",
            description="Python development role",
        )

        # -----------------------------------------------------
        # ATS SCORES
        # -----------------------------------------------------

        self.web_score = ATSScore.objects.create(
            resume=self.resume,
            job_role=self.web_role,
            score=67,
            skill_score=70,
            section_score=60,
            contact_score=100,
        )

        self.python_score = ATSScore.objects.create(
            resume=self.resume,
            job_role=self.python_role,
            score=55,
            skill_score=50,
            section_score=60,
            contact_score=100,
        )

        self.client.login(
            email="test@example.com",
            password="TestPass123!",
        )

    # =========================================================
    # TEST 1
    # =========================================================

    @patch("reports.views.PDFReportService.generate")
    def test_generate_report_uses_selected_role(
        self,
        mock_generate,
    ):
        """
        Selected role from the result page must be passed
        to the PDF report service.
        """

        url = reverse(
            "reports:generate_pdf",
            kwargs={
                "resume_id": self.resume.id,
            },
        )

        response = self.client.post(
            url,
            {
                "role": self.python_role.id,
            },
        )

        mock_generate.assert_called_once_with(
            user=self.user,
            resume_id=self.resume.id,
            job_role_id=str(self.python_role.id),
        )

        self.assertEqual(
            response.status_code,
            302,
        )

    # =========================================================
    # TEST 2
    # =========================================================

    @patch("reports.views.PDFReportService.generate")
    def test_generate_report_without_role_uses_fallback(
        self,
        mock_generate,
    ):
        """
        If no role is submitted, the service should receive
        no selected role and can use the best ATS match.
        """

        url = reverse(
            "reports:generate_pdf",
            kwargs={
                "resume_id": self.resume.id,
            },
        )

        response = self.client.post(
            url,
        )

        mock_generate.assert_called_once_with(
            user=self.user,
            resume_id=self.resume.id,
            job_role_id=None,
        )

        self.assertEqual(
            response.status_code,
            302,
        )

    # =========================================================
    # TEST 3
    # =========================================================

    @patch("reports.views.PDFReportService.generate")
    def test_get_request_cannot_generate_report(
        self,
        mock_generate,
    ):
        """
        Report generation must only accept POST requests.
        """

        url = reverse(
            "reports:generate_pdf",
            kwargs={
                "resume_id": self.resume.id,
            },
        )

        response = self.client.get(url)

        mock_generate.assert_not_called()

        self.assertEqual(
            response.status_code,
            302,
        )

    # =========================================================
    # TEST 4
    # =========================================================

    def test_report_list_only_shows_logged_in_user_reports(
        self,
    ):
        """
        A user must not see another user's reports.
        """

        Report.objects.create(
            user=self.user,
            resume=self.resume,
            report_type="pdf",
            status="generated",
        )

        other_resume_file = SimpleUploadedFile(
            "other.pdf",
            b"other fake pdf",
            content_type="application/pdf",
        )

        other_resume = Resume.objects.create(
            user=self.other_user,
            resume_file=other_resume_file,
            original_filename="other.pdf",
            file_size=len(b"other fake pdf"),
            file_type="pdf",
            status="completed",
        )

        Report.objects.create(
            user=self.other_user,
            resume=other_resume,
            report_type="pdf",
            status="generated",
        )

        url = reverse(
            "reports:report_list"
        )

        response = self.client.get(url)

        self.assertEqual(
            response.status_code,
            200,
        )

        reports = response.context["reports"]

        self.assertEqual(
            reports.count(),
            1,
        )

        self.assertEqual(
            reports.first().user,
            self.user,
        )

    # =========================================================
    # TEST 5
    # =========================================================

    def test_unauthenticated_user_cannot_access_reports(
        self,
    ):
        """
        Reports page must require authentication.
        """

        self.client.logout()

        url = reverse(
            "reports:report_list"
        )

        response = self.client.get(url)

        self.assertEqual(
            response.status_code,
            302,
        )