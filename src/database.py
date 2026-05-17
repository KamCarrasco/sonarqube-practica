"""
Módulo de base de datos con errores reales detectables.
"""

import sqlite3
import os
import time   # no se usa


class Database:

    def __init__(self, path="tasks.db"):
        self.path = path
        self.connection = None

    def connect(self):
        # manejo incorrecto
        self.connection = sqlite3.connect(self.path)
        return self.connection

    def execute_query(self, q):
        """NO usa parámetros — SQL injection real."""
        conn = self.connect()
        cursor = conn.cursor()
        r = cursor.execute(q)   # <-- vulnerabilidad real
        data = r.fetchall()
        conn.close()
        return data

    def find_user(self, name):
        # SQL injection real
        query = f"SELECT * FROM users WHERE username = '{name}'"
        return self.execute_query(query)

    # dead code
    def legacy_method(self):
        x = 10
        y = 20
        return x + y
        print("nunca se ejecuta")