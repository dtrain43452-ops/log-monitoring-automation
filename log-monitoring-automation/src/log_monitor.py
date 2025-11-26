"""
log_monitor.py
Automated Log File Monitoring and Alert System
Author: YOUR NAME
Purpose: Scans a log file for suspicious activity (failed logins)
         and triggers an alert when thresholds are exceeded.
"""

import time
import json
import logging
import argparse
import re
import os

# -------------------------------------------------------------
# Load Configuration File
# -------------------------------------------------------------
def load_config(config_path):
    """
    Loads settings from a JSON configuration file.

    Args:
        config_path (str): Path to configuration file.

    Returns:
        dict: Configuration settings.
    """
    try:
        with open(config_path, "r") as config_file:
            return json.load(config_file)
    except FileNotFoundError:
        logging.error(f"Configuration file not found: {config_path}")
        exit(1)
    except json.JSONDecodeError:
        logging.error("Configuration file is not valid JSON.")
        exit(1)

# -------------------------------------------------------------
# Monitor Log File
# -------------------------------------------------------------
def monitor_log(log_path, pattern, alert_threshold):
    """
    Monitors a log file for suspicious activity.

    Args:
        log_path (str): File path of the log file to monitor.
        pattern (str): Text to search for in log lines.
        alert_threshold (int): Number of matches required to alert.

    Returns:
        None
    """
    failed_count = 0

    logging.info(f"Monitoring started on: {log_path}")
    logging.info(f"Looking for pattern: '{pattern}'")

    try:
        with open(log_path, "r") as file:
            # Move the pointer to the end of the file
            file.seek(0, os.SEEK_END)

            while True:
                line = file.readline()

                # No new line; wait for new log entries
                if not line:
                    time.sleep(1)
                    continue

                # Check for the pattern (e.g., Failed password)
                if re.search(pattern, line):
                    failed_count += 1
                    logging.info(f"Pattern detected ({failed_count}): {line.strip()}")

                # If threshold reached → alert
                if failed_count >= alert_threshold:
                    print("\n[ALERT] Suspicious activity detected!")
                    print(f"[COUNT] {failed_count} matches for pattern: {pattern}\n")

                    # Reset count after alert triggers
                    failed_count = 0

    except FileNotFoundError:
        logging.error(f"Log file not found: {log_path}")
        exit(1)
    except PermissionError:
        logging.error(f"No permission to read log file: {log_path}")
        exit(1)

# -------------------------------------------------------------
# Main Program Entry Point
# -------------------------------------------------------------
def main():
    parser = argparse.ArgumentParser(description="Log Monitoring Tool")
    parser.add_argument(
        "--config",
        type=str,
        default="src/config.json",
        help="Path to configuration file"
    )
    args = parser.parse_args()

    # Load configuration settings
    config = load_config(args.config)

    log_path = config["log_path"]
    pattern = config["failed_login_pattern"]
    alert_threshold = config["alert_threshold"]

    # Start monitoring
    monitor_log(log_path, pattern, alert_threshold)


if __name__ == "__main__":
    # Configure the logging system
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )

    main()
