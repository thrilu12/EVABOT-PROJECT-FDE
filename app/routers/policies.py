from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.services.policy_service import PolicyService
from app.schemas.policy import PolicyListResponse, PolicyResponse

router = APIRouter(prefix="/policies", tags=["Policies"])


@router.get("", response_model=PolicyListResponse)
def get_all_policies(
    skip: int = 0,
    limit: int = 10,
    country: str | None = None,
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

    service = PolicyService(db)

    return service.get_all_policies(
        skip=skip,
        limit=limit,
        country=country
    )
@router.get("/{policy_id}", response_model=PolicyResponse)
def get_policy_by_id(
    policy_id: int,
    db: Session = Depends(get_db)
):
    service = PolicyService(db)
    policy = service.get_policy_by_id(policy_id)

    if not policy:
        raise HTTPException(
            status_code=404,
            detail="Policy not found"
        )

    return policy