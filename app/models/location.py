from sqlalchemy import Integer, String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class Location(Base):
    __tablename__ = "locations"
    __table_args__ = {"schema": "hr"}

    location_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    location_name: Mapped[str] = mapped_column(String(100), nullable=False)
    country_id: Mapped[int] = mapped_column(
        ForeignKey("hr.countries.country_id"),
        nullable=False
    )

    country = relationship("Country", back_populates="locations")
    employees = relationship("Employee", back_populates="location")