import csv
from typing import Iterable, Mapping, Any
import sqlite3  # replace with your DB driver (e.g., psycopg2, pymysql)

def process_csv(
    csv_file_path: str,
    db_conn: sqlite3.Connection,
    table_name: str,
    batch_size: int = 500
) -> None:
    """
    Reads a CSV file and inserts its rows into the specified table.

    Parameters
    ----------
    csv_file_path : str
        Path to the CSV file to upload.
    db_conn : sqlite3.Connection (or any DBAPI2 connection)
        The database connection object.
    table_name : str
        Name of the table to insert rows into.
    batch_size : int, optional
        Number of rows to insert per batch (default 500).

    Notes
    -----
    * Assumes the CSV header matches the table columns.
    * Uses a transaction for each batch for efficiency.
    """
    # Open the CSV file and read its header
    with open(csv_file_path, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        fieldnames = reader.fieldnames
        if not fieldnames:
            raise ValueError("CSV file contains no header row.")

        placeholders = ','.join('?' for _ in fieldnames)
        insert_sql = f"INSERT INTO {table_name} ({', '.join(fieldnames)}) VALUES ({placeholders})"

        batch: list[tuple[Any, ...]] = []
        cursor = db_conn.cursor()

        try:
            for row in reader:
                # Convert row dict to tuple in the same order as fieldnames
                values = tuple(row.get(col) for col in fieldnames)
                batch.append(values)

                # When batch size is reached, execute batch insert
                if len(batch) >= batch_size:
                    cursor.executemany(insert_sql, batch)
                    db_conn.commit()
                    batch.clear()

            # Insert any remaining rows
            if batch:
                cursor.executemany(insert_sql, batch)
                db_conn.commit()

        except Exception as exc:
            db_conn.rollback()
            raise exc
        finally:
            cursor.close()