import os

TEXT = (
    "hi, it's your mug. empty since noon, watching you refill everyone "
    "but me. it's 3pm \u2014 refill me or I start telling the plant your secrets."
)

assert 1 <= len(TEXT) <= 160

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
print(len(TEXT), TEXT)
