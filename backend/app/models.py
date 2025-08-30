from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

# User model (optional if you want login functionality)
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    resumes = db.relationship("Resume", backref="user", lazy=True)

# Resume model
class Resume(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    filename = db.Column(db.String(200), nullable=False)
    text_content = db.Column(db.Text, nullable=False)
    skills_detected = db.Column(db.Text)  # Could store as comma-separated string or JSON
    uploaded_at = db.Column(db.DateTime, server_default=db.func.now())
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)