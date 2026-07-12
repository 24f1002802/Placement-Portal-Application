from flask import (Blueprint,request,jsonify)
from extensions import db
import os
from flask_jwt_extended import (create_access_token)
from werkzeug.utils import secure_filename
from models import (User,Company,Student)
from werkzeug.security import (generate_password_hash,check_password_hash)

auth_bp = Blueprint("auth",__name__)

ALLOWED_EXTENSIONS = {"pdf", "doc", "docx"}

def allowed_file(filename):
    return (
        "." in filename and
        filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS
    )

@auth_bp.route("/register",methods=["POST"])
def register():

    data = request.form
    required_fields = ["username","email","password","role"]

    for field in required_fields:
        if field not in data:
            return jsonify({
                "message":f"{field} is required"
            }), 400

    role = data.get("role", "").strip()

    if role not in ["student", "company"]:
        return jsonify({
            "message": "Please select a valid role."
        }), 400

    existing_user = User.query.filter(
        (User.email == data["email"]) 
        | 
        (User.username == data["username"])).first()

    if existing_user:
        return jsonify({
            "message":"Username or email already exists"
        }), 400

    hashed_password = generate_password_hash(data["password"])

    user = User(
        username=data["username"],
        email=data["email"],
        password=hashed_password,
        role=role
    )

    db.session.add(user)
    db.session.commit()

    if role == "student":
        resume_filename = None

        if "resume" in request.files:
            file = request.files["resume"]
            if file.filename != "":

                if not allowed_file(file.filename):
                    db.session.delete(user)
                    db.session.commit()

                    return jsonify({
                        "message": "Only PDF, DOC and DOCX files are allowed."
                    }), 400
                    
                os.makedirs("uploads",exist_ok=True)
                filename = f"{user.id}_{secure_filename(file.filename)}"

                filepath = os.path.join("uploads",filename)
                file.save(filepath)
                resume_filename = filename

        student = Student(
            user_id=user.id,
            education=data.get("education","N/A"),
            branch=data.get("branch","N/A"),
            cgpa=float(data.get("cgpa", 0.0)),
            resume=resume_filename
        )

        db.session.add(student)

    elif role == "company":
        company = Company(
            user_id=user.id,
            company_name=data.get("company_name",data["username"]),
            hr_contact=data.get("hr_contact","N/A"),
            website=data.get("website","N/A"),
            approval_status="Pending"
        )

        db.session.add(company)
    db.session.commit()

    return jsonify({
        "message":"Registration successful"
    })


@auth_bp.route("/login",methods=["POST"])
def login():
    data = request.get_json()

    if not data:
        return jsonify({
            "message":"Invalid request"
        }), 400
        
    user = User.query.filter_by(email=data["email"]).first()

    if not user:
        return jsonify({
            "message":"Invalid credentials"
        }), 401

    if not check_password_hash(user.password,data["password"]):
        return jsonify({
            "message":"Invalid credentials"
        }), 401

    token = create_access_token(
        identity=str(user.id),
        additional_claims={
            "role":user.role
        }
    )

    return jsonify({
        "access_token":token,
        "role":user.role    
    })

