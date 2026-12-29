
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database import Base
from sqlalchemy import Integer, String, CHAR


class Country(Base):
    __tablename__ = "countries"
    __table_args__ = {"schema": "hr"}

    country_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    country_name: Mapped[str] = mapped_column(String(100), nullable=False, unique=True)
    country_code: Mapped[str] = mapped_column(CHAR(2), nullable=False, unique=True)

    locations = relationship("Location", back_populates="country")