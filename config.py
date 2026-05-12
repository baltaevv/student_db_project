import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE_PATH = os.path.join(BASE_DIR, "students.db")

DB_CONFIG = {
    'database': DATABASE_PATH,
    'timeout': 10,
}