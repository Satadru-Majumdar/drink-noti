import time
import argparse
from plyer import notification

def send_alert():
    notification.notify(
        title="Drink Water!",
        message="you've been at the screen too long. go get some water.",
        app_name="notifier",
        timeout=10
    )

# setup arguments so we can pass the minutes in the terminal
parser = argparse.ArgumentParser()
parser.add_argument("-m", "--mins", type=int, default=60)
args = parser.parse_args()

# convert mins to seconds for time.sleep
wait_time = args.mins * 60

print(f"running... will remind you every {args.mins} mins. hit ctrl+c to quit.")

try:
    while True:
        time.sleep(wait_time)
        send_alert()
except KeyboardInterrupt:
    print("\nstopped the script")