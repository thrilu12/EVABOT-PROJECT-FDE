from app.database import SessionLocal
from app.repositories.employee_repository import EmployeeRepository

with SessionLocal() as db:

    repository = EmployeeRepository(db)

    result = repository.get_by_employee_number("EMP001")

    if result:
        employee = result[0]

        print("Employee:", employee.first_name, employee.last_name)
        print("Email:", employee.email)
        print(
            "Manager:",
            result.manager_first_name,
            result.manager_last_name
        )
    else:
        print("Employee not found")