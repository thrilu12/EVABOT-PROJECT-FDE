from app.database import SessionLocal
from app.services.employee_service import EmployeeService

with SessionLocal() as db:

    service = EmployeeService(db)

    profile = service.get_employee_profile("EMP002")

    print(profile)