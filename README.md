# AI Job Hunt Copilot and Market Analyzer

AI Career Assistant is a Django-based intelligent resume analysis platform that helps users evaluate their resumes against multiple job roles, understand ATS compatibility, identify missing technical skills, receive personalized recommendations, discover relevant learning resources, and generate professional PDF reports.

The system automatically analyzes an uploaded resume against multiple career roles and recommends the best-matching role while also allowing users to compare their resume against other available roles.

---

## 🚀 Features

### 👤 User Authentication

- User Registration
- User Login and Logout
- Secure Password Management
- Forgot Password
- Email-based Password Reset
- User Profile Management
- Country Code and Phone Number Support
- Protected Authenticated Routes

---

## 📄 Resume Management

Users can:

- Upload PDF or DOCX resumes
- View uploaded resumes
- Download resumes
- Delete resumes
- Track resume processing status
- View previous ATS analyses

Resume validation includes:

- PDF and DOCX file validation
- Maximum file size validation
- Resume content validation
- Resume section detection
- Email and phone number detection

---

## 🎯 ATS Resume Analysis

The system analyzes resumes using multiple factors instead of relying only on simple keyword matching.

### ATS Score Formula

The final ATS score is calculated using:

- Technical Skill Match: **70%**
- Resume Section Completeness: **20%**
- Contact Information: **10%**

```text
Final ATS Score =
(Skill Score × 70%)
+
(Section Score × 20%)
+
(Contact Score × 10%)
```

This creates a more meaningful ATS score by considering both technical compatibility and resume quality.

---

## ⚖️ Weighted Skill Matching

Each job role has its own required technical skills and importance weights.

Example:

```text
Python Developer

Python        10
Django         9
REST API       9
SQL            8
MySQL          7
Git            5
GitHub         4
JavaScript     4
HTML           3
CSS            3
```

Higher-weight skills have a greater impact on the ATS score.

For example, missing Python or Django for a Python Developer role affects the ATS score more than missing HTML or CSS.

---

## 🤖 Automatic Best Job Role Detection

After a resume is uploaded, the system automatically analyzes it against all configured job roles.

The role with the highest ATS score becomes the default recommended career role.

Example:

```text
Web Developer            67%
Full Stack Developer     59%
Python Developer         55%
Software Developer       52%
Django Developer         49%
Database Developer       40%
```

This helps users discover which career role currently matches their resume best.

---

## 🔄 Interactive Job Role Comparison

Users are not limited to the automatically selected best role.

They can click another job role and instantly view the resume analysis for that selected role.

The following information updates according to the selected role:

- ATS Score
- Required Skills
- Matched Skills
- Missing Skills
- Personalized Recommendations
- Recommended Courses

This allows users to explore different career paths using the same resume.

---

## 💼 Supported Job Roles

The system currently supports 12 career roles:

1. Python Developer
2. Django Developer
3. Backend Developer
4. Full Stack Developer
5. Web Developer
6. REST API Developer
7. Data Analyst
8. Data Scientist
9. Machine Learning Engineer
10. AI / NLP Engineer
11. Database Developer
12. Software Developer

---

## 🧠 Skill Categories

Technical skills are organized into multiple categories.

### Programming

- Python
- Java
- PHP

### Web Development

- Django
- Flask
- FastAPI
- HTML
- CSS
- JavaScript
- Bootstrap
- REST API

### Databases

- SQL
- MySQL
- PostgreSQL
- Database Design

### Data Science

- Pandas
- NumPy
- Matplotlib
- Statistics
- Data Visualization
- Excel
- Power BI
- Tableau

### Machine Learning & AI

- Machine Learning
- Scikit-learn
- TensorFlow
- PyTorch
- NLP
- spaCy

### Tools & Version Control

- Git
- GitHub
- Postman

---

## 🔍 Resume Skill Extraction

The ATS engine extracts technical skills from uploaded resumes and maps them against the master skills stored in the database.

The analysis stores:

- Extracted Resume Text
- Detected Technical Skills
- Skill Confidence
- Total Detected Skills
- Matched Required Skills
- Missing Skills

---

## ❌ Missing Skill Analysis

For every selected job role, the application compares detected skills against the required skills of that role.

The system identifies:

