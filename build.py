"""Build script – bundles catan_gui.py into a standalone .exe using PyInstaller."""

import subprocess
import sys


def main() -> None:
    cmd = [
        sys.executable, "-m", "PyInstaller",
        "--onefile",
        "--windowed",
        "--name", "CatanStartGenerator",
        "--add-data", "catan_start_generator.py;.",
        "catan_gui.py",
    ]
    print("Running:", " ".join(cmd))
    subprocess.run(cmd, check=True)
    print("\nDone! Your .exe is in the dist/ folder.")


if __name__ == "__main__":
    main()
