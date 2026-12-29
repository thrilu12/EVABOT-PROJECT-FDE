from sqlalchemy import select, func
from sqlalchemy.orm import Session, aliased, joinedload

from app.models import Employee, ReportingLine, Location, Grade


class EmployeeRepository:

    def __init__(self, db: Session):
        self.db = db

    def get_by_employee_number(self, employee_number: str):
        Manager = aliased(Employee)

        query = (
            select(
                Employee,
                Manager.first_name.label("manager_first_name"),
                Manager.last_name.label("manager_last_name")
            )
            .options(
                joinedload(Employee.location),
                joinedload(Employee.grade)
            )
            .outerjoin(
                ReportingLine,
                Employee.employee_id == ReportingLine.employee_id
            )
            .outerjoin(
                Manager,
                ReportingLine.manager_id == Manager.employee_id
            )
            .where(Employee.employee_number == employee_number)
            .where(Employee.is_active.is_(True))
        )

        return self.db.execute(query).first()

    def get_all(
        self,
        skip: int = 0,
        limit: int = 10,
        location: str | None = None,
        grade: str | None = None,
        is_active: bool | None = True
    ):
        Manager = aliased(Employee)

        current_reporting = (
            select(
                ReportingLine.employee_id,
                ReportingLine.manager_id
            )
            .where(ReportingLine.effective_to.is_(None))
            .distinct(ReportingLine.employee_id)
            .subquery()
        )

        query = (
            select(
                Employee,
                Manager.first_name.label("manager_first_name"),
                Manager.last_name.label("manager_last_name")
            )
            .options(
                joinedload(Employee.location),
                joinedload(Employee.grade)
            )
            .outerjoin(
                current_reporting,
                Employee.employee_id == current_reporting.c.employee_id
            )
            .outerjoin(
                Manager,
                current_reporting.c.manager_id == Manager.employee_id
            )
            .order_by(Employee.employee_id)
        )

        count_query = select(func.count(Employee.employee_id))

        if is_active is not None:
            query = query.where(Employee.is_active == is_active)
            count_query = count_query.where(Employee.is_active == is_active)

        if location:
            query = query.join(Employee.location).where(
                Location.location_name.ilike(f"%{location}%")
            )
            count_query = count_query.join(Employee.location).where(
                Location.location_name.ilike(f"%{location}%")
            )

        if grade:
            query = query.join(Employee.grade).where(
                Grade.grade_name == grade
            )
            count_query = count_query.join(Employee.grade).where(
                Grade.grade_name == grade
            )

        total = self.db.scalar(count_query)

        results = self.db.execute(
            query.offset(skip).limit(limit)
        ).all()

        return results, total