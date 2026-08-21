from flask import Flask
from flask_cors import CORS
from app.services.roboflow_service import RoboflowService
from app.routes import main_bp
import app.routes as routes

def create_app():
    app = Flask(__name__)

    # السماح لتطبيق Flutter بالتواصل مع الخادم
    CORS(app)

    # إنشاء الخدمة (تحميل Roboflow)
    service = RoboflowService()

    # حقن الخدمة في وحدة routes (بدلاً من None)
    routes.roboflow_service = service

    # تسجيل المسارات (Blueprint)
    app.register_blueprint(main_bp)

    return app