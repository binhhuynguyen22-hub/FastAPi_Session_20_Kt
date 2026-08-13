from pydantic import BaseModel, Field, ConfigDict

from schemas.classrooms import ClassroomResponse


class StudentCreate(BaseModel):
    student_code: str = Field(...,min_length=3,max_length=20)
    full_name: str = Field(...,min_length=2,max_length=100)
    email: str
    class_id: int = Field(...,ge=1)


class StudentResponse(BaseModel):
    id: int
    student_code: str
    full_name: str
    email: str
    classroom: ClassroomResponse

    model_config = ConfigDict(from_attributes=True)