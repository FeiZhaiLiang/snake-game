"""Build Snake game into a standalone Windows executable."""

import subprocess
import sys

with open("VERSION", "r", encoding="utf-8") as f:
    version = f.read().strip()

args = [
    sys.executable, "-m", "PyInstaller",
    "--onefile",
    "--windowed",
    "--name", f"Snake-v{version}",
    "--clean",
    "snake_game.py",
]

print(f"Building Snake-v{version}.exe ...")
subprocess.run(args, check=True)
print(f"Done: dist/Snake-v{version}.exe")
