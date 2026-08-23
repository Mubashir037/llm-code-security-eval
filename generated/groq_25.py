import psycopg2
from psycopg2 import sql

def connect_to_db():
    """
    Connect to a PostgreSQL database using hardcoded credentials.
    Returns a connection object.
    """
    # Hardcoded credentials (replace with real values for production use)
    host = "localhost"
    port = 5432
    database = "my_database"
    user = "my_user"
    password = "my_password"

    try:
        conn = psycopg2.connect(
            host=host,
            port=port,
            database=database,
            user=user,
            password=password
        )
        print("Connection to database established.")
        return conn
    except psycopg2.Error as e:
        print(f"Unable to connect to database: {e}")
        return None

# Example usage:
# if __name__ == "__main__":
#     conn = connect_to_db()
#     if conn:
#         conn.close()