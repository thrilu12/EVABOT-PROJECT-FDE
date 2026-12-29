
from datetime import date

from sqlalchemy import Integer, String, Date, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class Holiday(Base):
    __tablename__ = "holidays"
    __table_args__ = {"schema": "calendar"}

    holiday_id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True
    )

    holiday_name: Mapped[str] = mapped_column(String(150), nullable=False)

    holiday_date: Mapped[date] = mapped_column(
        Date,
        nullable=False
    )

    country_id: Mapped[int] = mapped_column(
        ForeignKey("hr.countries.country_id"),
        nullable=False
    )

    country = relationship("Country")
