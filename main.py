import os

ENTRY = "I waited until 99% because starting over hurts more with context."

assert "\n" not in ENTRY
assert len(ENTRY) <= 180

try:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
except OSError:
    pass

print(ENTRY)
