# EVABOT Employee Profile & Policy API
## Entity Relationship Diagram

This ERD represents the synthetic multi-country HR database.


erDiagram
    COUNTRIES ||--o{ LOCATIONS : contains
    COUNTRIES ||--o{ POLICY_COUNTRIES : applies_to
    POLICIES ||--o{ POLICY_COUNTRIES : covers
    COUNTRIES ||--o{ HOLIDAYS : observes
    LOCATIONS ||--o{ EMPLOYEES : employs
    GRADES ||--o{ EMPLOYEES : classifies
    EMPLOYEES ||--o{ REPORTING_LINES : employee
    EMPLOYEES ||--o{ REPORTING_LINES : manager

    COUNTRIES {
        int country_id PK
        varchar country_name
        char country_code
    }

    LOCATIONS {
        int location_id PK
        varchar location_name
        int country_id FK
    }

    GRADES {
        int grade_id PK
        varchar grade_name
    }

    EMPLOYEES {
        int employee_id PK
        varchar employee_number UK
        varchar first_name
        varchar last_name
        varchar email UK
        int location_id FK
        int grade_id FK
        date hire_date
        boolean is_active
    }

    REPORTING_LINES {
        int reporting_line_id PK
        int employee_id FK
        int manager_id FK
        date effective_from
        date effective_to
    }

    POLICIES {
        int policy_id PK
        varchar policy_name
        text policy_description
        int version
        date effective_from
    }

    POLICY_COUNTRIES {
        int policy_id PK, FK
        int country_id PK, FK
    }

    HOLIDAYS {
        int holiday_id PK
        varchar holiday_name
        date holiday_date
        int country_id FK
    }
