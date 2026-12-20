import os
import time
from datetime import datetime, timezone

interval = max(1, int(os.getenv("INTERVAL", "5")))
print("Worker started", flush=True)
while True:
    print(datetime.now(timezone.utc).isoformat(timespec="seconds"), "heartbeat", flush=True)
    time.sleep(interval)
