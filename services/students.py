from sqlalchemy.orm import Session, joinedload

from model.students import Student
from model.classrooms import Classroom


def get_students(db: Session):
    return (
        db.query(Student)
        .options(joinedload(Student.classroom))
        .all()
    )


def create_student(db: Session, student_data):

    classroom = (db.query(Classroom).filter(Classroom.id == student_data.class_id).first())

    if not classroom:
        return None, "lop khong ton tai"

    existing_student = (db.query(Student).filter(Student.student_code == student_data.student_code).first())

    if existing_student:
        return None, "sinh vien da ton tai"

    student = Student(**student_data.model_dump())

    db.add(student)
    db.commit()
    db.refresh(student)

    return student, None