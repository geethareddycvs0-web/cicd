from flask import Blueprint, jsonify
import platform
import datetime
import datetime as dt

main = Blueprint("main", __name__)


@main.route("/")
def home():
    return jsonify(
        {
            "message": "Welcome to Geetha's DevOps CI/CD Demo App 🚀",
            "status": "running",
            "version": "1.0.0",
        }
    )


@main.route("/health")
def health():
    return jsonify(
        {
            "status": "healthy",
            "timestamp": datetime.datetime.now(dt.timezone.utc).isoformat().replace("+00:00", "Z"),
            "python_version": platform.python_version(),
            "platform": platform.system(),
        }
    )


@main.route("/api/info")
def info():
    return jsonify(
        {
            "app": "devops-cicd-demo",
            "author": "Geetha Chinthamreddy",
            "description": "A Python Flask app with full CI/CD pipeline using GitHub Actions and Docker",
            "tech_stack": ["Python", "Flask", "Docker", "GitHub Actions"],
            "devops_skills": ["CI/CD", "Containerization", "Automated Testing", "Image Registry"],
        }
    )
