import os

LINE = "I hit snooze because even my bed looked at me and said, 'Stay. You look terrible.'"

assert "\n" not in LINE and "\r" not in LINE, "must be exactly one line"
assert len(LINE) <= 120, f"line too long: {len(LINE)} chars"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")

print(LINE)
