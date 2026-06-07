import os
import shutil
import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

FOLDER = "/Users/gneo/sandbox/GHAST/inbox"

RULES = {
    ".pdf": "documents",
    ".docx": "documents",
    ".txt": "documents",
    ".xlsx": "documents",
    ".jpg": "images",
    ".jpeg": "images",
    ".png": "images",
    ".mp3": "audio",
    ".wav": "audio",
    ".py": "code",
    ".js": "code",
}

def organize(filepath):
    filename = os.path.basename(filepath)
    if filename.startswith("."):
        return
    _, ext = os.path.splitext(filename)
    folder_name = RULES.get(ext.lower(), "other")
    destination = os.path.join(FOLDER, folder_name)
    os.makedirs(destination, exist_ok=True)
    shutil.move(filepath, os.path.join(destination, filename))
    print(f"MOVED {filename} → {folder_name}")


class InboxHandler(FileSystemEventHandler):
    def on_created(self, event):
        if not event.is_directory:
            organize(event.src_path)


observer = Observer()
observer.schedule(InboxHandler(), FOLDER, recursive=False)
observer.start()

print(f"WATCHING {FOLDER}")
print("DROP FILES IN. CTRL+C TO STOP.")

try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    observer.stop()

observer.join()
