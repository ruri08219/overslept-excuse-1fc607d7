import os

LINE = "My blanket unionized overnight, negotiated a 9 a.m. start, and I refused to cross its picket line."

assert 1 <= len(LINE) <= 120, len(LINE)
assert LINE.strip(), "entry must not be only whitespace"
assert "\n" not in LINE, "entry must be one line"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
