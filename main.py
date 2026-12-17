# SPDX-License-Identifier: MIT
import os

ENTRY = "Just one more: a tiny helper to tell me which of my 1,842 dependencies actually does the work — it ships with 1,843, and one of them is me."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
