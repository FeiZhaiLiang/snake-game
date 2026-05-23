import sys
import re

VERSION_FILE = "VERSION"
GAME_FILE = "snake_game.py"


def bump(current: str, part: str) -> str:
    major, minor, patch = map(int, current.split("."))
    if part == "major":
        return f"{major + 1}.0.0"
    elif part == "minor":
        return f"{major}.{minor + 1}.0"
    else:
        return f"{major}.{minor}.{patch + 1}"


def update_file(path: str, old: str, new: str):
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()
    content = content.replace(old, new)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)


def main():
    part = sys.argv[1] if len(sys.argv) > 1 else "patch"
    if part not in ("major", "minor", "patch"):
        print(f"Usage: python bump_version.py [major|minor|patch]")
        sys.exit(1)

    with open(VERSION_FILE, "r", encoding="utf-8") as f:
        old_version = f.read().strip()

    new_version = bump(old_version, part)

    # Update VERSION file
    with open(VERSION_FILE, "w", encoding="utf-8") as f:
        f.write(new_version + "\n")

    # Update snake_game.py
    update_file(GAME_FILE, f'VERSION = "{old_version}"', f'VERSION = "{new_version}"')

    print(f"v{old_version} -> v{new_version}")
    print()
    print("# Run these commands to release:")
    print(f"python build_exe.py")
    print(f"git add {VERSION_FILE} {GAME_FILE}")
    print(f'git commit -m "Bump version to v{new_version}"')
    print(f"git tag v{new_version}")
    print(f"git push origin main --tags")


if __name__ == "__main__":
    main()
