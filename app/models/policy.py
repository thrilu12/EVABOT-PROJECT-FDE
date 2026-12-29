
from datetime import date

from sqlalchemy import Integer, String, Text, Date, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class Policy(Base):
    __tablename__ = "policies"
    __table_args__ = {"schema": "policy"}

    policy_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    policy_name: Mapped[str] = mapped_column(String(150), nullable=False)
    policy_description: Mapped[str | None] = mapped_column(Text)
    version: Mapped[int] = mapped_column(Integer, nullable=False)
    effective_from: Mapped[date] = mapped_column(Date, nullable=False)

    countries = relationship(
        "PolicyCountry",
        back_populates="policy"
    )


class PolicyCountry(Base):
    __tablename__ = "policy_countries"
    __table_args__ = {"schema": "policy"}

    policy_id: Mapped[int] = mapped_column(
        ForeignKey("policy.policies.policy_id"),
        primary_key=True
    )

    country_id: Mapped[int] = mapped_column(
        ForeignKey("hr.countries.country_id"),
        primary_key=True
    )

    policy = relationship(
        "Policy",
        back_populates="countries"
    )

    country = relationship("Country")
