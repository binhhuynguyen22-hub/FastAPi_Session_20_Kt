from fastapi import FastAPI

from database import Base, engine

from model.classrooms import Classroom
from model.students import Student

from router.students import router as student_router


Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(student_router)