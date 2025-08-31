📄 AI-Powered Resume Analyzer

An AI-powered web application that analyzes resumes, extracts key skills, and provides feedback for improvement. Users can upload PDF/DOCX resumes, and the system uses NLP to detect skills, compare against job descriptions, and generate insights.

---
🚀 Features

* Upload resumes in PDF/DOCX format

* Extract text automatically using PyMuPDF & python-docx

* Detect technical skills (Python, React, SQL, etc.)

* Compare resumes against job descriptions (optional)

* AI-powered suggestions with NLP models

* Frontend built with React

* Backend powered by Flask + SQLAlchemy

---
🏗️ Tech Stack
Backend

* Flask (API + routing)

* SQLAlchemy (database models)

* PyMuPDF & python-docx (resume parsing)

* Sentence-Transformers (semantic similarity for job match scoring)

* Optional: OpenAI GPT API for AI-powered suggestions

Frontend

* React (UI components, results display)

* Vite (or Create React App) for dev setup

* Axios/Fetch API for backend communication

Database

* SQLite (default)

* Can be swapped for PostgreSQL/MySQL
