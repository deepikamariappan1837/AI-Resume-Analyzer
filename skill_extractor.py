import re

def extract_skills(resume_text):

    skills_list = [
        "Python",
        "SQL",
        "Excel",
        "Power BI",
        "Machine Learning",
        "HTML",
        "CSS",
        "Java",
        "C++",
        "Communication",
        "Data Analysis",
        "JavaScript",
        "Flask",
        "Streamlit",
        "React",
        "Typing"
    ]

    detected_skills = []

    for skill in skills_list:

        pattern = r'(?<!\w)' + re.escape(skill) + r'(?!\w)'

        if re.search(pattern, resume_text, re.IGNORECASE):
            detected_skills.append(skill)

    return detected_skills