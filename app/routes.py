from fastapi import APIRouter, HTTPException, Query
from typing import List
from app.models import Student
from app.service import get_all_data, get_by_id, filter_data, paginate

router = APIRouter()


@router.get("/data", response_model=List[Student])
def get_data(
    major: str = Query(None),
    city: str = Query(None),
    status: str = Query(None),
    min_gpa: float = Query(None),
    page: int = Query(1),
    size: int = Query(10)
):
    data = filter_data(major, city, status, min_gpa)
    return paginate(data, page, size)


@router.get("/data/{student_id}", response_model=Student)
def get_single(student_id: str):
    record = get_by_id(student_id)
    if not record:
        raise HTTPException(status_code=404, detail="Student not found")
    return record