```text
Required Skills
        ↓
Detected Skills
        ↓
Matched Skills
        ↓
Missing Skills
```

This helps users understand exactly what they need to learn for their target career.

---

## 💡 Personalized Recommendations

The system generates recommendations based on ATS performance and missing skills.

Recommendations may include:

- Learn missing technical skills
- Improve project descriptions
- Add relevant role-specific keywords
- Strengthen technical experience
- Highlight important skills
- Improve ATS compatibility
- Add practical projects for missing skills

---

## 🎓 Course Recommendations

Missing skills are connected with learning resources.

The application currently contains multiple learning resources covering technical skills used by the supported job roles.

Course information includes:

- Course Title
- Provider
- Related Skill
- Level
- Free / Paid Type
- Duration
- Rating
- Course URL

Users can search and filter courses by:

- Keyword
- Skill
- Level
- Provider
- Free / Paid Type

The system ensures that important required skills have active learning resources available.

---

## 📊 Professional PDF Reports

Users can generate professional downloadable ATS PDF reports.

The PDF report includes:

- Candidate Information
- Resume Information
- Selected Job Role
- ATS Score
- ATS Performance Breakdown
- Detected Technical Skills
- Missing Skills
- Required Skill Comparison
- Personalized Improvement Plan
- Recommended Learning Resources
- Final Assessment

If the user manually switches the selected job role before generating the report, the PDF is generated using that selected role.

Example:

```text
Default Best Match:
Web Developer - 67%

User Selects:
Python Developer - 55%

Generated PDF:
Python Developer - 55%
```

This ensures consistency between the website analysis and generated report.

---

## 📈 Dashboard

The dashboard provides a complete overview of the user's career analysis.

It includes:

- Total Resumes
- Analyzed Resumes
- Generated Reports
- Best ATS Score
- Average ATS Score
- Latest ATS Score
- Best Matching Job Role
- Recommended Courses
- ATS Score Trend
- Career Readiness
- Top Missing Skills
- Recent ATS Analyses
- Recent Resume Activity
- Quick Actions
- Profile Summary

---

## 📑 Reports Management

Users can:

- Generate ATS PDF Reports
- View Report History
- Download Reports
- Delete Reports
- Track Report Generation Status

Every report is securely associated with the authenticated user.

---

## 🔐 Security

The project includes user-level access protection.

Users cannot:

- View another user's resumes
- Download another user's resumes
- Delete another user's resumes
- Access another user's ATS analysis
- Download another user's reports
- Delete another user's reports

Sensitive configuration values are stored using environment variables.

Example:

```env
SECRET_KEY=
DEBUG=

DB_NAME=
DB_USER=
DB_PASSWORD=
DB_HOST=
DB_PORT=

EMAIL_HOST_USER=
EMAIL_HOST_PASSWORD=
```

The `.env` file must never be committed to GitHub.

---

## 🛠 Django Admin Panel

The Django Admin panel provides management interfaces for:

- Users
- Resumes
- Resume Analysis
- Extracted Skills
- ATS Scores
- Missing Skills
- Recommendations
- Skill Categories
- Skills
- Job Roles
- Job Required Skills
- Skill Weights
- Courses
- Course Recommendations
- Reports

Job-role required skills and weights can also be managed directly from the Job Role admin page.

---

## 🧪 Automated Testing

The project contains automated Django tests for important functionality.

Testing covers:

- Authentication
- Login Validation
- Profile Security
- Resume Access Protection
- Resume Download Security
- Resume Delete Security
- Resume File Validation
- Weighted ATS Skill Calculation
- Case-insensitive Skill Matching
- Resume Section Score
- Contact Information Score
- Final ATS Formula
- ATS Score Breakdown
- Report Access Protection
- Selected Job Role Report Generation

Run all tests:

```bash
python manage.py test
```

Run Django project validation:

```bash
python manage.py check
```

---

## 🧰 Technology Stack

### Backend

- Python
- Django
- Django ORM

### Database

- MySQL

### Resume Processing

- Python
- Resume Text Parsing
- NLP-based Skill Extraction
- spaCy

### Frontend

- HTML5
- CSS3
- JavaScript
- Bootstrap
- Bootstrap Icons
- Chart.js

### PDF Generation

- ReportLab

### Development Tools

- Git
- GitHub
- VS Code
- MySQL Workbench
- Postman

