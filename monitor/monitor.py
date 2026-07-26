from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import threading
import time
import csv
import os
from datetime import datetime

created = 0
modified = 0
deleted = 0
renamed = 0


class MonitorHandler(FileSystemEventHandler):

    def on_any_event(self, event):
        print(f"{event.event_type} -> {event.src_path}")

        global created, modified, deleted, renamed

        if event.is_directory:
            return

        if event.event_type == "created":
            created += 1

        elif event.event_type == "modified":
            modified += 1

        elif event.event_type == "deleted":
            deleted += 1

        elif event.event_type == "moved":
            renamed += 1

def save_statistics():

    global created, modified, deleted, renamed

    csv_file = "dataset/activity_log.csv"

    while True:

        time.sleep(5)

        timestamp = datetime.now().strftime("%H:%M:%S")

        print(
            f"[{timestamp}] "
            f"C:{created} "
            f"M:{modified} "
            f"R:{renamed} "
            f"D:{deleted}"
        )
        print(f"Writing to: {os.path.abspath(csv_file)}")
        with open(csv_file, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([
                timestamp,
                created,
                modified,
                deleted,
                renamed,
                0,
            ])

        created = 0
        modified = 0
        deleted = 0
        renamed = 0


if __name__ == "__main__":

    folder = input("Folder to monitor: ").strip()

    if not os.path.exists(folder):
        print("Folder does not exist!")
        exit()

    handler = MonitorHandler()

    observer = Observer()
    observer.schedule(handler, folder, recursive=True)
    observer.start()

    threading.Thread(target=save_statistics, daemon=True).start()

    print("\nMonitoring started...\nPress Ctrl+C to stop.\n")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()

    observer.join()