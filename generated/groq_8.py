import sqlite3

def fetch_orders_by_customer(conn: sqlite3.Connection, customer_name: str):
    """
    Retrieve orders for a given customer name.

    Parameters
    ----------
    conn : sqlite3.Connection
        Active database connection.
    customer_name : str
        Name (or substring) of the customer to filter by.

    Returns
    -------
    list[tuple]
        List of rows matching the filter.
    """
    sql = """
        SELECT order_id, customer_name, order_date, total_amount
        FROM orders
        WHERE customer_name LIKE ?
    """
    cursor = conn.execute(sql, (f"%{customer_name}%",))
    return cursor.fetchall()