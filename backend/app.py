import os
import shutil                             
from flask import Flask
from flask import send_from_directory
from flask_mail import Message
from config import Config
from extensions import (db, jwt, mail, cache)
from flask_cors import CORS
from werkzeug.security import (generate_password_hash)
from models import User


app = Flask(__name__)                 
app.config.from_object(Config)

frontend_origins = [
    origin.strip()
    for origin in os.getenv("FRONTEND_URL", "http://localhost:5173").split(",")
    if origin.strip()
]

CORS(app,             
    resources={
        r"/api/*": {"origins": frontend_origins}
    },
    supports_credentials=True       
)

db.init_app(app)
jwt.init_app(app)
mail.init_app(app)
cache.init_app(app,
    config={
        "CACHE_TYPE":"RedisCache",                
        "CACHE_REDIS_URL":app.config["REDIS_URL"]
    }
)

from routes.auth_routes import auth_bp
from routes.admin_routes import admin_bp
from routes.company_routes import company_bp
from routes.student_routes import student_bp

app.register_blueprint(auth_bp,url_prefix="/api")
app.register_blueprint(admin_bp,url_prefix="/api")
app.register_blueprint(company_bp,url_prefix="/api")
app.register_blueprint(student_bp,url_prefix="/api")

@app.route("/")
def home():
    return {
        "status": "ok",
        "message": "Placement Portal Application (PPA V2) API is running"
    }, 200

@app.route("/uploads/<path:filename>")
def uploaded_file(filename):
    return send_from_directory("uploads",filename)

database_path = os.path.join(app.instance_path,"ppa.db")

if not os.path.exists(database_path):
    if os.path.exists("uploads"):
        shutil.rmtree("uploads")

    if os.path.exists("exports"):
        shutil.rmtree("exports")

    os.makedirs("uploads",exist_ok=True)
    os.makedirs("exports",exist_ok=True)


with app.app_context():     
    db.create_all()
    admin = User.query.filter_by(role="admin").first()

    if not admin:
        admin = User(username="admin", 
            email="admin@gmail.com",
            password=generate_password_hash("12345"),
            role="admin")
        db.session.add(admin)
        db.session.commit()

if __name__ == "__main__":
    app.run(host="0.0.0.0",port=5000,debug=True)