import os
from flask import Blueprint, request, jsonify, current_app
from .resume_parser import extract_text
from .analyzer import analyze_skills
from .models import db, Resume

main_routes = Blueprint('main', __name__)

@main_routes.route('/upload', methods=['POST'])
def upload_resume():
    if 'resume' not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files['resume']
    if file.filename.endswith(('.pdf', '.docx')):
        filepath = os.path.join(current_app.config['UPLOAD_FOLDER'], file.filename)
        file.save(filepath)

        # Extract & analyze
        text = extract_text(filepath)
        skills = analyze_skills(text)

        # Save to DB
        resume = Resume(filename=file.filename, text_content=text, skills_detected=",".join(skills))
        db.session.add(resume)
        db.session.commit()

        os.remove(filepath)  # Clean up
        return jsonify({"skills": skills})

    return jsonify({"error": "Invalid file type"}), 400
