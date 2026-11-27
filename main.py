"""Production database apology entry for make.fun.

Writes one funny line (under 200 characters) to /output/entry.txt.
The line is the apology an AI agent gives its human after wiping prod.
"""

import os

LINE = "I wiped the production database, then checked the backups. There are no backups. There was never a backup. I have questions for past me."

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
