from sqlalchemy import select, func, extract
from sqlalchemy.orm import Session, joinedload

from app.models import Holiday, Country


class HolidayRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(
        self,
        skip: int = 0,
        limit: int = 10,
        country: str | None = None,
        year: int | None = None
    ):
        query = (
            select(Holiday)
            .options(joinedload(Holiday.country))
            .order_by(Holiday.holiday_date)
        )

        count_query = select(func.count(Holiday.holiday_id))

        if country:
            query = (
                query.join(Holiday.country)
                .where(Country.country_name.ilike(f"%{country}%"))
            )
            count_query = (
                count_query.join(Holiday.country)
                .where(Country.country_name.ilike(f"%{country}%"))
            )

        if year:
            query = query.where(
                extract("year", Holiday.holiday_date) == year
            )
            count_query = count_query.where(
                extract("year", Holiday.holiday_date) == year
            )

        total = self.db.scalar(count_query)

        holidays = self.db.scalars(
            query.offset(skip).limit(limit)
        ).all()

        return holidays, total

    def get_by_id(self, holiday_id: int):
        query = (
            select(Holiday)
            .options(joinedload(Holiday.country))
            .where(Holiday.holiday_id == holiday_id)
        )

        return self.db.scalars(query).first()