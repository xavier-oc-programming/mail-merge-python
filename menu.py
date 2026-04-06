import os
import sys
import subprocess
from pathlib import Path

from art import LOGO

BUILDS = {
    "1": Path(__file__).parent / "original" / "main.py",
    "2": Path(__file__).parent / "advanced" / "main.py",
}

while True:
    os.system("cls" if os.name == "nt" else "clear")
    print(LOGO)
    print("Select a build:")
    print("  1 → Original  (course solution)")
    print("  2 → Advanced  (OOP refactor)")
    print("  q → Quit")
    choice = input("\n> ").strip().lower()

    if choice == "q":
        break
    elif choice in BUILDS:
        path = BUILDS[choice]
        subprocess.run([sys.executable, str(path)], cwd=str(path.parent))
        input("\nPress Enter to return to menu...")
    else:
        print("Invalid choice. Try again.")
