import shutil
import sys
from datetime import datetime
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from config import Config

stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
target = Path(__file__).resolve().parent.parent / "backups" / f"memoria-{stamp}"
target.mkdir(parents=True, exist_ok=False)
if Config.DATABASE.exists():
    shutil.copy2(Config.DATABASE, target / "memories.db")
for folder in (Config.ORIGINAL_FOLDER, Config.THUMBNAIL_FOLDER):
    if folder.exists():
        shutil.copytree(folder, target / folder.name, dirs_exist_ok=True)
print(target)
