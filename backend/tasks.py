from celery import Celery
from celery.schedules import crontab
from config import Config
import requests
import os
import csv
import threading

from flask_mail import Message
from extensions import (mail,db)
from datetime import (datetime,timedelta,date)
from models import (PlacementDrive, Application, Company, Student,User)


celery = Celery("ppa", broker=Config.REDIS_URL, backend=Config.REDIS_URL)
celery.conf.timezone = "Asia/Kolkata"

def run_task(task, *args):
    use_celery = os.getenv("USE_CELERY", "false" if os.getenv("RENDER") else "true").lower() == "true"
    if use_celery:
        try:
            task.delay(*args)
            return
        except Exception as error:
            print("CELERY UNAVAILABLE, RUNNING IN THREAD:", error)
    threading.Thread(target=task.run, args=args, daemon=True).start()

celery.conf.beat_schedule = {"deadline-daily-reminder": 
                                {"task":"tasks.daily_deadline_reminder",
                                "schedule":
                                crontab(hour=9,minute=0),},
                                
    "monthly-report": {"task":"tasks.generate_monthly_report",
                            "schedule":
                            crontab(day_of_month=1,hour=9,minute=0),}}


@celery.task()
def daily_deadline_reminder():

    from app import app
    with app.app_context():
        webhook_url = Config.DISCORD_WEBHOOK_URL
    
        if not webhook_url:
            return "Webhook URL missing"

        today = datetime.utcnow().date()
        next_two_days = (today + timedelta(days=2))

        drives = (PlacementDrive.query.filter(
                PlacementDrive.status== "Approved",
                PlacementDrive.deadline>= today,
                PlacementDrive.deadline<= next_two_days
            ).order_by(PlacementDrive.deadline.asc()).all())

        for drive in drives:
            company = Company.query.get(drive.company_id)
            if not company:
                continue

            company_user = User.query.get(company.user_id)
            if not company_user:
                continue

            if not company_user.is_active:
                continue

            payload = {
                "content":

f"""
PLACEMENT DEADLINE REMINDER

Company:
{company.company_name}

Role:
{drive.job_title}

Description:
{drive.description}

Eligibility:
{drive.eligibility}

Minimum CGPA:
{drive.cgpa_cutoff}

Deadline:
{drive.deadline}

Status:
{drive.status}

Apply Before Deadline
"""
            }


            response = requests.post(webhook_url,json=payload)
            print("DISCORD REMINDER:",response.status_code)

        return "Discord reminders sent"




@celery.task
def send_approved_drive_notification(company_name, job_title, description, eligibility, cgpa_cutoff, deadline):

    from app import app
    with app.app_context():
        webhook_url = Config.DISCORD_WEBHOOK_URL

        payload = {
            "content":

f"""
NEW APPROVED PLACEMENT DRIVE

Company:
{company_name}

Role:
{job_title}

Description:
{description}

Eligibility:
{eligibility}

Minimum CGPA:
{cgpa_cutoff}

Deadline:
{deadline}

Apply Now On Placement Portal
"""
        }

        response = requests.post(webhook_url,json=payload)
        print("NEW DRIVE DISCORD:",response.status_code)

        students = Student.query.all()
        for student in students:
            user = User.query.get(student.user_id)
            if not user:
                continue

            if not user.is_active:
                continue

            msg = Message(subject="New Approved Placement Drive",recipients=[user.email],
                body=f"""

Hello {user.username},

A new placement drive has been approved.

Company:
{company_name}

Role:
{job_title}

Description:
{description}

Eligibility:
{eligibility}

Minimum CGPA:
{cgpa_cutoff}

Deadline:
{deadline}

Login to Placement Portal
and apply now.

Thank You
"""
            )


            mail.send(msg)
            print(f"Drive email sent to "f"{user.email}")



