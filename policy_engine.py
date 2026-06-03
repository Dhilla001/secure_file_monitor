import config

def is_sensitive(file_path):
    return any(file_path.startswith(dir) for dir in config.SENSITIVE_DIRECTORIES)

def is_allowed_destination(dest_path):
    return any(dest_path.startswith(dir) for dir in config.ALLOWED_DIRECTORIES)

def is_usb_transfer(dest_path):
    return any(dest_path.startswith(k) for k in config.USB_KEYWORDS)

def calculate_risk(event_type, src, dest):
    risk = 0
    reasons = []

    if is_sensitive(src):
        risk += 40
        reasons.append("Sensitive File")

    if dest and is_usb_transfer(dest):
        risk += 30
        reasons.append("USB Transfer")

    if dest and not is_allowed_destination(dest):
        risk += 20
        reasons.append("Unknown Destination")

    if event_type == "deleted":
        risk += 10
        reasons.append("File Deletion")

    return risk, reasons