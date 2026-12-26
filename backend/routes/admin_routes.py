from flask import (Blueprint, jsonify, request)
from flask_jwt_extended import (jwt_required, get_jwt)
from models import (User, Company, Student, PlacementDrive, Application)
from extensions import (db, cache)
from datetime import datetime, date
from sqlalchemy import or_
from tasks import (send_approved_drive_notification, 
                    send_application_status_email,
                    run_task)


admin_bp = Blueprint("admin", __name__)

def safe_cache_clear():
    try:
        cache.clear()
    except Exception as error:
        print("CACHE CLEAR ERROR:", error)

def admin_required():              
    claims = get_jwt()             
    return claims.get("role") == "admin"


@admin_bp.route("/admin/dashboard",methods=["GET"])
@jwt_required()                    
@cache.cached(timeout=60)
def admin_dashboard():

    if not admin_required():
        return jsonify({
            "message": "Unauthorized"
        }), 403

    today = date.today()

    total_students = User.query.filter_by(role="student").count()
    active_students = User.query.filter_by(role="student",is_active=True).count()
    blocked_students = User.query.filter_by(role="student",is_active=False).count()

    total_companies = User.query.filter_by(role="company").count()
    active_companies = Company.query.join(User).filter(Company.approval_status == "Approved",User.is_active == True).count()
    pending_companies = Company.query.filter_by(approval_status="Pending").count()
    rejected_companies = Company.query.filter_by(approval_status="Rejected").count()
    blocked_companies = User.query.filter_by(role="company",is_active=False).count()

    total_drives = PlacementDrive.query.count()
    active_drives = PlacementDrive.query.filter(
        PlacementDrive.status == "Approved",
        PlacementDrive.deadline >= today
    ).count()

    expired_drives = PlacementDrive.query.filter(PlacementDrive.deadline < today).count()
    pending_drives = PlacementDrive.query.filter_by(status="Pending").count()
    rejected_drives = PlacementDrive.query.filter_by(status="Rejected").count()

    return jsonify({
        "total_students": total_students,
        "active_students": active_students,
        "blocked_students": blocked_students,

        "total_companies": total_companies,
        "active_companies": active_companies,
        "pending_companies": pending_companies,
        "rejected_companies": rejected_companies,
        "blocked_companies": blocked_companies,

        "total_drives": total_drives,
        "active_drives": active_drives,
        "expired_drives": expired_drives,
        "pending_drives": pending_drives,
        "rejected_drives": rejected_drives,
    })


@admin_bp.route("/admin/pending-companies",methods=["GET"])
@jwt_required()
def pending_companies():

    if not admin_required():
        return jsonify({
            "message": "Unauthorized"
        }), 403

    companies = Company.query.filter_by(approval_status="Pending").all()
    result = []

    for company in companies:
        user = User.query.get(company.user_id)

        if not user:
            continue

        result.append({
            "id":company.id,
            "username":user.username,
            "email":user.email,
            "company_name":company.company_name,
            "website":company.website,
            "hr_contact":company.hr_contact,
            "approval_status":company.approval_status
        })

    return jsonify(result)


@admin_bp.route("/admin/approve-company/<int:id>",methods=["PUT"])
@jwt_required()
def approve_company(id):

    if not admin_required():
        return jsonify({
            "message": "Unauthorized"
        }), 403

    company = Company.query.get(id)
    if not company:
        return jsonify({
            "message":"Company not found"
        }), 404

    company.approval_status = "Approved"
    db.session.commit()
    safe_cache_clear()

    return jsonify({
        "message":"Company approved successfully"
    })


@admin_bp.route("/admin/reject-company/<int:id>",methods=["PUT"])
@jwt_required()
def reject_company(id):

    if not admin_required():
        return jsonify({
            "message": "Unauthorized"
        }), 403

    company = Company.query.get(id)
    if not company:
        return jsonify({
            "message":"Company not found"
        }), 404

    company.approval_status = "Rejected"
    db.session.commit()
    safe_cache_clear()

    return jsonify({
        "message":"Company rejected successfully"
    })


@admin_bp.route("/admin/approve-drive/<int:id>",methods=["PUT"])
@jwt_required()
def approve_drive(id):

    if not admin_required():
        return jsonify({
            "message": "Unauthorized"
        }), 403

    drive = PlacementDrive.query.get(id)
    if not drive:
        return jsonify({
            "message":"Drive not found"
        }), 404

    drive.status = "Approved"
    drive.approved_at = datetime.utcnow()
    db.session.commit()
    safe_cache_clear()

    company = Company.query.get(drive.company_id)

    if not company:
        return jsonify({
            "message": "Company not found"
        }), 404
        
    run_task(
        send_approved_drive_notification,
        company.company_name,
        drive.job_title,
        drive.description,
        drive.eligibility,
        drive.cgpa_cutoff,
        drive.deadline
    )

    return jsonify({
        "message":"Drive approved successfully"
    })


@admin_bp.route("/admin/students",methods=["GET"])
@jwt_required()
def get_students():

    if not admin_required():
        return jsonify({
            "message": "Unauthorized"
        }), 403

    students = Student.query.all()
    result = []
    for student in students:
        user = User.query.get(student.user_id)

        if not user:
            continue

        result.append({
            "id":student.id,
            "username":user.username,
            "email":user.email,
            "role":user.role,
            "branch":student.branch,
            "cgpa":student.cgpa,
            "is_active":user.is_active,
            "education": student.education,
            "resume":student.resume
        })

    return jsonify(result)