@celery.task
def generate_monthly_report():

    from app import app
    with app.app_context():
        today = datetime.utcnow()
        if today.month == 1:
            report_month = 12
            report_year = today.year - 1
        else:
            report_month = today.month - 1
            report_year = today.year

        total_drives = (
            PlacementDrive.query.filter(
                db.extract("month",PlacementDrive.created_at) == report_month,
                db.extract("year",PlacementDrive.created_at) == report_year).count())

        total_applied = (
            Application.query.filter(
                db.extract("month",Application.applied_at) == report_month,
                db.extract("year",Application.applied_at) == report_year).count())

        total_selected = (
            Application.query.filter(
                Application.status== "Selected",
                db.extract("month",Application.applied_at) == report_month,
                db.extract("year",Application.applied_at) == report_year).count())

        os.makedirs("exports", exist_ok=True)

        csv_filename = os.path.join(
            "exports",
            f"monthly_report_{report_month}_{report_year}.csv"
        )

        with open(csv_filename, "w", newline="") as csvfile:
            writer = csv.writer(csvfile)

            writer.writerow(["Metric", "Value"])
            writer.writerow(["Total Drives Conducted", total_drives])
            writer.writerow(["Total Students Applied", total_applied])
            writer.writerow(["Total Students Selected", total_selected])

        admin = User.query.filter_by(role="admin").first()
        if not admin:
            return "Admin not found"

        try:
            msg = Message(
                subject=f"Monthly Placement Activity Report - {report_month}/{report_year}",
                recipients=[admin.email])

            msg.body = f"""
Hello Admin,

Monthly placement activity report
for {report_month}/{report_year}
has been generated successfully.

Please find attached CSV report.

Thank You
"""

            with open(csv_filename, "rb") as csv_file:
                msg.attach(
                    "monthly_report.csv",
                    "text/csv",
                    csv_file.read()
                )
            mail.send(msg)
            print("MONTHLY CSV REPORT SENT")

        except Exception as error:
            print("MONTHLY REPORT ERROR:",error)



@celery.task
def export_student_applications(student_id,email):

    from app import app
    with app.app_context():
        try:
            print("APPLICATION EXPORT TASK STARTED")
            applications = (Application.query.filter_by(student_id=student_id).all())

            os.makedirs("exports",exist_ok=True)
            filename = (f"exports/student_{student_id}.csv")

            with open(filename,"w",newline="",encoding="utf-8") as file:
                writer = csv.writer(file)
                writer.writerow(["Company","Job Title","Status","Applied Date"])

                for app_obj in applications:
                    drive = PlacementDrive.query.get(app_obj.drive_id)
                    if not drive:
                        continue

                    company = Company.query.get(drive.company_id)
                    if not company:
                        continue

                    writer.writerow([company.company_name,drive.job_title,app_obj.status,app_obj.applied_at])

            print("CSV CREATED")
            msg = Message(subject="Applications CSV Export",recipients=[email])

            msg.body = """
Applications CSV export generated successfully.

CSV file attached.
"""

            with open(filename, "rb") as file:
                msg.attach(filename="applications.csv",
                content_type="application/octet-stream",
                data=file.read())

            print("ATTACHMENT ADDED")
            mail.send(msg)
            print("APPLICATION EMAIL SENT")

        except Exception as error:
            print("APPLICATION EXPORT ERROR:",str(error))




@celery.task
def export_company_applications_csv(company_id,email):

    from app import app
    with app.app_context():
        os.makedirs("exports",exist_ok=True)

        filename = (
            f"exports/company_"
            f"{company_id}_applications.csv"
        )

        drives = (PlacementDrive.query.filter_by(company_id=company_id).all())

        with open(filename,"w",newline="",encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["Student Name","Student Email","Drive Title","Application Status","Applied Date"])

            for drive in drives:
                applications = (Application.query.filter_by(drive_id=drive.id).all())

                for app_data in applications:
                    student = Student.query.get(app_data.student_id)
                    if not student:
                        continue

                    user = User.query.get(student.user_id)
                    if not user:
                        continue

                    writer.writerow([user.username,user.email,drive.job_title,app_data.status,app_data.applied_at])

        msg = Message(
            subject="Company Applications CSV Export",
            recipients=[email],
            body=f"""

Company applications export
generated successfully.

File:
{filename}
"""
        )
        with open(filename,"rb") as file:
            msg.attach(filename,"text/csv",file.read())

        try:
            print("Sending company applications export email...")
            mail.send(msg)
            print("Company applications export email sent")

        except Exception as error:
            print("MAIL ERROR:",error)

  


