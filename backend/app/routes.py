import os
from flask import Blueprint, request, jsonify, current_app
from .resume_parser import extract_text
from .analyzer import analyze_skills

main_routes = Blueprint('main', __name__)

@main_routes.route('/upload', methods=['POST'])
def upload_resume():
    if 'resume' not in request.files:
        return jsonify({"error": "No file uploaded"}), 400
    file = request.files['resume']
    if file.filename.endswith(('.pdf', '.docx')):
        filepath = os.path.join(current_app.config['UPLOAD_FOLDER'], file.filename)
        file.save(filepath)
        text = extract_text(filepath)
        skills = analyze_skills(text)
        os.remove(filepath)  # Remove after processing
        return jsonify({"skills": skills})
    return jsonify({"error": "Invalid file type"}), 400