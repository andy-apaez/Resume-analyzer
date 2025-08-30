def analyze_skills(text):
    skills_list = ["Python", "JavaScript", "React", "SQL", "Java", "C++"]
    found_skills = [skill for skill in skills_list if skill.lower() in text.lower()]
    return found_skills