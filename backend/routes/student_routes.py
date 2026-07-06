from flask import (Blueprint, jsonify, request)
from datetime import date
from extensions import db
import os

from flask_jwt_extended import (jwt_required,get_jwt,get_jwt_identity)
from werkzeug.utils import secure_filename

from models import (User,Student,PlacementDrive,Application,Company)
from tasks import (
    export_student_applications,
    export_student_history,
    send_application_email
)

student_bp = Blueprint("student",__name__)

UPLOAD_FOLDER = "uploads"

os.makedirs(UPLOAD_FOLDER,exist_ok=True)

def student_required():
    claims = get_jwt()
    return claims.get("role") == "student"


@student_bp.route("/student/profile",methods=["GET"])
@jwt_required()
def student_profile():

    if not student_required():
        return jsonify({
            "message": "Unauthorized"
        }), 403

    user_id = get_jwt_identity()
    user = User.query.get(user_id)

    student = Student.query.filter_by(user_id=user_id).first()
    if not student:
        return jsonify({
            "message":"Student not found"
        }), 404

    
    return jsonify({
        "id":student.id,
        "username":user.username,
        "email":user.email,
        "branch":student.branch,
        "cgpa":student.cgpa,
        "education": student.education,
        "is_active":user.is_active,
        "resume":student.resume
    })


@student_bp.route("/student/update-profile",methods=["PUT"])
@jwt_required()
def update_profile():

    if not student_required():
        return jsonify({
            "message": "Unauthorized"
        }), 403

    user_id = get_jwt_identity()
    user = User.query.get(user_id)

    if not user.is_active:
        return jsonify({
            "message":"Your account is blocked"
        }), 403

    student = Student.query.filter_by(user_id=user_id).first()
    data = request.get_json()

    new_email = data.get("email")
    if new_email:
        existing = User.query.filter(
            User.email == new_email, User.id != user.id
        ).first()

        if existing:
            return jsonify({
                "message":"Email already exists"
            }), 400

    user.username = data.get("username",user.username)
    user.email = data.get("email",user.email)

    student.branch = data.get("branch",student.branch)
    student.cgpa = data.get("cgpa",student.cgpa)
    student.education = data.get("education",student.education)

    db.session.commit()

    return jsonify({
        "message":"Profile updated successfully"
    })


@student_bp.route("/student/upload-resume",methods=["POST"])
@jwt_required()
def upload_resume():

    if not student_required():
        return jsonify({
            "message": "Unauthorized"
        }), 403

    user_id = get_jwt_identity()
    user = User.query.get(user_id)

    if not user.is_active:
        return jsonify({
            "message":"Your account is blocked"
        }), 403

    student = Student.query.filter_by(user_id=user_id).first()

    if "resume" not in request.files:
        return jsonify({
            "message":"Resume file required"
        }), 400

    file = request.files["resume"]
    allowed_extensions = ["pdf","doc","docx"]

    extension = (file.filename.split(".")[-1].lower())

    if extension not in allowed_extensions:
        return jsonify({
            "message":"Only PDF/DOC/DOCX allowed"
        }), 400

    if file.filename == "":
        return jsonify({
            "message":"No file selected"
        }), 400


    if student.resume:
        old_path = os.path.join(UPLOAD_FOLDER,student.resume)

        if os.path.exists(old_path):
            os.remove(old_path)

    filename = (f"{user_id}_{secure_filename(file.filename)}")
    filepath = os.path.join(UPLOAD_FOLDER,filename)
    file.save(filepath)
    student.resume = filename
    db.session.commit()

    return jsonify({
        "message":"Resume uploaded successfully"
    })


@student_bp.route("/student/approved-drives",methods=["GET"])
@jwt_required()
def approved_drives():

    if not student_required():
        return jsonify({
            "message": "Unauthorized"
        }), 403

    user_id = get_jwt_identity()
    student = Student.query.filter_by(user_id=user_id).first()

    if not student:
        return jsonify({
            "message":"Student not found"
        }), 404

    drives = PlacementDrive.query.filter_by(status="Approved").all()
    result = []

    for drive in drives:
        company = Company.query.get(drive.company_id)

        if not company:
            continue

        company_user = User.query.get(company.user_id)
        if not company_user:
            continue

        if not company_user.is_active:
            continue

        if drive.deadline and drive.deadline < date.today():
            continue

        result.append({
            "id":drive.id,
            "company_name":company.company_name,
            "job_title":drive.job_title,
            "description":drive.description,
            "eligibility":drive.eligibility,
            "cgpa_cutoff":drive.cgpa_cutoff,
            "deadline":drive.deadline.strftime("%Y-%m-%d"),
            "status":drive.status,
            "is_eligible":student.cgpa >= drive.cgpa_cutoff,
        })

    return jsonify(result)


