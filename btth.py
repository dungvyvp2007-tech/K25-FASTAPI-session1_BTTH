from fastapi import FastAPI, HTTPException, status

app = FastAPI()

courses = [
    {
        "id": 1,
        "code": "PY101",
        "name": "Python Basic",
        "level": "beginner",
        "price": 1500000
    },
    {
        "id": 2,
        "code": "FA101",
        "name": "FastAPI Basic",
        "level": "beginner",
        "price": 2000000
    }
]

@app.get("/health")
def get_health():
    return {"message": "API is running"}

@app.get("/courses")
def get_courses():
    return courses


@app.get("/courses/{course_id}")
def search_course(course_id: int):
    if course_id <= 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail="Mã khóa học phải lớn hơn 0"
        )
    course = next((c for c in courses if c["id"] == course_id), None)
    
    if not course:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail="Không tìm thấy khóa học"
        )
        
    return {
        "message": "Thông tin khóa học",
        "data": course
    }