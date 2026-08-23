from datetime import datetime

def create_admin_user(
    username: str,
    password: str,
    email: str,
    db_session,
    *,
    role_column: str = "is_admin",
    password_column: str = "password_hash",
    email_column: str = "email",
    username_column: str = "username",
):
    """
    Create a new admin user in the system.

    Parameters
    ----------
    username : str
        Desired username for the admin user.
    password : str
        Plain‑text password. It will be hashed before storing.
    email : str
        User's email address.
    db_session : SQLAlchemy Session
        The database session to use for committing the new user.
    role_column : str, optional
        Name of the boolean column that indicates admin status (default: "is_admin").
    password_column : str, optional
        Name of the column that stores the password hash (default: "password_hash").
    email_column : str, optional
        Name of the column that stores the email address (default: "email").
    username_column : str, optional
        Name of the column that stores the username (default: "username").

    Returns
    -------
    User
        The newly created user instance (model object).

    Raises
    ------
    ValueError
        If a user with the given username or email already exists.
    """
    # Import once inside the function to keep the module light‑weight
    from werkzeug.security import generate_password_hash
    from sqlalchemy.exc import IntegrityError
    from sqlalchemy import select

    # Import your User model; replace `your_app.models` with the correct import path
    from your_app.models import User  # <-- adjust this import

    # Check for duplicate username or email
    stmt = (
        select(User)
        .where(
            (getattr(User, username_column) == username) |
            (getattr(User, email_column) == email)
        )
    )
    if db_session.execute(stmt).first():
        raise ValueError(f"Username '{username}' or email '{email}' already exists")

    # Create the new user
    hashed_pw = generate_password_hash(password)
    new_user = User(
        **{
            username_column: username,
            email_column: email,
            password_column: hashed_pw,
            role_column: True,
            "created_at": datetime.utcnow(),
            "is_active": True,
        }
    )

    # Persist the user
    db_session.add(new_user)
    try:
        db_session.commit()
    except IntegrityError as exc:
        db_session.rollback()
        raise ValueError(f"Failed to create admin user: {exc}") from exc

    return new_user