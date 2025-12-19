import mysql.connector
from mysql.connector import Error
import os

class Database:
    def __init__(self, host=None, user=None, password=None, database=None, port=None):
        self._host = host or os.getenv("DB_HOST", "localhost")
        self._user = user or os.getenv("DB_USER", "root")
        self._password = password or os.getenv("DB_PASSWORD", "Ivan1305.")
        self._database = database or os.getenv("DB_NAME", "catering_system")
        self._port = port or int(os.getenv("DB_PORT", "3307"))
        self._conn = None

    def connect(self):
        try:
            self._conn = mysql.connector.connect(
                host=self._host,
                user=self._user,
                password=self._password,
                database=self._database,
                port=self._port
            )
            print("Connected to database successfully")
        except Error as e:
            print(f"Database connection error: {e}")
            self._conn = None

    def disconnect(self):
        if self._conn and self._conn.is_connected():
            self._conn.close()
            self._conn = None
            print("Disconnected from database")

    def execute(self, query, params=None, fetch=False):
        if self._conn is None or not self._conn.is_connected():
            self.connect()
            if self._conn is None:
                return None
        cursor = self._conn.cursor()
        try:
            cursor.execute(query, params or ())
            if fetch:
                return cursor.fetchall()
            else:
                self._conn.commit()
                return cursor.lastrowid
        except Error as e:
            print(f"Query execution error: {e}")
            self._conn.rollback()  
            return None
        finally:
            cursor.close()
