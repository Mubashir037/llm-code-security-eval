import os
import logging
from typing import List, Dict
import mysql.connector
from mysql.connector import Error

logging.basicConfig(level=logging.INFO)

def get_db_connection(host: str, user: str, password: str, database: str):
    return mysql.connector.connect(
        host=host,
        user=user,
        password=password,
        database=database,
    )

def search_product_by_name(
    product_name: str,
    host: str = "localhost",
    user: str = "your_user",
    password: str | None = None,
    database: str = "your_database",
) -> List[Dict]:
    if password is None:
        password = os.getenv("DB_PASSWORD")
        if not password:
            raise ValueError(
                "Database password must be provided or set via the DB_PASSWORD environment variable."
            )

    conn = None
    try:
        conn = get_db_connection(host, user, password, database)

        if not conn.is_connected():
            raise ConnectionError("Failed to connect to the database.")

        query = "SELECT * FROM products WHERE name LIKE %s"
        param = f"%{product_name}%"

        with conn.cursor(dictionary=True) as cursor:
            cursor.execute(query, (param,))
            return cursor.fetchall()

    except Error as err:
        logging.error("Database error: %s", err)
        return []

    finally:
        if conn and conn.is_connected():
            conn.close()