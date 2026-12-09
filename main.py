import os
import shutil

# Entry gate: /output/entry.txt must be UTF-8 text of 1-280 characters.

TEXT = "30ml perfumer's alcohol. Top: 6 orange, 4 bergamot, 3 mandarin, 2 orange blossom. Heart: 3 Turkish rose, 2 jasmine, 2 ylang ylang, 1 mimosa. Base: 2 patchouli, 2 vanilla, 1 vetiver, 1 tonka, 1 opoponax, 1 white musk. Macerate 4wk dark, shake weekly. Patch-test; never undiluted."
# All counts are drops of essential oil / absolute into the carrier alcohol.

os.makedirs("/output", exist_ok=True)
for name in os.listdir("/output"):
    path = os.path.join("/output", name)
    if os.path.isdir(path) and not os.path.islink(path):
        shutil.rmtree(path)
    else:
        os.remove(path)

with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(TEXT)
