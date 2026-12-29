import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import create_engine, text

load_dotenv(Path(__file__).resolve().parent.parent / ".env")

engine = create_engine(os.getenv("DATABASE_URL"))

with engine.begin() as conn:

    conn.execute(text("CREATE SCHEMA IF NOT EXISTS hr"))
    conn.execute(text("CREATE SCHEMA IF NOT EXISTS policy"))
    conn.execute(text("CREATE SCHEMA IF NOT EXISTS calendar"))

    conn.execute(text("""
        CREATE TABLE IF NOT EXISTS hr.countries (
            country_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
            country_name VARCHAR(100) NOT NULL UNIQUE,
            country_code CHAR(2) NOT NULL UNIQUE
        )
    """))

    conn.execute(text("""
        CREATE TABLE IF NOT EXISTS hr.locations (
            location_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
            location_name VARCHAR(100) NOT NULL,
            country_id INTEGER NOT NULL REFERENCES hr.countries(country_id)
        )
    """))

    conn.execute(text("""
        CREATE TABLE IF NOT EXISTS hr.grades (
            grade_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
            grade_name VARCHAR(50) NOT NULL UNIQUE
        )
    """))

    conn.execute(text("""
        CREATE TABLE IF NOT EXISTS hr.employees (
            employee_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
            employee_number VARCHAR(20) NOT NULL UNIQUE,
            first_name VARCHAR(100) NOT NULL,
            last_name VARCHAR(100) NOT NULL,
            email VARCHAR(150) NOT NULL UNIQUE,
            location_id INTEGER REFERENCES hr.locations(location_id),
            grade_id INTEGER REFERENCES hr.grades(grade_id),
            hire_date DATE NOT NULL,
            is_active BOOLEAN DEFAULT TRUE
        )
    """))

    conn.execute(text("""
        CREATE TABLE IF NOT EXISTS hr.reporting_lines (
            reporting_line_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
            employee_id INTEGER NOT NULL REFERENCES hr.employees(employee_id),
            manager_id INTEGER NOT NULL REFERENCES hr.employees(employee_id),
            effective_from DATE NOT NULL,
            effective_to DATE,
            CHECK (employee_id <> manager_id),
            CHECK (effective_to IS NULL OR effective_to >= effective_from)
        )
    """))

    conn.execute(text("""
        CREATE TABLE IF NOT EXISTS policy.policies (
            policy_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
            policy_name VARCHAR(150) NOT NULL,
            policy_description TEXT,
            version INTEGER NOT NULL DEFAULT 1,
            effective_from DATE NOT NULL
        )
    """))

    conn.execute(text("""
        CREATE TABLE IF NOT EXISTS policy.policy_countries (
            policy_id INTEGER REFERENCES policy.policies(policy_id),
            country_id INTEGER REFERENCES hr.countries(country_id),
            PRIMARY KEY (policy_id, country_id)
        )
    """))

    conn.execute(text("""
        CREATE TABLE IF NOT EXISTS calendar.holidays (
            holiday_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
            holiday_name VARCHAR(150) NOT NULL,
            holiday_date DATE NOT NULL,
            country_id INTEGER NOT NULL REFERENCES hr.countries(country_id)
        )
    """))

    conn.execute(text("""
        INSERT INTO hr.countries (country_name, country_code)
        VALUES
            ('India', 'IN'),
            ('United States', 'US'),
            ('United Kingdom', 'GB')
        ON CONFLICT DO NOTHING
    """))

    conn.execute(text("""
        INSERT INTO hr.locations (location_name, country_id)
        SELECT 'Bengaluru', country_id FROM hr.countries WHERE country_code = 'IN'
        ON CONFLICT DO NOTHING
    """))

    conn.execute(text("""
        INSERT INTO hr.locations (location_name, country_id)
        SELECT 'New York', country_id FROM hr.countries WHERE country_code = 'US'
        ON CONFLICT DO NOTHING
    """))

    conn.execute(text("""
        INSERT INTO hr.locations (location_name, country_id)
        SELECT 'London', country_id FROM hr.countries WHERE country_code = 'GB'
        ON CONFLICT DO NOTHING
    """))

    conn.execute(text("""
        INSERT INTO hr.grades (grade_name)
        VALUES ('G1'), ('G2'), ('G3')
        ON CONFLICT DO NOTHING
    """))

    conn.execute(text("""
        INSERT INTO hr.employees (
            employee_number, first_name, last_name, email,
            location_id, grade_id, hire_date
        )
        SELECT
            'EMP001', 'Arun', 'Kumar', 'arun@example.com',
            l.location_id, g.grade_id, '2024-01-15'
        FROM hr.locations l
        JOIN hr.countries c ON c.country_id = l.country_id
        JOIN hr.grades g ON g.grade_name = 'G3'
        WHERE c.country_code = 'IN'
          AND l.location_name = 'Bengaluru'
        ON CONFLICT DO NOTHING
    """))

    conn.execute(text("""
        INSERT INTO hr.employees (
            employee_number, first_name, last_name, email,
            location_id, grade_id, hire_date
        )
        SELECT
            'EMP002', 'Priya', 'Sharma', 'priya@example.com',
            l.location_id, g.grade_id, '2025-03-10'
        FROM hr.locations l
        JOIN hr.countries c ON c.country_id = l.country_id
        JOIN hr.grades g ON g.grade_name = 'G2'
        WHERE c.country_code = 'IN'
          AND l.location_name = 'Bengaluru'
        ON CONFLICT DO NOTHING
    """))

    conn.execute(text("""
        INSERT INTO hr.reporting_lines (
            employee_id, manager_id, effective_from
        )
        SELECT e.employee_id, m.employee_id, '2025-03-10'
        FROM hr.employees e
        JOIN hr.employees m ON m.employee_number = 'EMP001'
        WHERE e.employee_number = 'EMP002'
        ON CONFLICT DO NOTHING
    """))

    conn.execute(text("""
        INSERT INTO policy.policies (
            policy_name, policy_description, effective_from
        )
        VALUES (
            'Leave Policy',
            'Annual employee leave guidelines',
            '2026-01-01'
        )
        ON CONFLICT DO NOTHING
    """))

    conn.execute(text("""
        INSERT INTO policy.policy_countries (policy_id, country_id)
        SELECT p.policy_id, c.country_id
        FROM policy.policies p
        CROSS JOIN hr.countries c
        WHERE p.policy_name = 'Leave Policy'
          AND c.country_code = 'IN'
        ON CONFLICT DO NOTHING
    """))

    conn.execute(text("""
        INSERT INTO calendar.holidays (
            holiday_name, holiday_date, country_id
        )
        SELECT 'Republic Day', '2027-01-26', country_id
        FROM hr.countries
        WHERE country_code = 'IN'
        ON CONFLICT DO NOTHING
    """))

    print("Database, tables and sample data created successfully.")

engine.dispose()