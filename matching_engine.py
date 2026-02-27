import json

def calculate_match_score(student_skills, internship_skills):
    total_score = 0
    explanation_data = []

    for skill, weight in internship_skills.items():
        student_level = student_skills.get(skill, 0)
        skill_score = (student_level / 5) * weight
        total_score += skill_score

        explanation_data.append({
            "skill": skill,
            "student_level": student_level,
            "weight": weight,
            "score": round(skill_score, 2)
        })

    return round(total_score, 2), explanation_data


def generate_explanation(explanation_data):
    output = ""

    for item in explanation_data:
        output += f"{item['skill']}: {item['score']} / {item['weight']}<br>"

    output += "<br><b>Improvement Suggestions:</b><br>"

    weak_skills = [item for item in explanation_data if item['student_level'] < 3]

    for skill in weak_skills:
        output += f"- Improve {skill['skill']} skill<br>"

    return output