@celery.task
def export_company_drives_csv(company_id,email):

    from app import app
    with app.app_context():
        os.makedirs("exports",exist_ok=True)

        filename = (
            f"exports/company_"
            f"{company_id}_drives.csv"
        )

        drives = (PlacementDrive.query.filter_by(company_id=company_id).all())

        with open(filename,"w",newline="",encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["Drive ID","Job Title","Description","Eligibility","CGPA Cutoff","Deadline","Status","Applicants Count"])


            for drive in drives:
                applicant_count = (Application.query.filter_by(drive_id=drive.id).count())

                writer.writerow([
                    drive.id,
                    drive.job_title,
                    drive.description,
                    drive.eligibility,
                    drive.cgpa_cutoff,
                    drive.deadline,
                    drive.status,
                    applicant_count
                ])


        try:
            print("TASK STARTED")
            msg = Message(
                subject="Company Drives CSV Export",
                recipients=[email]
            )

            msg.body = """
        Placement drives CSV export generated successfully.
        CSV file attached.
        """

            with open(filename, "rb") as file:
                msg.attach(
                    "company_drives.csv",
                    "text/csv",
                    file.read()
                )

            print("ATTACHMENT ADDED")
            mail.send(msg)
            print("EMAIL SENT SUCCESSFULLY")

        except Exception as error:
            print("MAIL ERROR:", str(error))




@celery.task
def export_student_history(student_id,email):

    from app import app
    with app.app_context():
        try:
            print("HISTORY EXPORT TASK STARTED")
            applications = (Application.query.filter_by(student_id=student_id).all())

            os.makedirs("exports",exist_ok=True)
            filename = (f"exports/history_{student_id}.csv")

            with open(filename,"w",newline="",encoding="utf-8") as file:
                writer = csv.writer(file)
                writer.writerow([
                    "Company",
                    "Job Title",
                    "Status",
                    "Deadline"
                ])

                for app_obj in applications:
                    drive = PlacementDrive.query.get(app_obj.drive_id)
                    if not drive:
                        continue

                    company = Company.query.get(drive.company_id)
                    if not company:
                        continue

                    if drive.deadline < date.today():
                        writer.writerow([
                            company.company_name,
                            drive.job_title,
                            app_obj.status,
                            drive.deadline
                        ])

            print("HISTORY CSV CREATED")
            msg = Message(
                subject="Placement History CSV",
                recipients=[email]
            )

            msg.body = """
Placement history CSV generated successfully.

CSV file attached.
"""

            with open(filename, "rb") as file:
                msg.attach(
                    filename="history.csv",
                    content_type="application/octet-stream",
                    data=file.read()
                )

            print("HISTORY ATTACHMENT ADDED")
            mail.send(msg)
            print("HISTORY EMAIL SENT")

        except Exception as error:
            print("HISTORY EXPORT ERROR:",str(error))




@celery.task
def send_application_email(email,username,company_name,job_title):

    from app import app
    with app.app_context():
        try:
            msg = Message(
                subject="Job Application Submitted",
                recipients=[email],

                body=f"""
Hello {username},

You have successfully applied for:

Job Role:
{job_title}

Company:
{company_name}

Application Status:
Applied

Thank You
"""
            )

            mail.send(msg)
            print(f"Application email sent to {email}")

        except Exception as error:
            print("APPLICATION EMAIL ERROR:",str(error))




@celery.task
def send_application_status_email(email,username,company_name,job_title,status):

    from app import app
    with app.app_context():
        try:
            msg = Message(
                subject="Application Status Updated",
                recipients=[email],

                body=f"""
Hello {username},

Your application status has been updated.

Company:
{company_name}

Job Role:
{job_title}

New Status:
{status}

Thank You
"""
            )
            mail.send(msg)
            print(f"Status email sent to {email}")

        except Exception as error:
            print("STATUS EMAIL ERROR:",str(error))





         