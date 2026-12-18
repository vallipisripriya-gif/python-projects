import os
import shutil

CATEGORIES = {
    ".jpg": "Images",
    ".png": "Images",
    ".pdf": "Documents",
    ".txt": "Documents",
    ".mp3": "Music",
}

def organize(folder):
    try:
        names = os.listdir(folder)
    except FileNotFoundError:
        print(f"'{folder}' folder dorakaledu. Name check cheyyandi.")
        return

    for name in names:
        path = os.path.join(folder, name)
        if not os.path.isfile(path):
            continue

        ext = os.path.splitext(name)[1].lower()
        category = CATEGORIES.get(ext, "Others")

        dst_folder = os.path.join(folder, category)
        os.makedirs(dst_folder, exist_ok=True)
        shutil.move(path, os.path.join(dst_folder, name))
        print(f"{name} -> {category}")

organize("test_folder")