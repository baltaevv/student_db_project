import sqlite3
import os
from config import DB_CONFIG, DATABASE_PATH
from db.queries import *

class Database:
    def __init__(self):
        self.connection = None
        self.cursor = None
    
    def connect(self):
        try:
            os.makedirs(os.path.dirname(DATABASE_PATH), exist_ok=True)
            self.connection = sqlite3.connect(**DB_CONFIG)
            self.connection.row_factory = sqlite3.Row
            self.cursor = self.connection.cursor()
            print(f" Подключено к БД: {DATABASE_PATH}")
            return True
        except Exception as e:
            print(f" Ошибка: {e}")
            return False
    
    def create_tables(self):
        try:
            self.cursor.execute(CREATE_TABLE_STUDENTS)
            self.connection.commit()
            print(" Таблицы созданы")
            return True
        except Exception as e:
            print(f" Ошибка: {e}")
            return False
    
    def execute_query(self, query, params=None):
        try:
            if params:
                self.cursor.execute(query, params)
            else:
                self.cursor.execute(query)
            self.connection.commit()
            return True
        except Exception as e:
            print(f" Ошибка: {e}")
            return False
    
    def fetch_all(self, query, params=None):
        try:
            if params:
                self.cursor.execute(query, params)
            else:
                self.cursor.execute(query)
            return self.cursor.fetchall()
        except Exception as e:
            print(f" Ошибка: {e}")
            return []
    
    def fetch_one(self, query, params=None):
        try:
            if params:
                self.cursor.execute(query, params)
            else:
                self.cursor.execute(query)
            return self.cursor.fetchone()
        except Exception as e:
            print(f" Ошибка: {e}")
            return None