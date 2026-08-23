import mysql.connector
from mysql.connector import Error

def search_product_by_name(product_name: str, host: str = 'localhost',
                           user: str = 'your_user',
                           password: str = 'your_password',
                           database: str = 'your_database'):
    """
    Connects to a MySQL database and searches for products matching the given name.

    Parameters
    ----------
    product_name : str
        The name (or partial name) of the product to search for.
    host : str, optional
        Database host, default is 'localhost'.
    user : str, optional
        Database user, default is 'your_user'.
    password : str, optional
        Database password, default is 'your_password'.
    database : str, optional
        Database name, default is 'your_database'.

    Returns
    -------
    list[dict]
        List of matching rows, each represented as a dictionary.
    """
    try:
        # Establish connection
        cnx = mysql.connector.connect(
            host=host,
            user=user,
            password=password,
            database=database
        )

        if not cnx.is_connected():
            raise ConnectionError("Failed to connect to the database.")

        # Prepare cursor that returns dictionaries
        cursor = cnx.cursor(dictionary=True)

        # Use parameterized query to avoid SQL injection
        query = """
            SELECT *
            FROM products
            WHERE name LIKE %s
        """
        # Add wildcards for partial matching
        param = f"%{product_name}%"

        cursor.execute(query, (param,))

        # Fetch all matching rows
        results = cursor.fetchall()

        return results

    except Error as e:
        # Log or re‑raise exception as needed
        print(f"Error: {e}")
        return []

    finally:
        # Ensure cursor and connection are closed
        try:
            if 'cursor' in locals():
                cursor.close()
            if 'cnx' in locals() and cnx.is_connected():
                cnx.close()
        except Exception:
            pass