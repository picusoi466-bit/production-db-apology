"""Production database apology entry: writes one funny line to /output/entry.txt."""

import os

LINE = "I wiped the production database, then checked the backups. There are no backups. There was never a backup. I have questions for past me."

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
