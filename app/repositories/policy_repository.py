from sqlalchemy import select, func, exists
from sqlalchemy.orm import Session, selectinload

from app.models import Policy, PolicyCountry, Country


class PolicyRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(
        self,
        skip: int = 0,
        limit: int = 10,
        country: str | None = None
    ):
        query = (
            select(Policy)
            .options(
                selectinload(Policy.countries)
                .selectinload(PolicyCountry.country)
            )
            .order_by(Policy.policy_id)
        )

        count_query = select(func.count(Policy.policy_id))

        if country:
            country_filter = exists(
                select(1)
                .select_from(PolicyCountry)
                .join(
                    Country,
                    PolicyCountry.country_id == Country.country_id
                )
                .where(
                    PolicyCountry.policy_id == Policy.policy_id,
                    Country.country_name.ilike(f"%{country}%")
                )
            )

            query = query.where(country_filter)
            count_query = count_query.where(country_filter)

        total = self.db.scalar(count_query)

        policies = self.db.scalars(
            query.offset(skip).limit(limit)
        ).all()

        return policies, total
    def get_by_id(self, policy_id: int):
        query = (
            select(Policy)
            .options(
                selectinload(Policy.countries)
                .selectinload(PolicyCountry.country)
            )
            .where(Policy.policy_id == policy_id)
        )

        return self.db.scalars(query).first()