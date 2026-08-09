import json

from django.contrib.auth.decorators import login_required
from django.db.models import Avg, Count, Max
from django.shortcuts import render

from ats.models import ATSScore, MissingSkill
from courses.models import CourseRecommendation
from jobs.models import JobRole
from reports.models import Report
from resume.models import Resume


@login_required
def dashboard(request):
    user = request.user

    # --------------------------------------------------
    # Resume Data
    # --------------------------------------------------

    resumes = (
        Resume.objects
        .filter(user=user)
        .order_by("-uploaded_at")
    )

    total_resumes = resumes.count()

    completed_resumes = resumes.filter(
        status="completed"
    ).count()

    failed_resumes = resumes.filter(
        status="failed"
    ).count()

    processing_resumes = resumes.filter(
        status="processing"
    ).count()

    # --------------------------------------------------
    # ATS Data
    # --------------------------------------------------

    ats_scores = (
        ATSScore.objects
        .filter(resume__user=user)
        .select_related(
            "resume",
            "job_role",
        )
    )

    analyzed_resumes = (
        Resume.objects
        .filter(
            user=user,
            ats_scores__isnull=False,
        )
        .annotate(
            best_score=Max("ats_scores__score")
        )
        .distinct()
    )

    total_analyses = analyzed_resumes.count()

    # --------------------------------------------------
    # Average Best ATS Score
    # --------------------------------------------------

    average_score_result = analyzed_resumes.aggregate(
        average=Avg("best_score")
    )

    average_ats_score = (
        float(average_score_result["average"])
        if average_score_result["average"] is not None
        else 0
    )

    # --------------------------------------------------
    # Best ATS Score Ever
    # --------------------------------------------------

    best_score = (
        ats_scores
        .order_by("-score", "-created_at")
        .first()
    )

    best_ats_score = (
        float(best_score.score)
        if best_score
        else 0
    )

    best_job_role = (
        best_score.job_role
        if best_score
        else None
    )

    # --------------------------------------------------
    # Latest Analyzed Resume + Best Score
    # --------------------------------------------------

    latest_analyzed_resume = (
        Resume.objects
        .filter(
            user=user,
            ats_scores__isnull=False,
        )
        .distinct()
        .order_by("-uploaded_at")
        .first()
    )

    latest_score = None

    if latest_analyzed_resume:
        latest_score = (
            ATSScore.objects
            .filter(
                resume=latest_analyzed_resume
            )
            .select_related("job_role")
            .order_by("-score")
            .first()
        )

    latest_ats_score = (
        float(latest_score.score)
        if latest_score
        else 0
    )

    # --------------------------------------------------
    # Previous Resume Score + Improvement
    # --------------------------------------------------

    previous_score_value = 0
    score_change = 0

    analyzed_resume_ids = list(
        Resume.objects
        .filter(
            user=user,
            ats_scores__isnull=False,
        )
        .distinct()
        .order_by("-uploaded_at")
        .values_list("id", flat=True)[:2]
    )

    if len(analyzed_resume_ids) >= 2:
        previous_best = (
            ATSScore.objects
            .filter(
                resume_id=analyzed_resume_ids[1]
            )
            .order_by("-score")
            .first()
        )

        if previous_best:
            previous_score_value = float(
                previous_best.score
            )

            score_change = round(
                latest_ats_score
                - previous_score_value,
                1,
            )

    # --------------------------------------------------
    # Reports Data
    # --------------------------------------------------

    reports = Report.objects.filter(
        user=user
    )

    total_reports = reports.count()

    generated_reports = reports.filter(
        status="generated"
    ).count()

    # --------------------------------------------------
    # Recommended Courses Count
    # --------------------------------------------------

    recommended_courses_count = (
        CourseRecommendation.objects
        .filter(
            ats_score__resume__user=user
        )
        .values("course_id")
        .distinct()
        .count()
    )

    # --------------------------------------------------
    # Best Score IDs Per Resume
    #
    # Missing skills should come from the user's
    # best-matching job role for each resume rather
    # than from every job role.
    # --------------------------------------------------

    best_ats_ids = []

    analyzed_resume_list = list(
        Resume.objects
        .filter(
            user=user,
            ats_scores__isnull=False,
        )
        .distinct()
    )

    for resume in analyzed_resume_list:
        best_for_resume = (
            ATSScore.objects
            .filter(resume=resume)
            .order_by("-score")
            .values_list(
                "id",
                flat=True,
            )
            .first()
        )

        if best_for_resume:
            best_ats_ids.append(
                best_for_resume
            )

    # --------------------------------------------------
    # Top Missing Skills
    # --------------------------------------------------

    top_missing_skills = list(
        MissingSkill.objects
        .filter(
            ats_score_id__in=best_ats_ids
        )
        .values(
            "skill__name"
        )
        .annotate(
            total=Count("id")
        )
        .order_by("-total", "skill__name")[:6]
    )

    # --------------------------------------------------
    # Recent Resume Analyses
    # --------------------------------------------------

    recent_analysis_resumes = (
        Resume.objects
        .filter(
            user=user,
            ats_scores__isnull=False,
        )
        .distinct()
        .order_by("-uploaded_at")[:5]
    )

    recent_analyses = []

    for resume in recent_analysis_resumes:
        top_score = (
            ATSScore.objects
            .filter(resume=resume)
            .select_related("job_role")
            .order_by("-score")
            .first()
        )

        if top_score:
            recent_analyses.append(
                {
                    "resume": resume,
                    "score": float(
                        top_score.score
                    ),
                    "job_role": (
                        top_score.job_role
                    ),
                    "created_at": (
                        top_score.created_at
                    ),
                }
            )

    # --------------------------------------------------
    # ATS Trend Chart
    # --------------------------------------------------

    trend_resumes = list(
        Resume.objects
        .filter(
            user=user,
            ats_scores__isnull=False,
        )
        .distinct()
        .order_by("-uploaded_at")[:8]
    )

    trend_resumes.reverse()

    ats_trend_labels = []
    ats_trend_values = []

    for resume in trend_resumes:
        top_score = (
            ATSScore.objects
            .filter(resume=resume)
            .order_by("-score")
            .first()
        )

        if top_score:
            ats_trend_labels.append(
                resume.uploaded_at.strftime(
                    "%d %b"
                )
            )

            ats_trend_values.append(
                float(top_score.score)
            )

    # --------------------------------------------------
    # Missing Skills Chart
    # --------------------------------------------------

    missing_skill_labels = [
        item["skill__name"]
        for item in top_missing_skills
    ]

    missing_skill_values = [
        item["total"]
        for item in top_missing_skills
    ]

    # --------------------------------------------------
    # Career Readiness
    # --------------------------------------------------

    if average_ats_score >= 80:
        readiness_label = "Excellent"
        readiness_class = "excellent"
        readiness_message = (
            "Your resumes show strong alignment "
            "with your target job roles."
        )

    elif average_ats_score >= 60:
        readiness_label = "Good"
        readiness_class = "good"
        readiness_message = (
            "You have a strong foundation. "
            "Improving missing skills can raise "
            "your ATS performance further."
        )

    elif average_ats_score >= 40:
        readiness_label = "Developing"
        readiness_class = "fair"
        readiness_message = (
            "Your profile is developing. Focus "
            "on role-specific skills and projects."
        )

    else:
        readiness_label = "Getting Started"
        readiness_class = "poor"
        readiness_message = (
            "Upload and analyze more resumes "
            "to build your career readiness."
        )

    # --------------------------------------------------
    # Completion Rate
    # --------------------------------------------------

    completion_rate = (
        round(
            (
                completed_resumes
                / total_resumes
            ) * 100
        )
        if total_resumes
        else 0
    )

    # --------------------------------------------------
    # Latest Resumes
    # --------------------------------------------------

    latest_resumes = resumes[:5]

    context = {
        # Resume stats
        "total_resumes": total_resumes,
        "completed_resumes": completed_resumes,
        "failed_resumes": failed_resumes,
        "processing_resumes": processing_resumes,
        "completion_rate": completion_rate,

        # ATS stats
        "total_analyses": total_analyses,
        "average_ats_score": round(
            average_ats_score,
            1,
        ),
        "best_ats_score": round(
            best_ats_score,
            1,
        ),
        "best_job_role": best_job_role,
        "latest_score": latest_score,
        "latest_ats_score": round(
            latest_ats_score,
            1,
        ),
        "previous_score_value": round(
            previous_score_value,
            1,
        ),
        "score_change": score_change,

        # Reports / courses
        "total_reports": total_reports,
        "generated_reports": generated_reports,
        "recommended_courses_count": (
            recommended_courses_count
        ),

        # Dashboard collections
        "latest_resumes": latest_resumes,
        "recent_analyses": recent_analyses,
        "top_missing_skills": (
            top_missing_skills
        ),

        # Readiness
        "readiness_label": readiness_label,
        "readiness_class": readiness_class,
        "readiness_message": (
            readiness_message
        ),

        # Chart data
        "ats_trend_labels_json": json.dumps(
            ats_trend_labels
        ),
        "ats_trend_values_json": json.dumps(
            ats_trend_values
        ),
        "missing_skill_labels_json": json.dumps(
            missing_skill_labels
        ),
        "missing_skill_values_json": json.dumps(
            missing_skill_values
        ),
    }

    return render(
        request,
        "core/dashboard.html",
        context,
    )


@login_required
def job_roles(request):

    search_query = request.GET.get(
        "q",
        "",
    ).strip()

    job_roles_list = (
        JobRole.objects
        .prefetch_related(
            "required_skills__skill",
            "required_skills__skill__category",
        )
        .order_by("title")
    )

    if search_query:

        job_roles_list = (
            job_roles_list
            .filter(
                title__icontains=search_query
            )
        )

    context = {
        "job_roles": job_roles_list,
        "search_query": search_query,
        "total_roles": job_roles_list.count(),
    }

    return render(
        request,
        "core/job_roles.html",
        context,
    )