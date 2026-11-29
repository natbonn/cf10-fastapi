from enum import StrEnum

from fastapi import  FastAPI

app = FastAPI(title="TeacherApi")

teachers = {
    "123456": {
        "name": "Maria",
        "email": "maria@email.gr",
        "city": "Athens"
    },
    "789123": {
        "name": "George",
        "email": "george@email.gr",
        "city": "Patra"
    },
}

class Role(StrEnum):
    teacher = "teacher"
    employee = "employee"

@app.get("/teachers/count")
def count_teachers():
    return {"count": len(teachers)}

@app.get("/teachers/{city}")
def get_teacher(city: str) -> dict:
    for teacher in teachers:
        if teachers[teacher]["city"] == city:
            return teachers[teacher]
    return {}

@app.get("/teachers")
def list_teachers(
        limit: int = 10,
) -> list[dict]:
    result = list(teachers.values())
    return result[:limit]

@app.get("/users/{role}")
def list_by_role(role: Role) -> dict:
    #TODO: list users by role


    return {"role": role}
