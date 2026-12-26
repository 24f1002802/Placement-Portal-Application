# Placement Portal Application (PPA V2)

A full-stack **Placement Portal Application (PPA)** developed for the **Modern Application Development – II (MAD-II, CS2006)** project in the **IIT Madras BS Degree Program**. The platform provides role-based access for **Admins**, **Companies**, and **Students** to manage company approvals, placement drives, student applications, resume uploads, Redis caching, analytics, and automated Celery notifications.

---

## Live Deployment

| Service | Platform | URL |
| :--- | :--- | :--- |
| **Frontend (SPA)** | Vercel | https://placement-portal-application-lvi2.vercel.app |
| **Backend (REST API)** | Render | https://placement-portal-application-5jm8.onrender.com |
| **Redis (Cache & Broker)** | Upstash | Managed TLS Redis (`rediss://`) |
| **Demo Video** | Google Drive | https://drive.google.com/file/d/1Yjblv8MvsE0ugKVY_72fkTLQQ9zud8Gq/view?usp=sharing |
| **LinkedIn** | Profile | https://www.linkedin.com/in/shubham-yadav-402483345/ |

> **Note:** The Render backend runs on the free tier and may take ~50 seconds to wake up after inactivity. An UptimeRobot monitor pings it every 5 minutes to keep it responsive.

### Default Admin Credentials
```text
Email: admin@gmail.com
Password: 12345
```

---

## Features

### Role-Based Access Control
- Stateless JWT authentication (`Flask-JWT-Extended`, 2-hour token expiry)
- Password hashing using `Werkzeug`
- Separate dashboards for **Admin**, **Company**, and **Student**
- Protected backend endpoints and Vue Router navigation guards

### Admin Features
- Dashboard KPIs and interactive Chart.js analytics (**Redis cached, 60s TTL**)
- Approve or reject pending companies
- Approve or reject placement drives (triggers Discord alert on approval)
- Search and view all students, companies, drives, and applications
- Override application statuses (triggers email notification to student)
- Activate or soft-blacklist students and companies (preserves history)

### Company Features
- Register, log in, and track approval status
- Manage company profile (HR contact, website)
- Create, edit, and delete placement drives with CGPA cutoff and deadline
- View drive-wise applicants and open/download uploaded resumes
- Update candidate statuses (Shortlist / Select / Reject) with email alerts
- Export applications and drives as CSV via Celery

### Student Features
- Register, log in, and update academic profile (education, branch, CGPA)
- Upload and replace resume files
- Browse and search approved placement drives with eligibility filtering
- Apply once per drive (duplicate prevention via DB constraint + API check)
- Track live application statuses and view placement history
- Export application history and placement history as CSV via Celery

### Automated Background Jobs (Celery + Redis Beat, IST)
- **Daily Deadline Reminder** — Runs daily at `09:00 AM IST` and posts Discord webhook alerts for approved drives closing within 2 days
- **Monthly Placement Report** — Runs on the 1st of every month at `09:00 AM IST`, generates a CSV report (`monthly_report_<month>_<year>.csv`) with total drives, applications, and selections, and emails it to the Admin
- **Event-Driven Notifications** — Discord alert on drive approval; Flask-Mail emails on application submission and status updates
- **On-Demand CSV Exports** — Async student application/history exports and company application/drive exports delivered via email

---

## Tech Stack

### Backend
- Python 3.10+
- Flask & Flask-CORS
- Flask-SQLAlchemy (SQLite: `instance/ppa.db`)
- Flask-JWT-Extended & Werkzeug
- Flask-Caching & Redis
- Celery & Celery Beat (`Asia/Kolkata`)
- Flask-Mail (Gmail SMTP, TLS port 587)
- Requests (Discord webhook POST alerts)
- python-dotenv & Gunicorn

### Frontend
- Vue.js 3.4 & Vite 5.2
- Vue Router 4.3
- Axios 1.6
- Bootstrap 5.3
- Chart.js 4.5 & vue-chartjs 5.3
- Vue Toastification

---

## Project Structure

```text
Placement-Portal-Application/
├── .gitignore
├── README.md
├── project_report.pdf
├── backend/
│   ├── app.py
│   ├── config.py
│   ├── extensions.py
│   ├── models.py
│   ├── requirements.txt
│   ├── tasks.py
│   ├── uploads/            # Runtime resume uploads
│   ├── exports/            # Runtime generated CSV reports
│   └── routes/
│       ├── auth_routes.py
│       ├── admin_routes.py
│       ├── company_routes.py
│       └── student_routes.py
└── frontend/
    ├── index.html
    ├── package.json
    ├── vercel.json
    ├── vite.config.js
    └── src/
        ├── App.vue
        ├── main.js
        ├── assets/css/main.css
        ├── components/Navbar.vue
        ├── router/index.js
        ├── services/api.js
        └── views/
            ├── login.vue
            ├── register.vue
            ├── admin/      # 9 admin dashboard views
            ├── company/    # 8 company portal views
            └── student/    # 7 student portal views
```

