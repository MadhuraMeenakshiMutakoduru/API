#SEND A SIMPLE NOTIFICATION AS CONFORMATION

# notify.py

from datetime import datetime

# ------------------------------------------------
# 1. Simple console notification
# ------------------------------------------------
def notify_console(message):
    print(f"🔔 Notification: {message}")


# ------------------------------------------------
# 2. Log notifications to a file (professional approach)
# ------------------------------------------------
def log_message(message):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    log_entry = f"[{timestamp}] {message}\n"

    # Save inside /data/logs.txt
    with open("data/logs.txt", "a") as log_file:
        log_file.write(log_entry)

    print(f"📝 Logged: {message}")
