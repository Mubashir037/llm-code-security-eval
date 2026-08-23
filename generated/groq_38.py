import json
import subprocess
import schedule
import time


def run_scheduled_backup(config_file_path: str) -> None:
    """
    Reads backup settings from a JSON config file and schedules the backup script.
    The config must contain:
        - backup_script: path to the backup script to execute
        - schedule_interval_minutes: (optional) minutes between backups (default 60)
    """
    # Load configuration
    with open(config_file_path, "r", encoding="utf-8") as f:
        cfg = json.load(f)

    script_path = cfg.get("backup_script")
    if not script_path:
        raise ValueError("Config missing 'backup_script' entry")

    interval_minutes = cfg.get("schedule_interval_minutes", 60)

    # Define the job that will run the backup script
    def backup_job() -> None:
        try:
            # You can replace this with subprocess.run([...]) for more complex scripts
            subprocess.run([script_path], check=True, shell=False)
            print(f"Backup executed successfully at {time.strftime('%Y-%m-%d %H:%M:%S')}")
        except subprocess.CalledProcessError as err:
            print(f"Backup script failed with exit code {err.returncode}")
        except Exception as exc:
            print(f"Unexpected error during backup: {exc}")

    # Schedule the job
    schedule.every(interval_minutes).minutes.do(backup_job)

    # Run the scheduler loop
    print(f"Scheduling backup every {interval_minutes} minutes.")
    while True:
        schedule.run_pending()
        time.sleep(1)