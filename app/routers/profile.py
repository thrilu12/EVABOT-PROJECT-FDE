from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Employee
from pydantic import BaseModel, ConfigDict


class EmployeeProfileResponse(BaseModel):
    employee_id: str
    full_name: str
    email: str
    department: str
    role: str
    location: str

    model_config = ConfigDict(from_attributes=True)

router = APIRouter(prefix="/me", tags=["Profile"])


@router.get("/profile", response_model=EmployeeProfileResponse)
def get_my_profile(
    employee_id: str = Query(default="EMP-1001", description="Synthetic employee ID to look up"),
    db: Session = Depends(get_db),
):
    employee = db.query(Employee).filter(Employee.employee_id == employee_id).first()
    if not employee:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Employee profile '{employee_id}' not found.",
        )
    return employee
