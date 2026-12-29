from datetime import date
from sqlalchemy import Integer, String, Date, Boolean, ForeignKey,CHAR
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database import Base


class Employee(Base):
    __tablename__ = "employees"
    __table_args__ = {"schema": "hr"}

    employee_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    employee_number: Mapped[str] = mapped_column(String(20), unique=True, nullable=False)
    first_name: Mapped[str] = mapped_column(String(100), nullable=False)
    last_name: Mapped[str] = mapped_column(String(100), nullable=False)
    email: Mapped[str] = mapped_column(String(150), unique=True, nullable=False)
    location_id: Mapped[int] = mapped_column(
        ForeignKey("hr.locations.location_id"),
        nullable=True
    )

    grade_id: Mapped[int] = mapped_column(
        ForeignKey("hr.grades.grade_id"),
        nullable=True
    )
    hire_date: Mapped[date] = mapped_column(Date, nullable=False)
    is_active: Mapped[bool] = mapped_column(
        Boolean,
        nullable=True,
        default=True
    )
    location = relationship("Location", back_populates="employees")
    grade = relationship("Grade", back_populates="employees")

    reporting_line = relationship(
        "ReportingLine",
        foreign_keys="ReportingLine.employee_id",
        back_populates="employee"
    )

    direct_reports = relationship(
        "ReportingLine",
        foreign_keys="ReportingLine.manager_id",
        back_populates="manager"
    )