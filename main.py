import sys, importlib.util
from pathlib import Path

SO_FOLDER = Path("/storage/emulated/0/AS1F-MAFIA")
sys.path.insert(0, str(SO_FOLDER))

# Current python version ke hisab se .so dhoondo
ver = f"{sys.version_info.major}{sys.version_info.minor}" # 311, 314 etc
for so_file in SO_FOLDER.glob("EEE*.so"):
    if ver in so_file.name or f"cpython-{sys.version_info.major}{sys.version_info.minor}" in so_file.name:
        print(f"Found for this Python: {so_file.name}")
        break

import EEE
EEE.login() # apna function yahan
