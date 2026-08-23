import sqlite3
from datetime import datetime

def insert_blog_comment(conn: sqlite3.Connection,
                        post_id: int,
                        author_id: int,
                        content: str,
                        created_at: str | None = None) -> int:
    """
    Insert a new comment into the `comments` table.
    
    Parameters:
        conn        : Active SQLite connection
        post_id     : ID of the blog post being commented on
        author_id   : ID of the user making the comment
        content     : Comment text
        created_at  : Optional timestamp string (ISO format). If None, uses current UTC time.
    
    Returns:
        The rowid of the newly inserted comment.
    """
    if created_at is None:
        created_at = datetime.utcnow().isoformat(sep=' ', timespec='seconds')
    
    sql = """
        INSERT INTO comments (post_id, author_id, content, created_at)
        VALUES (?, ?, ?, ?)
    """
    cur = conn.cursor()
    cur.execute(sql, (post_id, author_id, content, created_at))
    conn.commit()
    return cur.lastrowid