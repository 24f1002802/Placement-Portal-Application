from flask import (Blueprint, jsonify, request)
from flask_jwt_extended import (jwt_required, get_jwt, get_jwt_identity)
from models import (User, Company, PlacementDrive, Application, Student)
from extensions import db
from datetime import datetime
from tasks import (
    export_company_applications_csv,
    export_company_drives_csv,
    send_application_status_email,
    run_task)

company_bp = Blueprint("company", __name__)

def company_required():
    claims = get_jwt()
    return claims.get("role") == "company"

def active_company(user_id):
    user = User.query.get(user_id)
    return user and user.is_active

@company_bp.route( "/company/profile",methods=["GET"])
@jwt_required()
def company_profile():

    if not company_required():
        return jsonify({
            "message": "Unauthorized"
        }), 403

    user_id = get_jwt_identity()
    user = User.query.get(user_id)

    company = Company.query.filter_by(user_id=user_id).first()
    if not company:
        return jsonify({
            "message":"Company not found"
        }), 404

    return jsonify({
        "id":company.id,
        "username":user.username,
        "email":user.email, 
        "company_name":company.company_name,
        "website":company.website,
        "hr_contact":company.hr_contact,
        "approval_status":company.approval_status,
        "is_active":user.is_active
    })


@company_bp.route("/company/create-drive",methods=["POST"])
@jwt_required()
def create_drive():

    if not company_required():
        return jsonify({
            "message": "Unauthorized"
        }), 403

    user_id = get_jwt_identity()
    user = User.query.get(user_id)

    if not user.is_active:
        return jsonify({
            "message":"Company is blacklisted"
        }), 403

    company = Company.query.filter_by(user_id=user_id).first()

    if not company:
        return jsonify({
            "message":"Company not found"
    }), 404
        
    if company.approval_status != "Approved":
        return jsonify({
            "message":"Admin approval required"
        }), 403

    data = request.get_json()

    deadline = datetime.strptime(data["deadline"],"%Y-%m-%d").date()

    if deadline < datetime.utcnow().date():
        return jsonify({
            "message":"Deadline cannot be past date"
        }), 400

    drive = PlacementDrive(
        company_id=company.id,
        job_title=data["job_title"],
        description=data["description"],
        eligibility=data["eligibility"],
        cgpa_cutoff=float(data.get("cgpa_cutoff",0.0)),
        deadline=deadline,
        status="Pending"
    )


    db.session.add(drive)
    db.session.commit()

    return jsonify({
        "message":"Placement drive created successfully"
    })


@company_bp.route("/company/drives",methods=["GET"])
@jwt_required()
def company_drives():

    if not company_required():
        return jsonify({
            "message": "Unauthorized"
        }), 403

    user_id = get_jwt_identity()
    user = User.query.get(user_id)

    company = Company.query.filter_by(user_id=user_id).first()

    if not company:
        return jsonify({
            "message":"Company not found"
        }), 404

    result = []
    if not user.is_active:
        return jsonify({
            "message":"Company is blacklisted","drives":[] 
        })

    drives = PlacementDrive.query.filter_by(company_id=company.id).all()

    for drive in drives:
        applicant_count = Application.query.filter_by(drive_id=drive.id).count()

        result.append({
            "id":drive.id,
            "job_title":drive.job_title,
            "description":drive.description,
            "eligibility":drive.eligibility,
            "created_at":drive.created_at.strftime("%Y-%m-%d"),
            "deadline":drive.deadline.strftime("%Y-%m-%d"),
            "cgpa_cutoff":drive.cgpa_cutoff,
            "status":drive.status,
            "applicant_count":applicant_count
        })

    return jsonify(result)


@company_bp.route("/company/applications",methods=["GET"])
@jwt_required()
def company_applications():

    if not company_required():
        return jsonify({
            "message": "Unauthorized"
        }), 403

    user_id = get_jwt_identity()

    company = Company.query.filter_by(user_id=user_id).first()
    if not company:
        return jsonify({
            "message":"Company not found"
        }), 404

    drives = PlacementDrive.query.filter_by(company_id=company.id).all()
    
    drive_ids = [drive.id for drive in drives]
    applications = Application.query.filter(Application.drive_id.in_(drive_ids)).all()

    result = []
    for application in applications:
        student = Student.query.get(application.student_id)
        if not student:
            continue

        user = User.query.get(student.user_id)
        if not user:
            continue

        drive = PlacementDrive.query.get(application.drive_id)

        result.append({
            "id":application.id,
            "student_name":user.username,
            "student_email":user.email,
            "company_name":company.company_name,
            "job_title":drive.job_title,
            "resume":student.resume,
            "status":application.status,
            "deadline":drive.deadline.strftime("%Y-%m-%d"),
            "is_expired":drive.deadline < datetime.utcnow().date()
        })

    return jsonify(result)


