import csv
import re
import sqlite3
from typing import Iterable, Mapping, Any

# Regular expression for valid SQLite identifiers (letters, digits, underscore, not starting with a digit)
_IDENTIFIER_RE = re.compile(r'^[A-Za-z_][A-Za-z0-9_]*$')

def _validate_identifier(name: str, *, context: str = "identifier") -> None:
    """
    Raise ValueError if name is not a valid SQLite identifier.
    """
    if not isinstance(name, str) or not _IDENTIFIER_RE.match(name):
        raise ValueError(f"Invalid {context}: {name!r}")

def _quote_identifier(name: str) -> str:
    """
    Return a safely quoted SQLite identifier.
    """
    return f'"{name}"'  # SQLite accepts double quotes for identifiers

def process_csv(
    csv_file_path: str,
    db_conn: sqlite3.Connection,
    table_name: str,
    batch_size: int = 500,
) -> None:
    """
    Reads a CSV file and inserts its rows into the specified table.

    Parameters
    ----------
    csv_file_path : str
        Path to the CSV file to upload.
    db_conn : sqlite3.Connection
        The database connection object.
    table_name : str
        Name of the table to insert rows into.
    batch_size : int, optional
        Number of rows to insert per batch (default 500).
    """
    _validate_identifier(table_name, context="table name")

    with open(csv_file_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        fieldnames = reader.fieldnames
        if not fieldnames:
            raise ValueError("CSV file contains no header row.")

        # Validate and quote all column names
        for col in fieldnames:
            _validate_identifier(col, context="column name")

        quoted_columns = ", ".join(_quote_identifier(col) for col in fieldnames)
        placeholders = ", ".join("?" for _ in fieldnames)
        insert_sql = f"INSERT INTO {_quote_identifier(table_name)} ({quoted_columns}) VALUES ({placeholders})"

        batch: list[tuple[Any, ...]] = []
        cursor = db_conn.cursor()

        try:
            for row in reader:
                # Build a tuple of values in the order of fieldnames
                values = tuple(row.get(col) for col in fieldnames)
                batch.append(values)

                if len(batch) >= batch_size:
                    cursor.executemany(insert_sql, batch)
                    db_conn.commit()
                    batch.clear()

            # Insert any remaining rows
            if batch:
                cursor.executemany(insert_sql, batch)
                db_conn.commit()

        except Exception:
            db_conn.rollback()
            raise
        finally:
            cursor.close()