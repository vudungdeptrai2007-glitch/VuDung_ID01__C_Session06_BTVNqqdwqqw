from typing import Optional
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

# Model

class Course(BaseModel):
    code: str = Field(..., min_length=3, max_length=10)
    name: str = Field(..., min_length=3, max_length=100)
    duration: int = Field(..., gt=0)
    fee: float = Field(..., gt=0)

# Database giả
courses = [
    {"id": 1, "code": "PY101", "name": "Python Basic", "duration": 30, "fee": 3000000},
    {"id": 2, "code": "API101", "name": "FastAPI Basic", "duration": 24, "fee": 2500000},
    {"id": 3, "code": "JV101", "name": "Java Basic", "duration": 40, "fee": 4000000}
]

# POST - Thêm khóa họ
@app.post("/courses", status_code=201)
def create_course(course: Course):

    new_id = max(course["id"] for course in courses) + 1

    new_course = {
        "id": new_id,
        **course.model_dump()
    }

    courses.append(new_course)

    return {
        "message": "Thêm khóa học thành công",
        "data": new_course
    }

# GET - Danh sách khóa học

@app.get("/courses")
def get_courses(
    keyword: Optional[str] = None,
    min_fee: Optional[float] = None,
    max_fee: Optional[float] = None
):

    result = courses

    # Tìm theo code hoặc name
    if keyword:
        result = [
            course for course in result
            if keyword.lower() in course["name"].lower()
            or keyword.lower() in course["code"].lower()
        ]

    # Lọc học phí tối thiểu
    if min_fee is not None:
        result = [
            course for course in result
            if course["fee"] >= min_fee
        ]

    # Lọc học phí tối đa
    if max_fee is not None:
        result = [
            course for course in result
            if course["fee"] <= max_fee
        ]

    return {
        "total": len(result),
        "data": result
    }

#get theo id 
@app.get("/courses/{course_id}")
def get_course(course_id: int):

    for course in courses:
        if course["id"] == course_id:
            return course

    raise HTTPException(
        status_code=404,
        detail="Không tìm thấy khóa học"
    )


@app.put("/courses/{course_id}")
def update_course(course_id: int, course: Course):

    for i in range(len(courses)):
        if courses[i]["id"] == course_id:

            courses[i] = {
                "id": course_id,
                **course.model_dump()
            }

            return {
                "message": "Cập nhật thành công",
                "data": courses[i]
            }

    raise HTTPException(
        status_code=404,
        detail="Không tìm thấy khóa học"
    )


#xóa 
@app.delete("/courses/{course_id}")
def delete_course(course_id: int):

    for course in courses:
        if course["id"] == course_id:
            courses.remove(course)

            return {
                "message": "Xóa thành công"
            }

    raise HTTPException(
        status_code=404,
        detail="Không tìm thấy khóa học"
    )