@company_bp.route("/company/update-application/<int:id>",methods=["PUT"])
@jwt_required()
def update_application(id):

    if not company_required():
        return jsonify({
            "message": "Unauthorized"
        }), 403

    user_id = get_jwt_identity()

    user = User.query.get(user_id)
    if not user.is_active:
        return jsonify({
            "message":"Company is blacklisted"
        }), 403

    application = Application.query.get(id)
    if not application:
        return jsonify({
            "message":"Application not found"
        }),404

    drive = PlacementDrive.query.get(application.drive_id)

    company = Company.query.filter_by(user_id=user_id).first()
    if drive.company_id != company.id:
        return jsonify({
            "message":"Unauthorized access"
        }), 403

    data = request.get_json()
    valid_statuses = [
        "Applied",
        "Shortlisted",
        "Interview Scheduled",
        "Selected",
        "Rejected"
    ]

    new_status = data.get("status")

    if new_status not in valid_statuses:
        return jsonify({
            "message":"Invalid status"
        }), 400

    application.status = new_status

    db.session.commit()

    student = Student.query.get(application.student_id)
    student_user = User.query.get(student.user_id)
    drive = PlacementDrive.query.get(application.drive_id)
    company = Company.query.get(drive.company_id)

    run_task(
        send_application_status_email,
        student_user.email,
        student_user.username,
        company.company_name,
        drive.job_title,
        application.status
    )

    return jsonify({
        "message":"Application status updated successfully"
    })


@company_bp.route("/company/update-profile",methods=["PUT"])
@jwt_required()
def update_company_profile():

    if not company_required():
        return jsonify({
            "message": "Unauthorized"
        }), 403

    user_id = get_jwt_identity()
    user = User.query.get(user_id)

    if not user.is_active:
        return jsonify({
            "message":"Company is blacklisted"
        }), 403

    company = Company.query.filter_by(user_id=user_id).first()

    data = request.get_json()
    user.username = data.get("username",user.username)

    new_email = data.get("email")

    if new_email:
        existing = User.query.filter(User.email == new_email, User.id != user.id).first()

        if existing:
            return jsonify({
                "message":"Email already exists"
            }), 400

    user.email = data.get("email",user.email)
    company.company_name = data.get("company_name",company.company_name)
    company.hr_contact = data.get("hr_contact",company.hr_contact)
    company.website = data.get("website",company.website)

    db.session.commit()

    return jsonify({
        "message":"Company profile updated successfully"
    })


@company_bp.route("/company/edit-drive/<int:id>",methods=["PUT"])
@jwt_required()
def edit_drive(id):

    if not company_required():
        return jsonify({
            "message": "Unauthorized"
        }), 403

    user_id = get_jwt_identity()

    user = User.query.get(user_id)
    if not user.is_active:
        return jsonify({
            "message":"Company is blacklisted"
        }), 403

    drive = PlacementDrive.query.get(id)
    if not drive:
        return jsonify({
            "message":"Drive not found"
        }), 404

    company = Company.query.filter_by(user_id=user_id).first()
    if drive.company_id != company.id:
        return jsonify({
            "message":"Unauthorized access"
        }), 403

    data = request.get_json()

    drive.job_title = data.get("job_title",drive.job_title)
    drive.description = data.get("description",drive.description)
    drive.eligibility = data.get("eligibility",drive.eligibility)
    drive.cgpa_cutoff = float(data.get("cgpa_cutoff",drive.cgpa_cutoff))

    if data.get("deadline"):
        new_deadline = datetime.strptime(data["deadline"],"%Y-%m-%d").date()
        if new_deadline < datetime.utcnow().date():
            return jsonify({
                "message":"Deadline cannot be past date"
            }), 400

        drive.deadline = new_deadline
    db.session.commit()

    return jsonify({
        "message":"Drive updated successfully"
    })


@company_bp.route("/company/delete-drive/<int:id>",methods=["DELETE"])
@jwt_required()
def delete_drive(id):

    if not company_required():
        return jsonify({
            "message": "Unauthorized"
        }), 403

    user_id = get_jwt_identity()

    user = User.query.get(user_id)
    if not user.is_active:
        return jsonify({
            "message":"Company is blacklisted"
        }), 403

    drive = PlacementDrive.query.get(id)
    if not drive:
        return jsonify({
            "message":"Drive not found"
        }), 404

    company = Company.query.filter_by(user_id=user_id).first()
    if drive.company_id != company.id:
        return jsonify({
            "message":"Unauthorized access"
        }), 403

    db.session.delete(drive)
    db.session.commit()

    return jsonify({
        "message":"Drive deleted successfully"
    })


@company_bp.route("/company/export-applications-csv",methods=["POST"])
@jwt_required()
def export_company_csv():

    if not company_required():
        return jsonify({
            "message":"Unauthorized"
        }), 403

    user_id = get_jwt_identity()
    user = User.query.get(user_id)

    if not user.is_active:
        return jsonify({
            "message":"Company is blacklisted"
        }), 403

    company = Company.query.filter_by(user_id=user_id).first()

    run_task(
        export_company_applications_csv,
        company.id,
        user.email
    )
    return jsonify({
        "message":"Company CSV export started"
    })


@company_bp.route("/company/export-drives-csv",methods=["POST"])
@jwt_required()
def export_company_drives():

    try:
        print("EXPORT DRIVES ROUTE HIT")
        if not company_required():
            return jsonify({
                "message":"Unauthorized"
            }), 403

        user_id = get_jwt_identity()

        user = User.query.get(user_id)
        if not user:
            return jsonify({
                "message":"User not found"
            }), 404

        company = Company.query.filter_by(user_id=user_id).first()
        if not company:
            return jsonify({
                "message":"Company not found"
            }), 404

        run_task(
            export_company_drives_csv,
            company.id,
            user.email
        )

        print("CELERY TASK STARTED")
        return jsonify({
            "message":"Drives CSV export started"
        }), 200

    except Exception as error:
        print("EXPORT DRIVES ERROR:",str(error))
        return jsonify({
            "message":str(error)
        }), 500