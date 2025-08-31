from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Resume(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    filename = db.Column(db.String(200), nullable=False)
    text_content = db.Column(db.Text, nullable=False)
    skills_detected = db.Column(db.Text)  # store as comma-separated string
    uploaded_at = db.Column(db.DateTime, server_default=db.func.now())
