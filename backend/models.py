from extensions import db
from datetime import datetime

class User(db.Model):

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    role = db.Column(db.String(20), nullable=False)
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    company = db.relationship("Company",backref="user",uselist=False)
    student = db.relationship("Student",backref="user",uselist=False)


class Company(db.Model):

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer,db.ForeignKey("user.id"))
    company_name = db.Column(db.String(200))
    hr_contact = db.Column(db.String(100))
    website = db.Column(db.String(200))
    approval_status = db.Column(db.String(20),default="Pending")

    drives = db.relationship("PlacementDrive",backref="company",cascade="all, delete")


class Student(db.Model):

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer,db.ForeignKey("user.id"))
    education = db.Column(db.String(100))
    branch = db.Column(db.String(100))
    cgpa = db.Column(db.Float)
    resume = db.Column(db.String(200))

    applications = db.relationship("Application",backref="student",cascade="all, delete")


class PlacementDrive(db.Model):

    id = db.Column(db.Integer, primary_key=True)
    company_id = db.Column(db.Integer,db.ForeignKey("company.id"))

    job_title = db.Column(db.String(200))
    description = db.Column(db.Text)
    eligibility = db.Column(db.String(200))
    cgpa_cutoff = db.Column(db.Float,default=0.0)
    deadline = db.Column(db.Date)
    status = db.Column(db.String(20),default="Pending")
    created_at = db.Column(db.DateTime,default=datetime.utcnow)
    approved_at = db.Column(db.DateTime)

    applications = db.relationship("Application",backref="drive",cascade="all, delete")


class Application(db.Model):
    
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer,db.ForeignKey("student.id"))
    drive_id = db.Column(db.Integer,db.ForeignKey("placement_drive.id"))
    
    status = db.Column(db.String(20),default="Applied")
    created_at = db.Column(db.DateTime,default=datetime.utcnow)
    applied_at = db.Column(db.DateTime,default=datetime.utcnow)

    __table_args__ = (db.UniqueConstraint('student_id','drive_id',name='unique_application'),)


