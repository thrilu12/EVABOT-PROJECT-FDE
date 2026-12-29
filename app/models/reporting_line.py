
from datetime import date

from sqlalchemy import (
    Date,
    ForeignKey,
    Integer,
    CheckConstraint,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class ReportingLine(Base):
    __tablename__ = "reporting_lines"

    __table_args__ = (
        CheckConstraint(
            "employee_id != manager_id",
            name="ck_reporting_lines_no_self_reporting",
        ),
        CheckConstraint(
            "effective_to IS NULL OR effective_to >= effective_from",
            name="ck_reporting_lines_valid_dates",
        ),
        {"schema": "hr"},
    )

    reporting_line_id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True,
    )

    employee_id: Mapped[int] = mapped_column(
        ForeignKey("hr.employees.employee_id"),
        nullable=False,
    )

    manager_id: Mapped[int] = mapped_column(
        ForeignKey("hr.employees.employee_id"),
        nullable=False,
    )

    effective_from: Mapped[date] = mapped_column(
        Date,
        nullable=False,
    )

    effective_to: Mapped[date | None] = mapped_column(Date)

    employee = relationship(
        "Employee",
        foreign_keys=[employee_id],
        back_populates="reporting_line",
    )

    manager = relationship(
        "Employee",
        foreign_keys=[manager_id],
        back_populates="direct_reports",
    )
