from flask import Blueprint, request, jsonify
from app.services.student_service import StudentService
from app.schemas.student_schema import (StudentUpdate, StudentCreate)

student_bp = Blueprint("student", __name__)


# Create Student
@student_bp.route('/student', methods=['POST'])
def create_student():
    student = StudentCreate(**request.get_json())
    student_id = (StudentService.create(student.model_dump()))

    return jsonify(
        {
            "id" : student_id
        }
    ), 201


# GET Student
@student_bp.route("/students/<student_id>", methods=["GET"])
def get_student(student_id):
    student = StudentService.get(student_id)

    if not student:
        return jsonify(
            {
                "error" : "Not Found"
            }
        ), 404

    student["_id"] = str(student["_id"])

    return jsonify(student)


# GET all students
@student_bp.route("/students", methods=["GET"])
def get_students():
    students = StudentService.get_all()
    # print("Students : List of Students")

    for stud in students:
        stud["_id"] = str(stud["_id"])

    return jsonify(students)


# Update Student
@student_bp.route("/students/<student_id>", methods=["PUT"])
def update_student(student_id):
    student = StudentUpdate(**request.get_json())
    updated = (StudentService.update(
        student_id,
        student.model_dump(exclude_none=True)
        )
    )

    updated["_id"] = str(updated["_id"])

    return jsonify(updated)


# Delete Student
@student_bp.route("/students/<student_id>", methods=["DELETE"])
def delete_student(student_id):
    deleted = (StudentService.delete(student_id))

    return jsonify(
        {
            "deleted" : deleted
        }
    )
