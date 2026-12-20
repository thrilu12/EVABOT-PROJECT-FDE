# EvaBot API

A FastAPI backend with SQLite database integration. This is a test project with authentication disabled, so all endpoints are open.

## Setup

**1. Create a virtual environment**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

**2. Install dependencies**

```bash
pip install -r requirements.txt
```

**3. Configure environment variables**

```bash
cp .env.example .env
```

**4. Initialize the database**

```bash
python migrations/init_db.py
```

**5. Start the server**

```bash
uvicorn app.main:app --reload
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Check API health |
| GET | `/me/profile?employee_id=EMP-1001` | Get employee profile |

## API Documentation

Once the server is running:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## Run Tests

```bash
pytest
```

**Note:** Authentication is disabled for testing purposes. Do not use this version in production.