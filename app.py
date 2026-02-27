from flask import Flask, render_template, request, redirect
import sqlite3
import json
from database import init_db
from matching_engine import calculate_match_score, generate_explanation

app = Flask(__name__)
init_db()

# Home
@app.route("/")
def index():
    return render_template("index.html")

# Student Page
@app.route("/student", methods=["GET", "POST"])
def student():
    if request.method == "POST":
        name = request.form["name"]
        skills = {
            "Python": int(request.form["Python"]),
            "ML": int(request.form["ML"]),
            "SQL": int(request.form["SQL"]),
            "Communication": int(request.form["Communication"])
        }

        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()
        cursor.execute("INSERT INTO students (name, skills) VALUES (?, ?)",
                       (name, json.dumps(skills)))
        conn.commit()
        conn.close()

        return redirect("/results")

    return render_template("student.html")


# Company Page
@app.route("/company", methods=["GET", "POST"])
def company():
    if request.method == "POST":
        title = request.form["title"]
        skill_weights = {
            "Python": int(request.form["Python"]),
            "ML": int(request.form["ML"]),
            "SQL": int(request.form["SQL"]),
            "Communication": int(request.form["Communication"])
        }

        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()
        cursor.execute("INSERT INTO internships (title, skill_weights) VALUES (?, ?)",
                       (title, json.dumps(skill_weights)))
        conn.commit()
        conn.close()

        return redirect("/")

    return render_template("company.html")


# Results Page
@app.route("/results")
def results():
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    cursor.execute("SELECT * FROM internships")
    internships = cursor.fetchall()

    ranked_results = []

    if students and internships:
        internship = internships[-1]  # latest internship
        internship_skills = json.loads(internship[2])

        for student in students:
            student_skills = json.loads(student[2])
            score, explanation_data = calculate_match_score(student_skills, internship_skills)
            explanation = generate_explanation(explanation_data)

            ranked_results.append({
                "name": student[1],
                "score": score,
                "explanation": explanation
            })

        ranked_results.sort(key=lambda x: x["score"], reverse=True)

    conn.close()
    return render_template("results.html", results=ranked_results)


if __name__ == "__main__":
    app.run(debug=True)