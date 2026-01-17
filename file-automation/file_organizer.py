from pathlib import Path
from datetime import datetime
import shutil

base = Path(".")
backup_folder = base / "backup"
backup_folder.mkdir(exist_ok=True)


for f in base.iterdir():
    if f.is_file():
        ext = f.suffix.lower().replace(".", "")
        target = base / ext
        target.mkdir(exist_ok=True)

        new_name = f.stem + "_" + datetime.now().strftime("%Y%m%d") + f.suffix
        new_path = target / new_name

       
        shutil.move(str(f), new_path)

        shutil.copy(new_path, backup_folder / new_name)

print("Klaar! Bestanden gesorteerd en gebackupt.")
    