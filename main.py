import os
text = "hi. it's your mug. i've been sitting here empty since 9, watching you hydrate everyone else. it's 3pm. refill me or i'm telling the plant."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(text)
print(len(text), text)
