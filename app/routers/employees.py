
from fastapi import APIRouter, Depends, Header, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.services.employee_service import EmployeeService
from app.schemas.employee import (
    EmployeeProfileResponse,
    EmployeeListResponse,
)

router = APIRouter(
    prefix="/employees",
    tags=["Employees"],
)

# Compatibility endpoint required by the Week 2 assessment.
legacy_router = APIRouter(tags=["Employees"])


def fetch_employee_profile(
    employee_number: str,
    db: Session,
):
    service = EmployeeService(db)
    profile = service.get_employee_profile(employee_number)

    if not profile:
        raise HTTPException(
            status_code=404,
            detail="Employee not found",
        )

    return profile


@router.get("/me", response_model=EmployeeProfileResponse)
def get_my_profile(
    employee_number: str = Header(..., alias="X-Employee-Number"),
    db: Session = Depends(get_db),
):
    return fetch_employee_profile(employee_number, db)


@legacy_router.get(
    "/me/profile",
    response_model=EmployeeProfileResponse,
)
def get_legacy_my_profile(
    employee_number: str = Header(..., alias="X-Employee-Number"),
    db: Session = Depends(get_db),
):
    return fetch_employee_profile(employee_number, db)


@router.get("/{employee_number}", response_model=EmployeeProfileResponse)
def get_employee_by_number(
    employee_number: str,
    db: Session = Depends(get_db),
):
    return fetch_employee_profile(employee_number, db)


@router.get("", response_model=EmployeeListResponse)
def get_all_employees(
    skip: int = 0,
    limit: int = 10,
    location: str | None = None,
    grade: str | None = None,
    is_active: bool | None = True,
    db: Session = Depends(get_db),
):
    if skip < 0:
        raise HTTPException(
            status_code=400,
            detail="Skip cannot be negative",
        )

    if limit < 1 or limit > 100:
        raise HTTPException(
            status_code=400,
            detail="Limit must be between 1 and 100",
        )

    service = EmployeeService(db)

    return service.get_all_employees(
        skip, limit, location, grade, is_active
    )
