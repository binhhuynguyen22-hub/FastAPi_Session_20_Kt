from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database import get_db
from schemas.students import StudentCreate
from services.students import create_student, get_students


router = APIRouter(prefix="/students")


@router.get("")
def read_students(db: Session = Depends(get_db)):
    students = get_students(db)
    return {
        "statusCode": 200,
        "message": "Lấy danh sách sinh viên thành công!",
        "data": students,
        "error": None,
        "path": "/students"
    }


@router.post("", status_code=status.HTTP_201_CREATED)
def add_student(student_data: StudentCreate,db: Session = Depends(get_db)):
    student, error = create_student(db, student_data)

    if error == "lop khong ton tai":
        raise HTTPException(
            status_code=404,
            detail={
                "statusCode": 404,
                "message": "Không tìm thấy lớp học!",
                "data": None,
                "error": "ERR-CLASS-01",
                "path": "/students"
            }
        )

    if error == "sinh vien da ton tai":
        raise HTTPException(
            status_code=400,
            detail={
                "statusCode": 400,
                "message": "Mã sinh viên đã tồn tại!",
                "data": None,
                "error": "ERR-STUDENT-01",
                "path": "/students"
            }
        )

    return {
        "statusCode": 201,
        "message": "Thêm mới sinh viên thành công!",
        "data": student,
        "error": None,
        "path": "/students"
    }