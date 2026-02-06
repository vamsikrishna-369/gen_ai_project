import json
import datetime
from config import AUDIT_LOG_FILE

def write_audit_log(data):
    log_entry = {
        "timestamp": datetime.datetime.utcnow().isoformat(),
        "analysis": data
    }

    try:
        with open(AUDIT_LOG_FILE, "r") as f:
            logs = json.load(f)
    except:
        logs = []

    logs.append(log_entry)

    with open(AUDIT_LOG_FILE, "w") as f:
        json.dump(logs, f, indent=2)
