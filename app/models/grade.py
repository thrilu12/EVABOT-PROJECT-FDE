from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class Grade(Base):
    __tablename__ = "grades"
    __table_args__ = {"schema": "hr"}

    grade_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    grade_name: Mapped[str] = mapped_column(String(50), nullable=False, unique=True)

    employees = relationship("Employee", back_populates="grade")  