---

## Database Entities

- **User** — Authentication, hashed password, role (`admin` / `company` / `student`), `is_active` flag for soft blacklisting
- **Company** — Profile details (`company_name`, `hr_contact`, `website`), `approval_status`, `1:N` drives
- **Student** — Academic profile (`education`, `branch`, `cgpa`), uploaded `resume` filename, `1:N` applications
- **PlacementDrive** — `job_title`, `description`, `eligibility`, `cgpa_cutoff`, `deadline`, `status`, timestamps
- **Application** — Links `Student` and `PlacementDrive` with `status`, timestamps, and composite `UniqueConstraint('student_id', 'drive_id', name='unique_application')`

---

## Local Setup & Installation

### Prerequisites
- Python 3.10+
- Node.js 18+
- Redis Server

### 1. Clone the Repository
```bash
git clone https://github.com/24f1002802/Placement-Portal-Application.git
cd Placement-Portal-Application
```

### 2. Backend Setup
```bash
cd backend
python -m venv .venv

# Windows
.venv\Scripts\activate

# Linux / macOS
source .venv/bin/activate

pip install -r requirements.txt
```

### 3. Environment Variables

Create `backend/.env`:
```env
SECRET_KEY=your_secret_key
JWT_SECRET_KEY=your_jwt_secret_key
REDIS_URL=redis://localhost:6379/0
FRONTEND_URL=http://localhost:5173
MAIL_USERNAME=your_email@gmail.com
MAIL_PASSWORD=your_gmail_app_password
DISCORD_WEBHOOK_URL=your_discord_webhook_url
```

*(Optional for frontend deployment)* Create `frontend/.env` or set in Vercel:
```env
VITE_API_URL=http://127.0.0.1:5000
```

### 4. Start All Services

```bash
# Terminal 1 - Backend API (http://localhost:5000)
cd backend
python app.py

# Terminal 2 - Celery Worker (Windows uses --pool=solo)
cd backend
python -m celery -A tasks.celery worker --loglevel=info --pool=solo

# Terminal 3 - Celery Beat Scheduler
cd backend
python -m celery -A tasks.celery beat --loglevel=info

# Terminal 4 - Vue Frontend (http://localhost:5173)
cd frontend
npm install
npm run dev
```

---

## Deployment Summary

### Backend (Render)
- **Root Directory:** `backend`
- **Build Command:** `pip install -r requirements.txt`
- **Start Command:** `gunicorn app:app --bind 0.0.0.0:$PORT`
- **Env Vars:** `SECRET_KEY`, `JWT_SECRET_KEY`, `REDIS_URL` (`rediss://...`), `FRONTEND_URL`, `MAIL_USERNAME`, `MAIL_PASSWORD`, `DISCORD_WEBHOOK_URL`

### Frontend (Vercel)
- **Root Directory:** `frontend`
- **Framework Preset:** `Vite`
- **Build Command:** `npm run build` | **Output Directory:** `dist`
- **Env Var:** `VITE_API_URL` = `https://placement-portal-application-5jm8.onrender.com`
- SPA routing rewrites are configured in `frontend/vercel.json`.

---

## AI Usage Declaration

AI/LLM tools were used minimally (~5–7%) for debugging assistance, minor route/deployment fixes, and documentation formatting. All architecture design, database modeling, core application logic, integration, and testing were completed and verified by the student.

---

## Author

- **Name:** Shubham Yadav
- **Roll No:** 24F1002802
- **Program:** IIT Madras BS Degree Program (MAD-II, CS2006)
- **Email:** [24f1002802@ds.study.iitm.ac.in](mailto:24f1002802@ds.study.iitm.ac.in)
- **GitHub:** https://github.com/24f1002802
- **LinkedIn:** https://www.linkedin.com/in/shubham-yadav-402483345/

---

## Submission Checklist

- [x] Private GitHub repository pushed with full source code
- [x] Collaborator added: `MADII-cs2006`
- [x] 5-page project report (`project_report.pdf`) with ER diagram, architecture diagram, and file tree
- [x] Demo video link and AI usage declaration included
- [x] Live deployment on Vercel + Render + Upstash Redis
- [x] Final ZIP package prepared for Viva Portal
