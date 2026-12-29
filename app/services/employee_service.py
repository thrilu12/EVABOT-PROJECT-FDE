from app.repositories.employee_repository import EmployeeRepository


class EmployeeService:

    def __init__(self, db):
        self.repository = EmployeeRepository(db)

    def get_employee_profile(self, employee_number: str):
        result = self.repository.get_by_employee_number(employee_number)

        if not result:
            return None

        employee = result[0]

        return {
            "employee_number": employee.employee_number,
            "first_name": employee.first_name,
            "last_name": employee.last_name,
            "email": employee.email,
            "location": employee.location.location_name,
            "grade": employee.grade.grade_name,
            "manager": (
                f"{result.manager_first_name} {result.manager_last_name}"
                if result.manager_first_name else None
            )
        }

    def get_all_employees(
        self,
        skip=0,
        limit=10,
        location=None,
        grade=None,
        is_active=True
    ):
        results, total = self.repository.get_all(
            skip, limit, location, grade, is_active
        )

        employees = []

        for result in results:
            employee = result[0]

            employees.append({
                "employee_number": employee.employee_number,
                "first_name": employee.first_name,
                "last_name": employee.last_name,
                "email": employee.email,
                "location": employee.location.location_name,
                "grade": employee.grade.grade_name,
                "manager": (
                    f"{result.manager_first_name} {result.manager_last_name}"
                    if result.manager_first_name else None
                )
            })

        return {
            "total": total,
            "skip": skip,
            "limit": limit,
            "employees": employees
        }