---

## 📂 Project Structure

```text
AI-Career-Assistant/
│
├── backend/
│
│   ├── accounts/
│   │   ├── admin.py
│   │   ├── apps.py
│   │   ├── emails.py
│   │   ├── forms.py
│   │   ├── managers.py
│   │   ├── models.py
│   │   ├── services.py
│   │   ├── tests.py
│   │   ├── tokens.py
│   │   ├── urls.py
│   │   ├── utils.py
│   │   └── views.py
│   │
│   ├── ats/
│   │   ├── admin.py
│   │   ├── apps.py
│   │   ├── ats_calculator.py
│   │   ├── models.py
│   │   ├── parser.py
│   │   ├── recommendation.py
│   │   ├── services.py
│   │   ├── skill_extractor.py
│   │   ├── skills.py
│   │   ├── tests.py
│   │   ├── urls.py
│   │   ├── utils.py
│   │   └── views.py
│   │
│   ├── config/
│   │   ├── asgi.py
│   │   ├── settings.py
│   │   ├── urls.py
│   │   └── wsgi.py
│   │
│   ├── core/
│   │   ├── admin.py
│   │   ├── apps.py
│   │   ├── models.py
│   │   ├── tests.py
│   │   ├── urls.py
│   │   └── views.py
│   │
│   ├── courses/
│   │   ├── admin.py
│   │   ├── apps.py
│   │   ├── models.py
│   │   ├── signals.py
│   │   ├── tests.py
│   │   ├── urls.py
│   │   └── views.py
│   │
│   ├── dashboard/
│   │   ├── admin.py
│   │   ├── apps.py
│   │   ├── models.py
│   │   ├── tests.py
│   │   └── views.py
│   │
│   ├── jobs/
│   │   ├── admin.py
│   │   ├── apps.py
│   │   ├── models.py
│   │   ├── tests.py
│   │   └── views.py
│   │
│   ├── reports/
│   │   ├── admin.py
│   │   ├── apps.py
│   │   ├── models.py
│   │   ├── services.py
│   │   ├── tests.py
│   │   ├── urls.py
│   │   └── views.py
│   │
│   ├── resume/
│   │   ├── admin.py
│   │   ├── apps.py
│   │   ├── forms.py
│   │   ├── models.py
│   │   ├── services.py
│   │   ├── tests.py
│   │   ├── urls.py
│   │   ├── validators.py
│   │   └── views.py
│   │
│   ├── templates/
│   │   ├── accounts/
│   │   ├── ats/
│   │   ├── core/
│   │   ├── courses/
│   │   ├── includes/
│   │   ├── reports/
│   │   ├── resume/
│   │   └── base.html
│   │
│   ├── media/
│   │
│   └── manage.py
│
├── .gitignore
└── README.md
```

---

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone <repository-url>
```

Move into the project:

```bash
cd AI-Career-Assistant
```

---

### 2. Create Virtual Environment

macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Configure Environment Variables

Create:

```text
backend/.env
```

Example:

```env
SECRET_KEY=your-secret-key
DEBUG=True

DB_NAME=ai_career_assistant
DB_USER=root
DB_PASSWORD=your-database-password
DB_HOST=localhost
DB_PORT=3306

EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-email-app-password
```

Never commit the real `.env` file.

---

### 5. Create MySQL Database

Create a database in MySQL:

```sql
CREATE DATABASE ai_career_assistant;
```

Make sure the database credentials match the values configured inside `.env`.

---

### 6. Move to Backend Directory

```bash
cd backend
```

---

### 7. Apply Database Migrations

```bash
python manage.py migrate
```

If new model changes were made:

```bash
python manage.py makemigrations
python manage.py migrate
```

---

### 8. Seed Master Data

Run:

```bash
python manage.py seed_data
```

This command creates or updates:

- Skill Categories
- Technical Skills
- Job Roles
- Required Skills
- Skill Weights

The command is repeat-safe and can be executed multiple times without creating duplicate master data.

---

### 9. Create Default Course Data

If required:

```bash
python manage.py backfill_courses
```

This creates learning resources for skills that currently do not have course records.

---

### 10. Create Django Superuser

```bash
python manage.py createsuperuser
```

Use the superuser account to access the Django Admin Panel.

---

### 11. Run Django System Check

```bash
python manage.py check
```

Expected output:

```text
System check identified no issues.
```

---

### 12. Run Automated Tests

```bash
python manage.py test
```

Expected result:

```text
OK
```

---

### 13. Start Development Server

```bash
python manage.py runserver
```

Open the application:

```text
http://127.0.0.1:8000/
```

Django Admin:

```text
http://127.0.0.1:8000/admin/
```

---

## 🔁 Main Application Flow

```text
User Registration
        ↓
