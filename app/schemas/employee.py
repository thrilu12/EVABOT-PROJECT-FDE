from pydantic import BaseModel


class EmployeeProfileResponse(BaseModel):
    employee_number: str
    first_name: str
    last_name: str
    email: str
    location: str
    grade: str
    manager: str | None


class EmployeeListItem(BaseModel):
    employee_number: str
    first_name: str
    last_name: str
    email: str
    location: str
    grade: str
    manager: str | None


class EmployeeListResponse(BaseModel):
    total: int
    skip: int
    limit: int
    employees: list[EmployeeListItem]