@admin_bp.route("/admin/companies",methods=["GET"])
@jwt_required()
def get_companies():

    if not admin_required():
        return jsonify({
            "message": "Unauthorized"
        }), 403

    companies = Company.query.all()
    result = []

    for company in companies:
        user = User.query.get(company.user_id)

        if not user:
            continue

        result.append({
            "id":company.id,
            "username":user.username if user else "N/A",
            "email":user.email if user else "N/A",
            "role":user.role if user else "company",
            "company_name":company.company_name,
            "website":company.website,
            "hr_contact":company.hr_contact,
            "is_active":user.is_active if user else False,
            "approval_status":company.approval_status
        })

    return jsonify(result)


@admin_bp.route("/admin/drives",methods=["GET"])
@jwt_required()
def get_drives():

    if not admin_required():
        return jsonify({
            "message": "Unauthorized"
        }), 403

    drives = PlacementDrive.query.all()

    result = []
    for drive in drives:
        company = Company.query.get(drive.company_id)

        result.append({
            "id":drive.id,
            "company_name":company.company_name,
            "job_title":drive.job_title,
            "eligibility":drive.eligibility,
            "cgpa_cutoff":drive.cgpa_cutoff,
            "deadline":drive.deadline.strftime("%Y-%m-%d"),
            "status":drive.status
        })

    return jsonify(result)


@admin_bp.route("/admin/applications",methods=["GET"])
@jwt_required()
def get_applications():

    if not admin_required():
        return jsonify({
            "message": "Unauthorized"
        }), 403

    applications = Application.query.all()

    result = []
    for application in applications:

        student = Student.query.get(application.student_id)
        if not student:
            continue

        drive = PlacementDrive.query.get(application.drive_id)
        if not drive:
            continue

        user = User.query.get(student.user_id)

        if not user:
            continue

        result.append({
            "id":application.id,
            "student_name":user.username,
            "student_email":user.email,
            "company_name":drive.company.company_name,
            "job_title":drive.job_title,
            "resume":f"http://127.0.0.1:5000/uploads/{student.resume}"
            if student.resume else "",

            "status":application.status,
            "deadline":drive.deadline.strftime("%Y-%m-%d"),
            "is_expired":drive.deadline < date.today()
        })

    return jsonify(result)


@admin_bp.route("/admin/update-application/<int:id>",methods=["PUT"])
@jwt_required()
def update_application_status(id):

    if not admin_required():
        return jsonify({
            "message": "Unauthorized"
        }), 403

    application = Application.query.get(id)
    if not application:
        return jsonify({
            "message":"Application not found"
        }), 404

    data = request.get_json()

    student = Student.query.get(application.student_id)
    if not student:
        return jsonify({
            "message":"Student not found"
        }), 404

    user = User.query.get(student.user_id)
    if not user.is_active:
        return jsonify({
            "message":"Student account is blocked"
        }), 403

    application.status = data.get("status")
    db.session.commit()

    drive = PlacementDrive.query.get(application.drive_id)
    if not drive:
        return jsonify({
            "message":"Drive not found"
        }), 404 

    company = Company.query.get(drive.company_id) 
    if not company:
        return jsonify({
            "message":"Company not found"
        }), 404


    run_task(
        send_application_status_email,
        user.email,
        user.username,
        company.company_name,
        drive.job_title,
        application.status
    )

    return jsonify({
        "message": "Application status updated"
    })


@admin_bp.route("/admin/reject-drive/<int:id>",methods=["PUT"])
@jwt_required()
def reject_drive(id):

    if not admin_required():
        return jsonify({
            "message": "Unauthorized"
        }), 403

    drive = PlacementDrive.query.get(id)
    if not drive:
        return jsonify({
            "message":"Drive not found"
        }), 404

    drive.status = "Rejected"
    db.session.commit()
    safe_cache_clear()

    return jsonify({
        "message":"Drive rejected successfully"
    })


@admin_bp.route("/admin/toggle-student/<int:id>",methods=["PUT"])
@jwt_required()
def toggle_student(id):

    if not admin_required():
        return jsonify({
            "message": "Unauthorized"
        }), 403

    student = Student.query.get(id)
    if not student:
        return jsonify({
            "message":"Student not found"
        }), 404

    user = User.query.get(student.user_id)
    user.is_active = not user.is_active
    db.session.commit()
    safe_cache_clear()

    return jsonify({
        "message":"Student status updated"
    })


@admin_bp.route("/admin/toggle-company/<int:id>",methods=["PUT"])
@jwt_required()
def toggle_company(id):

    if not admin_required():
        return jsonify({
            "message": "Unauthorized"
        }), 403

    company = Company.query.get(id)
    if not company:
        return jsonify({
            "message":"Company not found"
        }), 404

    user = User.query.get(company.user_id)
    user.is_active = not user.is_active
    db.session.commit()
    safe_cache_clear()

    return jsonify({
        "message":"Company status updated"
    })

