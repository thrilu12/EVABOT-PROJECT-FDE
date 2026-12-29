
from datetime import date
from pydantic import BaseModel


class PolicyResponse(BaseModel):
    policy_id: int
    policy_name: str
    policy_description: str | None
    version: int
    effective_from: date
    countries: list[str]


class PolicyListResponse(BaseModel):
    total: int
    skip: int
    limit: int
    policies: list[PolicyResponse]
