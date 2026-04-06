import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from config import TEMPLATE_PATH, NAMES_PATH, OUTPUT_DIR, OUTPUT_FILE_PREFIX
from merger import MailMerger


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    merger = MailMerger(TEMPLATE_PATH, NAMES_PATH)
    template = merger.load_template()
    names = merger.load_names()

    for name in names:
        letter = merger.generate(template, name)
        output_path = OUTPUT_DIR / f"{OUTPUT_FILE_PREFIX}{name}"
        output_path.write_text(letter)

    print(f"Mail merge complete! {len(names)} letters saved to {OUTPUT_DIR}/")


if __name__ == "__main__":
    main()
