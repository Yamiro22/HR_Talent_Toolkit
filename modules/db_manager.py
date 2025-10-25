import sqlite3
import os

DB_PATH = "data/candidates.db"

def init_db():
    """Create database and candidate table if they don't exist."""
    os.makedirs("data", exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS candidates (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT,
        job_title TEXT,
        skills TEXT,
        experience_years REAL,
        location TEXT
    )
    """)
    conn.commit()
    conn.close()

def add_candidate(name, email, job_title, skills, experience_years, location):
    """Insert a new candidate profile."""
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO candidates (name, email, job_title, skills, experience_years, location)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (name, email, job_title, skills, experience_years, location))
    conn.commit()
    conn.close()

def get_all_candidates():
    """Return all candidates as list[dict]."""
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("""
        SELECT id, name, email, job_title, skills, experience_years, location
        FROM candidates
        ORDER BY id DESC
    """)
    rows = cur.fetchall()
    conn.close()

    results = []
    for row in rows:
        results.append({
            "id": row[0],
            "name": row[1],
            "email": row[2],
            "job_title": row[3],
            "skills": row[4],
            "experience_years": row[5],
            "location": row[6],
        })
    return results

def search_candidates(keyword="", location_filter=""):
    """
    Basic filtering:
    - keyword is searched in skills OR job_title
    - location_filter matches location
    """
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    query = """
        SELECT id, name, email, job_title, skills, experience_years, location
        FROM candidates
        WHERE 1=1
    """
    params = []

    if keyword:
        query += " AND (LOWER(skills) LIKE ? OR LOWER(job_title) LIKE ?)"
        kw_like = f"%{keyword.lower()}%"
        params += [kw_like, kw_like]

    if location_filter:
        query += " AND LOWER(location) LIKE ?"
        params.append(f"%{location_filter.lower()}%")

    query += " ORDER BY id DESC"

    cur.execute(query, params)
    rows = cur.fetchall()
    conn.close()

    return [
        {
            "id": row[0],
            "name": row[1],
            "email": row[2],
            "job_title": row[3],
            "skills": row[4],
            "experience_years": row[5],
            "location": row[6],
        }
        for row in rows
    ]

def delete_candidate(candidate_id: int):
    """Delete a candidate by row id."""
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("DELETE FROM candidates WHERE id = ?", (candidate_id,))
    conn.commit()
    conn.close()
