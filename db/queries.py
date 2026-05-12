CREATE_TABLE_STUDENTS = """
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    first_name TEXT NOT NULL,
    last_name TEXT NOT NULL,
    age INTEGER CHECK(age >= 16 AND age <= 100),
    email TEXT UNIQUE NOT NULL,
    course TEXT DEFAULT 'Python',
    grade REAL DEFAULT 0.0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
"""

INSERT_STUDENT = """
INSERT INTO students (first_name, last_name, age, email, course, grade)
VALUES (?, ?, ?, ?, ?, ?)
"""

SELECT_ALL_STUDENTS = """
SELECT id, first_name, last_name, age, email, course, grade, created_at
FROM students
ORDER BY last_name ASC
"""

SELECT_STUDENT_BY_ID = """
SELECT * FROM students WHERE id = ?
"""

UPDATE_STUDENT = """
UPDATE students 
SET first_name = ?, last_name = ?, age = ?, email = ?, course = ?, grade = ?
WHERE id = ?
"""

DELETE_STUDENT = """
DELETE FROM students WHERE id = ?
"""

SEARCH_STUDENTS = """
SELECT * FROM students 
WHERE first_name LIKE ? OR last_name LIKE ?
ORDER BY last_name
"""