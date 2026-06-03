SENSITIVE_DIRECTORIES = [
    r"C:\test_monitor\sensitive",
]

ALLOWED_DIRECTORIES = [
    r"C:\test_monitor"
]

# FILE_TYPES_TO_MONITOR = [".jpg", ".jpeg", ".png", ".txt", ".pdf", ".docx", ".xlsx"]     //for specific files monitoring, currently monitoring all types, check /monitor.py for enabling

USB_KEYWORDS = ["E:\\", "F:\\"]  # simple USB detection

MAX_FILES_THRESHOLD = 50  # for anomaly detection