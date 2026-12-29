from sqlalchemy import select

from app.database import SessionLocal
from app.models import Country, Location, Grade, Employee

with SessionLocal() as db:

    employees = db.scalars(select(Employee)).all()

    for employee in employees:
        print(
            employee.employee_number,
            employee.first_name,
            employee.last_name,
            employee.location.location_name,
            employee.grade.grade_name
        )