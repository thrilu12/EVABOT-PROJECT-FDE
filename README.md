EVABOT – Employee Profile & Policy API
A simple HR API built using Python, FastAPI, SQLAlchemy and PostgreSQL.
Features
- Store employee, country, location and grade details.
- Store reporting relationships and return the manager's name.
- View company policies and country holidays.
- Support pagination and filters.
- Use /api/v1 for API versioning.
- Include automated tests and database migrations.
Technology
- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Alembic
- Pytest
Project setup
1. Create and activate a virtual environment:
   python3 -m venv venv
   source venv/bin/activate
2. Install dependencies:
   pip install -r requirements.txt
3. Create a .env file in the project root and add your database connection:
   DATABASE_URL=postgresql+psycopg://<username>:<password>@localhost:5432/evabot_main
   TEST_DATABASE_URL=postgresql+psycopg://<username>:<password>@localhost:5432/evabot_test
4. Initialize the database:
   python migrations/init_db.py
5. Start the API:
   uvicorn app.main:app --reload
API documentation
Open http://127.0.0.1:8000/docs after starting the API.
Method	Endpoint	Purpose
GET	/health	Check API status
GET	/api/v1/employees/me	Get my employee profile
GET	/api/v1/employees	List employees
GET	/api/v1/employees/{employee_number}	Get an employee
GET	/api/v1/policies	List policies
GET	/api/v1/policies/{policy_id}	Get a policy
GET	/api/v1/holidays	List holidays
GET	/api/v1/holidays/{holiday_id}	Get a holiday
The employee profile endpoint expects the X-Employee-Number header. Example:
curl -H 'X-Employee-Number: EMP002' \
  http://127.0.0.1:8000/api/v1/employees/me
Run tests
pytest -v
Use the separate test database configured by TEST_DATABASE_URL.
Database and design documents
- docs/erd.md – database relationship diagram.
- docs/query_performance.md – pagination, indexing and query-performance notes.
- migrations/init_db.py – database initialization script.
- alembic/ – database migration configuration and revisions.
Idempotency and security
The current API uses read-only GET requests. Repeating a GET request does not change database data, so these operations are idempotent. The employee-number header is for this synthetic lab only; a production API should use proper authentication and authorization.