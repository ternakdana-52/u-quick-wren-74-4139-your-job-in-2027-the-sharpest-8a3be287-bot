"""Your job in 2027: the sharpest single line."""
import os

LINE = "In 2027 my job is explaining to my AI agent why its 'improved' code broke production at 3am."

out = os.environ["MAKEFUN_OUTPUT_DIR"]
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
