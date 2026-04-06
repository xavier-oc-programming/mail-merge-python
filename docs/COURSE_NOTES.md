# Course Notes — Mail Merge (Day 24)

## Original exercise description

**TODO:** Create a letter using `starting_letter.txt` for each name in
`invited_names.txt`. Replace the `[name]` placeholder with the actual name.
Save the letters in the folder `ReadyToSend`.

**Hints provided in scaffold:**
- `str.readlines()` — reads all lines of a file as a list
- `str.replace(old, new)` — replaces a substring
- `str.strip()` — removes leading/trailing whitespace

## Concepts introduced (Day 24)

- Reading files with `open()` and context managers (`with ... as`)
- `file.read()` vs `file.readlines()`
- String `replace()` for template substitution
- `strip()` to handle trailing newlines from `readlines()`
- Writing files with `open(path, "w")`
- f-strings for dynamic filenames
- Iterating over a list of strings to produce output files

## Notes

This exercise is the capstone project for the File I/O section (Days 22–24).
It combines reading from multiple files, string manipulation, and writing
output files in a loop — all concepts introduced in the preceding days.