@student_bp.route("/student/apply/<int:id>",methods=["POST"])
@jwt_required()
def apply_drive(id):

    if not student_required():
        return jsonify({
            "message": "Unauthorized"
        }), 403

    user_id = get_jwt_identity()

    student = Student.query.filter_by(user_id=user_id).first()
    user = User.query.get(user_id)

    if not user.is_active:
        return jsonify({
            "message":"Your account is blocked"
        }), 403

    drive = PlacementDrive.query.get(id)

    if not drive:
        return jsonify({
            "message":"Drive not found"
        }), 404

    if drive.status != "Approved":
        return jsonify({
            "message":"Drive not approved"
        }), 400

    if drive.deadline < date.today():
        return jsonify({
            "message":"Drive expired"
        }), 400

    company = Company.query.get(drive.company_id)
    if not company:
        return jsonify({
            "message":"Company not found"
        }), 404
    company_user = User.query.get(company.user_id)

    if not company_user.is_active:
        return jsonify({
            "message":"Company account is blocked"
        }), 403

    existing = Application.query.filter_by(student_id=student.id,drive_id=id).first()

    if existing:
        return jsonify({
            "message":"Already applied"
        }), 400

    if not student.resume:
        return jsonify({
            "message":"Please upload resume first"
        }), 400

    if student.cgpa < drive.cgpa_cutoff:
        return jsonify({
            "message":f"Minimum CGPA required is {drive.cgpa_cutoff}"
        }), 400

    application = Application(
        student_id=student.id,
        drive_id=id,
        status="Applied"
    )

    db.session.add(application)
    db.session.commit()

    send_application_email.delay(
        user.email,
        user.username,
        company.company_name,
        drive.job_title
    )

    return jsonify({"message":"Application submitted successfully"})

@student_bp.route("/student/my-applications",methods=["GET"])
@jwt_required()
def my_applications():

    if not student_required():
        return jsonify({
            "message": "Unauthorized"
        }), 403

    user_id = get_jwt_identity()

    student = Student.query.filter_by(user_id=user_id).first()
    if not student:
        return jsonify({
            "message":"Student not found"
        }), 404
        
    applications = Application.query.filter_by(student_id=student.id).all()

    result = []
    for application in applications:
        drive = PlacementDrive.query.get(application.drive_id)

        if not drive:
            continue

        company = Company.query.get(drive.company_id)

        result.append({
            "application_id":application.id,
            "drive_id":application.drive_id,
            "company_name":company.company_name,
            "job_title":drive.job_title,
            "status":application.status,
            "eligibility":drive.eligibility,
            "deadline":drive.deadline.strftime("%Y-%m-%d"),
            "applied_at":application.applied_at.strftime("%Y-%m-%d %H:%M")
        })

    return jsonify(result)


@student_bp.route("/student/placement-history",methods=["GET"])
@jwt_required()
def placement_history():

    if not student_required():
        return jsonify({
            "message": "Unauthorized"
        }), 403

    user_id = get_jwt_identity()
    student = Student.query.filter_by(user_id=user_id).first()

    if not student:
        return jsonify({
            "message": "Student not found"
        }), 404

    applications = Application.query.filter_by(student_id=student.id).all()

    result = []

    for application in applications:
        drive = PlacementDrive.query.get(application.drive_id)

        if not drive:
            continue

        company = Company.query.get(drive.company_id)

        if not company:
            continue

        if (drive.deadline < date.today()
            or
            application.status in ["Selected","Rejected","Shortlisted","Interview Scheduled"]):

            result.append({
                "company_name":company.company_name,
                "job_title":drive.job_title,
                "status":application.status,
                "applied_at":application.applied_at.strftime("%Y-%m-%d %H:%M"),
                "deadline":str(drive.deadline)
            })

    return jsonify(result)


@student_bp.route("/student/export-applications",methods=["POST"])
@jwt_required()
def export_applications_csv():

    try:
        user_id = get_jwt_identity()

        if not student_required():
            return jsonify({
                "message":"Unauthorized"
            }), 403

        student = Student.query.filter_by(user_id=user_id).first()
        if not student:
            return jsonify({
                "message":"Student not found"
            }), 404
        user = User.query.get(user_id)

        export_student_applications.delay(
            student.id,
            user.email
        )
        return jsonify({
            "message":"Applications CSV will be sent to your email"
        })

    except Exception as error:
        print(error)
        return jsonify({
            "message":str(error)
        }), 500


@student_bp.route("/student/export-history-csv",methods=["POST"])
@jwt_required()
def export_history_csv():

    try:
        user_id = get_jwt_identity()
        user = User.query.get(user_id)

        if not student_required():
            return jsonify({
                "message":"Unauthorized"
            }), 403

        student = Student.query.filter_by(user_id=user_id).first()
        if not student:
            return jsonify({
                "message":"Student not found"
            }), 404

        export_student_history.delay(
            student.id,
            user.email
        )
        return jsonify({
            "message":"History CSV will be sent to your email"
        })

    except Exception as error:
        print(error)
        return jsonify({
            "message":str(error)
        }), 500

        