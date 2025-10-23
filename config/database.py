from .settings import Config

# SQL запросы для создания таблиц
CREATE_TABLES_SQL = {
    "students": """
        CREATE TABLE IF NOT EXISTS students (
            id SERIAL PRIMARY KEY,
            full_name VARCHAR(255) NOT NULL,
            student_id VARCHAR(50) UNIQUE NOT NULL,
            group_name VARCHAR(50),
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """,
    "supervisors": """
        CREATE TABLE IF NOT EXISTS supervisors (
            id SERIAL PRIMARY KEY,
            full_name VARCHAR(255) NOT NULL,
            position VARCHAR(255),
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """,
    "commission_members": """
        CREATE TABLE IF NOT EXISTS commission_members (
            id SERIAL PRIMARY KEY,
            full_name VARCHAR(255) NOT NULL,
            position VARCHAR(255),
            role VARCHAR(100),
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """,
    "vkr_works": """
        CREATE TABLE IF NOT EXISTS vkr_works (
            id SERIAL PRIMARY KEY,
            title TEXT NOT NULL,
            student_id INTEGER REFERENCES students(id),
            supervisor_id INTEGER REFERENCES supervisors(id),
            department VARCHAR(255),
            specialty_code VARCHAR(50),
            education_level VARCHAR(100),
            year INTEGER,
            status VARCHAR(100),
            submission_date DATE,
            defense_date DATE,
            work_url TEXT,
            explanatory_note_url TEXT,
            review_url TEXT,
            supervisor_review_url TEXT,
            presentation_url TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """,
    "work_commission": """
        CREATE TABLE IF NOT EXISTS work_commission (
            id SERIAL PRIMARY KEY,
            work_id INTEGER REFERENCES vkr_works(id),
            commission_member_id INTEGER REFERENCES commission_members(id),
            role VARCHAR(100),
            UNIQUE(work_id, commission_member_id)
        )
    """,
    "work_files": """
        CREATE TABLE IF NOT EXISTS work_files (
            id SERIAL PRIMARY KEY,
            work_id INTEGER REFERENCES vkr_works(id),
            file_type VARCHAR(100),
            file_url TEXT NOT NULL,
            file_name VARCHAR(255),
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """
}