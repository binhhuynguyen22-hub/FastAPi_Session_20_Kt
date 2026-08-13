from pydantic import BaseModel, ConfigDict


class ClassroomResponse(BaseModel):
    id: int
    class_code: str
    class_name: str

    model_config = ConfigDict(from_attributes=True)