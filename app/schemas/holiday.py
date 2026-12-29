
from datetime import date
from pydantic import BaseModel


class HolidayResponse(BaseModel):
    holiday_id: int
    holiday_name: str
    holiday_date: date
    country: str


class HolidayListResponse(BaseModel):
    total: int
    skip: int
    limit: int
    holidays: list[HolidayResponse]
