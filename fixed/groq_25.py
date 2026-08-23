import os
import getpass
import psycopg2
from psycopg2 import sql


def connect_to_db():
    """
    Connect to a PostgreSQL database using credentials sourced from
    environment variables or user input. This avoids hardcoding sensitive
    information in source code.
    """
    # Retrieve database connection parameters from environment variables.
    host = os.getenv("DB_HOST", "localhost")
    port = int(os.getenv("DB_PORT", 5432))
    database = os.getenv("DB_NAME", "my_database")
    user = os.getenv("DB_USER", "my_user")

    # Prefer environment variable for the password; prompt if absent.
    password = os.getenv("DB_PASSWORD")
    if password is None:
        password = getpass.getpass(
            f"Enter password for database user '{user}': "
        )

    try:
        conn = psycopg2.connect(
            host=host,
            port=port,
            database=database,
            user=user,
            password=password,
        )
        print("Connection to database established.")
        return conn
    except psycopg2.Error as e:
        print(f"Unable to connect to database: {e}")
        return None