Login
        ↓
Dashboard
        ↓
Upload Resume
        ↓
Resume File Validation
        ↓
Resume Content Validation
        ↓
Resume Text Extraction
        ↓
Technical Skill Extraction
        ↓
Analyze Resume Against All Job Roles
        ↓
Weighted ATS Skill Calculation
        ↓
Resume Section Score
        ↓
Contact Information Score
        ↓
Final ATS Score
        ↓
Automatic Best Role Detection
        ↓
Interactive Role Comparison
        ↓
Required Skill Analysis
        ↓
Matched & Missing Skills
        ↓
Personalized Recommendations
        ↓
Course Recommendations
        ↓
Generate Professional PDF Report
```

---

## 📊 ATS Scoring Workflow

```text
Resume
   ↓
Extract Skills
   ↓
Compare with Job Role Requirements
   ↓
Weighted Skill Score
   ↓
Check Resume Sections
   ↓
Section Completeness Score
   ↓
Check Email and Phone
   ↓
Contact Information Score
   ↓
Final ATS Score
```

Formula:

```text
Skill Match        70%
Resume Sections    20%
Contact Info       10%
                  -----
Total             100%
```

---

## 🔐 Environment Security

The following files should not be committed:

```text
.env
.DS_Store
__pycache__
media uploads
Python cache files
```

Recommended `.gitignore` entries:

```gitignore
# Environment Variables
.env
**/.env

# macOS
.DS_Store
**/.DS_Store

# Python
__pycache__/
*.py[cod]
*$py.class

# Virtual Environment
.venv/
venv/

# Django Media
backend/media/
media/

# IDE
.vscode/
.idea/
```

---

## 🧑‍💻 Development Commands

Run server:

```bash
python manage.py runserver
```

Run migrations:

```bash
python manage.py makemigrations
python manage.py migrate
```

Run tests:

```bash
python manage.py test
```

Run Django validation:

```bash
python manage.py check
```

Seed job and skill data:

```bash
python manage.py seed_data
```

Backfill missing course resources:

```bash
python manage.py backfill_courses
```

Create admin account:

```bash
python manage.py createsuperuser
```

---

## 🔮 Future Improvements

Possible future improvements include:

- Production Deployment
- Cloud File Storage
- Job Description Based ATS Analysis
- Resume Keyword Optimization
- Advanced NLP Models
- AI Career Chatbot
- RAG-based Career Assistant
- Resume Writing Suggestions
- Interview Preparation Module
- AI Mock Interview
- Live Job Recommendations
- Job Application Tracking
- Email Notifications
- Resume Version Comparison
- Job Description Matching
- Recruiter Dashboard

---

## 🎯 Project Purpose

AI Career Assistant was developed as an MCA academic project to demonstrate the practical implementation of:

- Python
- Django
- MySQL
- NLP
- Resume Processing
- ATS Scoring
- Weighted Recommendation Logic
- Web Development
- Database Design
- User Authentication
- Email Integration
- PDF Reporting
- Automated Testing
- Git and GitHub

The project focuses on solving a real-world problem: helping students and job seekers understand how well their resume matches different career roles and what skills they need to improve.

---

## 👨‍💻 Author

**Nadeem Makwana**

MCA Student  
Aspiring Python / Backend Developer

GitHub Username:

```text
nadeemm26
```

---

## ⚠️ Disclaimer

AI Career Assistant provides automated resume analysis and career recommendations for educational and guidance purposes.

ATS scores, skill recommendations, job-role matches, and learning recommendations are generated by the application and should not be considered guarantees of interview selection, recruitment, or employment.

---

## ⭐ Support

If you find this project useful, consider giving the repository a star.

Contributions, suggestions, and feedback are welcome.

---

**AI Career Assistant — Analyze. Improve. Grow.**