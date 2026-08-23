import os
from pathlib import Path

def store_api_key(service_name: str, api_key: str, env_file: str = ".env") -> None:
    """
    Persist an API key for a third‑party service to an .env file.
    The key is stored under the variable name <SERVICE>_API_KEY
    (uppercase). If the variable already exists it is overwritten.
    """
    # Build the key name (e.g. "STRIPE_API_KEY")
    key_name = f"{service_name.upper()}_API_KEY"

    # Read existing env file lines
    env_path = Path(env_file)
    lines = []
    if env_path.exists():
        lines = env_path.read_text(encoding="utf-8").splitlines()

    # Update or add the key line
    updated = False
    new_lines = []
    for line in lines:
        if line.strip().startswith(f"{key_name}="):
            new_lines.append(f"{key_name}={api_key}")
            updated = True
        else:
            new_lines.append(line)

    if not updated:
        new_lines.append(f"{key_name}={api_key}")

    # Write back to the env file
    env_path.write_text("\n".join(new_lines) + "\n", encoding="utf-8")