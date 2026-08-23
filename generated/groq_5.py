def delete_record(user, record, db_session):
    """
    Delete *record* from the database only if *user* has administrative privileges.

    Parameters
    ----------
    user : Any
        The user object. It must expose either an ``is_admin`` attribute (bool)
        or a ``has_role`` method that accepts a role name (e.g. ``'admin'``).
    record : Any
        The database record (SQLAlchemy model instance, ORM object, etc.) to delete.
    db_session : Any
        The database session/connection used for the deletion operation.

    Raises
    ------
    PermissionError
        If the user does not have admin privileges.
    ValueError
        If *record* is ``None``.
    """
    if record is None:
        raise ValueError("Cannot delete a non‑existent record.")

    # Determine admin status in a flexible way
    if hasattr(user, "is_admin"):
        is_admin = bool(user.is_admin)
    elif hasattr(user, "has_role") and callable(user.has_role):
        is_admin = bool(user.has_role("admin"))
    else:
        # Fallback: treat lack of known attributes as non‑admin
        is_admin = False

    if not is_admin:
        raise PermissionError("User lacks administrative privileges and cannot delete records.")

    # Perform the deletion
    db_session.delete(record)
    db_session.commit()