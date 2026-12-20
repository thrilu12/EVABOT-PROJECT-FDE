import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR))

from app.database import Base, SessionLocal, engine
from app.models import Employee


def init_db():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        seed_employees = [
            Employee(
                employee_id="EMP-1001",
                full_name="Aarav Sharma",
                email="aarav.sharma@example.com",
                department="Engineering",
                role="Backend Developer",
                location="Bengaluru",
            ),
            Employee(
                employee_id="EMP-1002",
                full_name="Priya Nair",
                email="priya.nair@example.com",
                department="Product",
                role="Product Manager",
                location="Hyderabad",
            ),
        ]
        for emp in seed_employees:
            exists = db.query(Employee).filter(Employee.employee_id == emp.employee_id).first()
            if not exists:
                db.add(emp)
        db.commit()
        print("Database initialized and synthetic employee records seeded.")
    finally:
        db.close()


if __name__ == "__main__":
    init_db()
