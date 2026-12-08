from app import app
from models import db, Student

with app.app_context():

    # Add sample student
    sample_student = Student(
        full_name="Maria Santos",
        email="maria@example.com"
    )

    db.session.add(sample_student)
    db.session.commit()

    # Display all students
    all_students = Student.query.all()

    for s in all_students:
        print(
            f"{s.id}: "
            f"{s.full_name} "
            f"({s.email})"
        )
