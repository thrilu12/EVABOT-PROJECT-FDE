
import os
from datetime import date

import pytest
from dotenv import load_dotenv
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.database import Base, get_db
from app.main import app
from app.models import (
    Country,
    Location,
    Grade,
    Employee,
    ReportingLine,
    Policy,
    PolicyCountry,
    Holiday,
)

load_dotenv()

TEST_DATABASE_URL = os.getenv("TEST_DATABASE_URL")
DATABASE_URL = os.getenv("DATABASE_URL")

if not TEST_DATABASE_URL:
    raise RuntimeError("TEST_DATABASE_URL is missing from .env")

if TEST_DATABASE_URL == DATABASE_URL:
    raise RuntimeError("Tests must not use the main application database")

test_engine = create_engine(TEST_DATABASE_URL, pool_pre_ping=True)

TestingSessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=test_engine,
)

@pytest.fixture()
def db_session():

    # Create PostgreSQL schemas required by the models.
    with test_engine.begin() as connection:
        connection.exec_driver_sql("CREATE SCHEMA IF NOT EXISTS hr")
        connection.exec_driver_sql("CREATE SCHEMA IF NOT EXISTS policy")
        connection.exec_driver_sql("CREATE SCHEMA IF NOT EXISTS calendar")

    # Recreate tables in the isolated test database.
    Base.metadata.drop_all(bind=test_engine)
    Base.metadata.create_all(bind=test_engine)

    db = TestingSessionLocal()

    india = Country(country_name="India", country_code="IN")
    usa = Country(country_name="United States", country_code="US")

    db.add_all([india, usa])
    db.flush()

    bengaluru = Location(
        location_name="Bengaluru",
        country_id=india.country_id,
    )
    new_york = Location(
        location_name="New York",
        country_id=usa.country_id,
    )

    grade_g2 = Grade(grade_name="G2")
    grade_g3 = Grade(grade_name="G3")

    db.add_all([bengaluru, new_york, grade_g2, grade_g3])
    db.flush()

    arun = Employee(
        employee_number="EMP001",
        first_name="Arun",
        last_name="Kumar",
        email="arun.test@example.com",
        location_id=bengaluru.location_id,
        grade_id=grade_g3.grade_id,
        hire_date=date(2024, 1, 15),
        is_active=True,
    )

    priya = Employee(
        employee_number="EMP002",
        first_name="Priya",
        last_name="Sharma",
        email="priya.test@example.com",
        location_id=bengaluru.location_id,
        grade_id=grade_g2.grade_id,
        hire_date=date(2025, 3, 10),
        is_active=True,
    )

    inactive = Employee(
        employee_number="EMP003",
        first_name="Rahul",
        last_name="Verma",
        email="rahul.test@example.com",
        location_id=new_york.location_id,
        grade_id=grade_g2.grade_id,
        hire_date=date(2023, 6, 1),
        is_active=False,
    )

    db.add_all([arun, priya, inactive])
    db.flush()

    db.add(
        ReportingLine(
            employee_id=priya.employee_id,
            manager_id=arun.employee_id,
            effective_from=date(2025, 3, 10),
            effective_to=None,
        )
    )

    policy = Policy(
        policy_name="Leave Policy",
        policy_description="Annual employee leave guidelines",
        version=1,
        effective_from=date(2026, 1, 1),
    )

    db.add(policy)
    db.flush()

    db.add(
        PolicyCountry(
            policy_id=policy.policy_id,
            country_id=india.country_id,
        )
    )

    db.add(
        Holiday(
            holiday_name="Republic Day",
            holiday_date=date(2027, 1, 26),
            country_id=india.country_id,
        )
    )

    db.commit()

    try:
        yield db
    finally:
        db.close()
        Base.metadata.drop_all(bind=test_engine)


@pytest.fixture()
def client(db_session):
    def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db

    try:
        with TestClient(app) as test_client:
            yield test_client
    finally:
        app.dependency_overrides.clear()
