from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.services.holiday_service import HolidayService
from app.schemas.holiday import (
    HolidayListResponse,
    HolidayResponse
)

router = APIRouter(prefix="/holidays", tags=["Holidays"])


@router.get("", response_model=HolidayListResponse)
def get_all_holidays(
    skip: int = 0,
    limit: int = 10,
    country: str | None = None,
    year: int | None = None,
    db: Session = Depends(get_db)
):
    if skip < 0:
        raise HTTPException(
            status_code=400,
            detail="Skip cannot be negative"
        )

    if limit < 1 or limit > 100:
        raise HTTPException(
            status_code=400,
            detail="Limit must be between 1 and 100"
        )

    if year is not None and year < 1:
        raise HTTPException(
            status_code=400,
            detail="Year must be a positive number"
        )

    service = HolidayService(db)

    return service.get_all_holidays(
        skip=skip,
        limit=limit,
        country=country,
        year=year
    )


@router.get("/{holiday_id}", response_model=HolidayResponse)
def get_holiday_by_id(
    holiday_id: int,
    db: Session = Depends(get_db)
):
    service = HolidayService(db)
    holiday = service.get_holiday_by_id(holiday_id)

    if not holiday:
        raise HTTPException(
            status_code=404,
            detail="Holiday not found"
        )

    return holiday