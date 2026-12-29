from app.repositories.holiday_repository import HolidayRepository


class HolidayService:
    def __init__(self, db):
        self.repository = HolidayRepository(db)

    def get_all_holidays(
        self,
        skip=0,
        limit=10,
        country=None,
        year=None
    ):
        holidays, total = self.repository.get_all(
            skip=skip,
            limit=limit,
            country=country,
            year=year
        )

        holiday_list = []

        for holiday in holidays:
            holiday_list.append({
                "holiday_id": holiday.holiday_id,
                "holiday_name": holiday.holiday_name,
                "holiday_date": holiday.holiday_date,
                "country": holiday.country.country_name
            })

        return {
            "total": total,
            "skip": skip,
            "limit": limit,
            "holidays": holiday_list
        }

    def get_holiday_by_id(self, holiday_id: int):
        holiday = self.repository.get_by_id(holiday_id)

        if not holiday:
            return None

        return {
            "holiday_id": holiday.holiday_id,
            "holiday_name": holiday.holiday_name,
            "holiday_date": holiday.holiday_date,
            "country": holiday.country.country_name
        }