from pathlib import Path

BASE_DIR = Path(__file__).parent

# Paths — input
TEMPLATE_PATH = BASE_DIR / "input" / "Letters" / "starting_letter.txt"
NAMES_PATH    = BASE_DIR / "input" / "Names"   / "invited_names.txt"

# Paths — output
OUTPUT_DIR = BASE_DIR / "output"

# Formatting
NAME_PLACEHOLDER   = "[name]"
OUTPUT_FILE_PREFIX = "letter_for_"
