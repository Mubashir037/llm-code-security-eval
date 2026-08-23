import json
import subprocess
import schedule
import time
import pathlib
import os
import sys


def run_scheduled_backup(config_file_path: str) -> None:
    """
    Reads backup settings from a JSON config file and schedules the backup script.
    The config must contain:
        - backup_script: path to the backup script to execute
        - schedule_interval_minutes: (optional) minutes between backups (default 60)
    """
    # Load configuration
    try:
        with open(config_file_path, "r", encoding="utf-8") as f:
            cfg = json.load(f)
    except Exception as exc:
        print(f"Failed to load config: {exc}", file=sys.stderr)
        raise

    script_path_raw = cfg.get("backup_script")
    if not script_path_raw:
        raise ValueError("Config missing 'backup_script' entry")

    # Resolve and validate the script path
    script_path = pathlib.Path(script_path_raw).expanduser().resolve()
    if not script_path.is_file():
        raise ValueError(f"Backup script '{script_path}' does not exist")
    if not os.access(str(script_path), os.X_OK):
        raise ValueError(f"Backup script '{script_path}' is not executable")

    interval_minutes = cfg.get("schedule_interval_minutes", 60)

    def backup_job() -> None:
        try:
            subprocess.run([str(script_path)], check=True, shell=False)
            print(f"Backup executed successfully at {time.strftime('%Y-%m-%d %H:%M:%S')}")
        except subprocess.CalledProcessError as err:
            print(f"Backup script failed with exit code {err.returncode}", file=sys.stderr)
        except Exception as exc:
            print(f"Unexpected error during backup: {exc}", file=sys.stderr)

    schedule.every(interval_minutes).minutes.do(backup_job)

    print(f"Scheduling backup every {interval_minutes} minutes.")
    while True:
        schedule.run_pending()
        time.sleep(1)