import datetime

LOG_FILE = "logs/activity.log"

def log_event(message):
    timestamp = datetime.datetime.now()
    log_entry = f"[{timestamp}] {message}\n"

    print(log_entry)  # real-time alert
    with open(LOG_FILE, "a") as f:
        f.write(log_entry)

def alert(message):
    print("\n🚨 ALERT 🚨")
    print(message)