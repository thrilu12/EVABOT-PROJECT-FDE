from sqlalchemy import select
from sqlalchemy.orm import aliased
from app.database import SessionLocal
from app.models import Employee, ReportingLine

Manager = aliased(Employee)

query = (
    select(
        Employee.employee_number,
        Employee.first_name,
        Employee.last_name,
        Manager.first_name.label("manager_first_name"),
        Manager.last_name.label("manager_last_name")
    )
    .join(
        ReportingLine,
        Employee.employee_id == ReportingLine.employee_id
    )
    .join(
        Manager,
        ReportingLine.manager_id == Manager.employee_id
    )
)

with SessionLocal() as db:
    results = db.execute(query).all()

    for row in results:
        print(
            row.employee_number,
            row.first_name,
            row.last_name,
            "Manager:",
            row.manager_first_name,
            row.manager_last_name
        )