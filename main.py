import time
import argparse
from plyer import notification

def notify_me():
    notification.notify(
        title="💧 Time to Hydrate!",
        message="You've been working hard. Take a break and drink some water.",
        app_name="Drink Notifier",
        timeout=15
    )

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="A simple desktop hydration notifier.")
    parser.add_argument(
        "-m", "--minutes", 
        type=int, 
        default=60, 
        help="Interval in minutes between notifications (default: 60)"
    )
    
    args = parser.parse_args()
    interval_seconds = args.minutes * 60
    
    print(f"Notifier started! Reminding you every {args.minutes} minute(s). Press Ctrl+C to stop.")
    
    try:
        while True:
            time.sleep(interval_seconds)
            notify_me()
    except KeyboardInterrupt:
        print("\nNotifier stopped. Stay hydrated!")