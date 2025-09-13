from flask import Flask, request, jsonify
from flask_migrate import Migrate
from pydantic import ValidationError
from app.config import Config
from app.database import db
from app.models import Student
from app.schemas import StudentSchema, UpdateStudentSchema


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    

    # ---------------- Healthcheck ----------------
    @app.route("/healthcheck", methods=["GET"])
    def healthcheck():
        return jsonify({"status": "ok"}), 200

    # ---------------- CRUD Routes ----------------

    # Create student
    @app.route("/api/v1/students", methods=["POST"])
    def add_student():
        try:
            data = StudentSchema(**request.json)
        except ValidationError as e:
            return jsonify({"error": e.errors()}), 400

        new_student = Student(name=data.name, age=data.age, email=data.email)
        db.session.add(new_student)
        db.session.commit()

        return jsonify(new_student.to_dict()), 201

    # Get all students
    @app.route("/api/v1/students", methods=["GET"])
    def get_students():
        students = Student.query.all()
        return jsonify([s.to_dict() for s in students]), 200

    # Get student by ID
    @app.route("/api/v1/students/<int:student_id>", methods=["GET"])
    def get_student(student_id):
        student = Student.query.get(student_id)
        if not student:
            return jsonify({"error": "Student not found"}), 404
        return jsonify(student.to_dict()), 200

    # Update student
    @app.route("/api/v1/students/<int:student_id>", methods=["PUT"])
    def update_student(student_id):
        student = Student.query.get(student_id)
        if not student:
            return jsonify({"error": "Student not found"}), 404

        try:
            data = UpdateStudentSchema(**request.json)
        except ValidationError as e:
            return jsonify({"error": e.errors()}), 400

        if data.name is not None:
            student.name = data.name
        if data.age is not None:
            student.age = data.age
        if data.email is not None:
            student.email = data.email

        db.session.commit()
        return jsonify(student.to_dict()), 200

    # Delete student
    @app.route("/api/v1/students/<int:student_id>", methods=["DELETE"])
    def delete_student(student_id):
        student = Student.query.get(student_id)
        if not student:
            return jsonify({"error": "Student not found"}), 404

        db.session.delete(student)
        db.session.commit()
        return jsonify({"message": "Student deleted successfully"}), 200

    return app

# migrate = Migrate(app, db) 

app = create_app()
db.init_app(app)
migrate = Migrate(app, db)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
