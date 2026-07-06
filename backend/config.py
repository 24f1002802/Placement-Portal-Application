from dotenv import load_dotenv
import os
from datetime import timedelta

load_dotenv()

class Config:
    
    SECRET_KEY = os.getenv("SECRET_KEY","super-secret-key")
    JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY","jwt-secret-key")
    SQLALCHEMY_DATABASE_URI = ("sqlite:///ppa.db")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JWT_ACCESS_TOKEN_EXPIRES = (timedelta(hours=2))
    REDIS_URL = os.getenv("REDIS_URL","redis://localhost:6379/0")
    DISCORD_WEBHOOK_URL = os.getenv("DISCORD_WEBHOOK_URL")    
    CELERY_BROKER_URL = os.getenv("REDIS_URL","redis://localhost:6379/0")
    CELERY_RESULT_BACKEND = os.getenv("REDIS_URL","redis://localhost:6379/0")
    CACHE_TYPE = "RedisCache"
    CACHE_REDIS_URL = os.getenv("REDIS_URL","redis://localhost:6379/0")
    MAIL_SERVER = "smtp.gmail.com"     
    MAIL_PORT = 587    
    MAIL_USE_TLS = True
    MAIL_USE_SSL = False
    MAIL_USERNAME = os.getenv("MAIL_USERNAME")
    MAIL_PASSWORD = os.getenv("MAIL_PASSWORD")
    MAIL_DEFAULT_SENDER = os.getenv("MAIL_USERNAME")