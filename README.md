# Placement Portal Application (PPA) V2
A comprehensive Placement Portal Application (PPA) developed for the Modern Application Development II (MAD-II) project. The system provides role-based access for Admins, Companies, and Students, enabling efficient placement drive management, student applications, company approvals, and automated notifications.
---

## Features

### Role-Based Access Control
* Secure authentication using JWT
* Separate dashboards for Admin, Company, and Student
* Protected routes and authorization checks

### Student Features
* Register and login
* Update profile information
* Upload resume
* View approved placement drives
* Apply for placement drives
* Track application status
* View placement history
* Export application history via CSV

### Company Features
* Register and login
* Create placement drives
* Edit placement drives
* Delete placement drives
* Manage applications
* Update application status
* View applicant details
* Export applications and drives via CSV

### Admin Features
* Approve or reject companies
* Approve or reject placement drives
* View students, companies, and applications
* Blacklist or activate students
* Blacklist or activate companies
* Monitor placement statistics

### Automated Background Jobs
* Daily placement drive deadline reminders
* Monthly placement activity reports
* Application status email notifications
* Placement drive approval notifications
* CSV export generation using Celery

### Notifications
* Email notifications using Flask-Mail
* Discord webhook notifications
* Monthly admin reports
---

## Tech Stack

### Backend
* Python
* Flask
* Flask-JWT-Extended
* Flask-SQLAlchemy
* SQLite
* Redis
* Celery
* Flask-Mail

### Frontend
* Vue.js 3
* Vue Router
* Axios
* Bootstrap 5
* Bootstrap Icons
* Vue Toastification
---

## Project Structure
```text
Placement-Portal-Application/

├── backend/
│   ├── app.py
│   ├── config.py
│   ├── extensions.py
│   ├── models.py
│   ├── tasks.py
│   ├── routes/
│   │   ├── auth_routes.py
│   │   ├── admin_routes.py
│   │   ├── company_routes.py
│   │   └── student_routes.py
│   └── exports/
│
├── frontend/
│   ├── src/
│   │   ├── views/
│   │   ├── components/
│   │   ├── router/
│   │   └── services/
│   └── package.json
│
└── README.md
```

---

## Database Entities

### User
* Authentication and role management

### Student
* Student profile
* Resume upload
* Placement history

### Company
* Company profile
* Approval status
* Placement drives

### Placement Drive
* Job title
* Eligibility criteria
* CGPA cutoff
* Deadline
* Approval status

### Application
* Student applications
* Application status tracking
---

## Prerequisites
Install the following software:

* Python 3.10+
* Node.js 18+
* Redis Server
---

## Installation & Setup

### Clone Repository
```bash
git clone <repository-url>
cd Placement-Portal-Application
```
---

## Backend Setup
```bash
cd backend
python -m venv .venv

# Windows
.venv\Scripts\activate

# python -m pip install -r requirements.txt

# Linux/Mac
source .venv/bin/activate
pip install -r requirements.txt
```
---

## Environment Variables
Create a `.env` file in the backend folder and configure:

```env
SECRET_KEY=your_secret_key
MAIL_SERVER=smtp.gmail.com
MAIL_PORT=587
MAIL_USE_TLS=True
MAIL_USERNAME=your_email@gmail.com
MAIL_PASSWORD=your_app_password
DISCORD_WEBHOOK_URL=your_webhook_url
```
---

## Start Backend Server

```bash
cd backend
python app.py
```
Backend URL:
```text
http://localhost:5000
```
---

## Start Celery Worker
```bash
cd backend
python -m celery -A tasks.celery worker --loglevel=info --pool=solo
```
---

## Start Celery Beat Scheduler
```bash
cd backend
python -m celery -A tasks.celery beat --loglevel=info   
```
---

## Frontend Setup
```bash
cd frontend
npm install
npm run dev
```

Frontend URL:

```text
http://localhost:5173
```
---

## Default Admin Credentials
```text
Email: admin@gmail.com
Password: 12345
```
---
## Background Jobs

### Daily Reminder
Runs every day and sends reminders for upcoming placement drive deadlines.

### Monthly Report
Runs monthly and generates a PDF report containing:

* Total drives conducted
* Total students applied
* Total students selected

### CSV Export
Generates and emails:

* Student application history
* Company applications
* Company drives

---

# Milestone Completion Summary

## Milestone-0 PPA-V2 Setup

* Created GitHub repository
* Added README and project structure
* Configured Flask and VueJS environment

## Milestone-PPA-V2 DB-Schema

* Created User, Student, Company, PlacementDrive and Application models
* Implemented SQLAlchemy relationships
* Added unique constraints for application validation

## Milestone-PPA-V2 Auth-RBAC

* Implemented JWT authentication
* Role-based access control for Admin, Company and Student
* Protected API endpoints

## Milestone-PPA-V2 Admin-Dashboard

* Dashboard statistics
* Company approval and rejection
* Drive approval and rejection
* Student and company management
* Search and blacklist functionality

## Milestone-PPA-V2 Company-Dashboard

* Company profile management
* Placement drive creation and management
* Application review system
* Status updates and candidate shortlisting

## Milestone-PPA-V2 Student-Dashboard

* Student profile management
* Resume upload
* Placement drive search and application
* Application tracking

## Milestone-PPA-V2 Placement-Tracking

* Complete application history
* Duplicate application prevention
* Eligibility validation
* Placement status management

## Milestone-PPA-V2 Celery-Redis

* Daily reminder jobs
* Monthly placement reports
* Asynchronous CSV exports
* Email notifications

## Milestone-PPA-V2 Redis-Caching

* Redis caching implementation
* Cache expiry policies
* Dashboard performance optimization

## Milestone-PPA-V2 Responsive-UI

* Responsive Bootstrap interface
* Mobile-friendly layouts
* Frontend and backend validation


## Milestone-PPA-V2 Final-Submission

* Final testing and debugging
* Documentation and report preparation
* Demo video recording
* Submission package creation

---

# Project Demonstration Video

Google Drive Link:

```text
https://drive.google.com/file/d/1Yjblv8MvsE0ugKVY_72fkTLQQ9zud8Gq/view?usp=sharing
```

```text
Anyone with the link can view
```

---

# Final Submission Checklist

Push complete repository to GitHub (Private)
Add collaborator:
```text
MADII-cs2006
```

Verify Flask backend is running
Verify Vue frontend is running
Verify Redis server is running
Verify Celery worker is running
Verify Celery Beat scheduler is running
Include complete source code
Include project report (3–5 pages)
Include ER Diagram
Include Google Drive video link
Include AI Usage Declaration
Create final ZIP file
Submit ZIP file on Viva Portal
---

# AI Usage Declaration

AI tools were used for:

* Learning concepts
* Debugging assistance
* Code suggestions
* Documentation support

The final application design, implementation, integration, testing, and project submission were completed by the student.


