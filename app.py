from flask import Flask, render_template, request, jsonify
import json
import os
from model import predict_result

app = Flask(__name__)

DATA_FILE = "data.json"

def load_data():

    if not os.path.exists(DATA_FILE):
        return []

    try:
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    except:
        return []

def save_data(data):

    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/students", methods=["GET"])
def get_students():

    return jsonify(load_data())

@app.route("/students", methods=["POST"])
def create_student():

    students = load_data()

    student = request.json

    student["result"] = predict_result(
        student["marks"],
        student["attendance"]
    )

    students.append(student)

    save_data(students)

    return jsonify({"message":"Student Added"})

@app.route("/students/<int:index>", methods=["PUT"])
def update_student(index):

    students = load_data()

    if index >= len(students):
        return jsonify({"error":"Student not found"}),404

    updated_student = request.json

    updated_student["result"] = predict_result(
        updated_student["marks"],
        updated_student["attendance"]
    )

    students[index] = updated_student

    save_data(students)

    return jsonify({"message":"Student Updated"})

@app.route("/students/<int:index>", methods=["DELETE"])
def delete_student(index):

    students = load_data()

    if index >= len(students):
        return jsonify({"error":"Student not found"}),404

    students.pop(index)

    save_data(students)

    return jsonify({"message":"Student Deleted"})

if __name__ == "__main__":
    app.run(debug=True)