'''import os
import shutil
from pathlib import Path

# === Path to your Downloads folder ===
DOWNLOADS_PATH = Path.home() / "Downloads"

# === File type categories ===
CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov", ".flv", ".webm"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".ppt", ".pptx", ".xls", ".xlsx"],
    "Audio": [".mp3", ".wav", ".aac", ".ogg"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz", ".iso"],
    "Installers": [".exe", ".msi", ".dmg", ".pkg"],
    "Code": [".py", ".js", ".html", ".css", ".java", ".cpp", ".c", ".sql", ".json", ".htm"],
    "Others": []  # uncategorized files go here
}

# === Create destination folders ===
for category in list(CATEGORIES.keys()) + ["Folders"]:
    (DOWNLOADS_PATH / category).mkdir(exist_ok=True)

# === Go through each item in Downloads ===
for item in DOWNLOADS_PATH.iterdir():
    # Skip our category folders (we don't want to move them)
    if item.name in CATEGORIES.keys() or item.name == "Folders":
        continue

    if item.is_dir():
        # Move any folder that's not one of our categories into Folders/
        target = DOWNLOADS_PATH / "Folders" / item.name
        shutil.move(str(item), str(target))

    elif item.is_file():
        # Sort files based on their extension
        moved = False
        for category, extensions in CATEGORIES.items():
            if item.suffix.lower() in extensions:
                target = DOWNLOADS_PATH / category / item.name
                shutil.move(str(item), str(target))
                moved = True
                break
        if not moved:
            # Uncategorized files → Others
            target = DOWNLOADS_PATH / "Others" / item.name
            shutil.move(str(item), str(target))

print("✅ Downloads folder has been neatly organized!")'''


import os
import shutil
from pathlib import Path

# === Path to your Downloads folder ===
DOWNLOADS_PATH = Path.home() / "Downloads"

# === File type categories ===
CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov", ".flv", ".webm"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".ppt", ".pptx", ".xls", ".xlsx"],
    "Audio": [".mp3", ".wav", ".aac", ".ogg"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz", ".iso"],
    "Installers": [".exe", ".msi", ".dmg", ".pkg"],
    "Code": [".py", ".js", ".html", ".css", ".java", ".cpp", ".c", ".sql", ".json", ".htm"],
    "Others": []  # uncategorized files go here
}

# === Create category folders ===
for category in list(CATEGORIES.keys()) + ["Folders"]:
    (DOWNLOADS_PATH / category).mkdir(exist_ok=True)

# === Function to check if a folder contains video files ===
def folder_contains_video(folder_path: Path) -> bool:
    video_exts = CATEGORIES["Videos"]
    for root, _, files in os.walk(folder_path):
        for file in files:
            if Path(file).suffix.lower() in video_exts:
                return True
    return False

# === Go through each item in Downloads ===
for item in DOWNLOADS_PATH.iterdir():
    # Skip our category folders
    if item.name in CATEGORIES.keys() or item.name == "Folders":
        continue

    if item.is_dir():
        # Check if this folder contains any video files
        if folder_contains_video(item):
            target = DOWNLOADS_PATH / "Videos" / item.name
        else:
            target = DOWNLOADS_PATH / "Folders" / item.name

        shutil.move(str(item), str(target))

    elif item.is_file():
        # Sort files based on their extension
        moved = False
        for category, extensions in CATEGORIES.items():
            if item.suffix.lower() in extensions:
                target = DOWNLOADS_PATH / category / item.name
                shutil.move(str(item), str(target))
                moved = True
                break
        if not moved:
            target = DOWNLOADS_PATH / "Others" / item.name
            shutil.move(str(item), str(target))

print("✅ Downloads folder has been organized intelligently!")

