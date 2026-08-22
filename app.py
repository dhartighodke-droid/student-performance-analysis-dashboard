from flask import Flask, render_template, jsonify
import numpy as np

app = Flask(__name__)

marks = np.array([
    [90, 97, 65, 38],
    [67, 78, 89, 54],
    [90, 97, 85, 38],
    [60, 87, 95, 78]
])

subjects = [
    "Subject 1",
    "Subject 2",
    "Subject 3",
    "Subject 4"
]


@app.route("/")
def home():

    total_marks = np.sum(marks, axis=1)
    average_marks = np.mean(marks, axis=1)

    topper = np.argmax(total_marks)
    lowest = np.argmin(total_marks)

    above_90 = np.any(marks > 90, axis=1)
    students_above_90 = np.where(above_90)[0] + 1

    students = []

    for i in range(len(marks)):
        students.append({
            "name": f"Student {i + 1}",
            "marks": marks[i].tolist(),
            "total": int(total_marks[i]),
            "average": round(float(average_marks[i]), 2)
        })

    return render_template(
        "index.html",
        students=students,
        subjects=subjects,
        topper=topper + 1,
        topper_marks=int(total_marks[topper]),
        lowest=lowest + 1,
        lowest_marks=int(total_marks[lowest]),
        above_90=students_above_90.tolist()
    )


if __name__ == "__main__":
    app.run(debug=True)