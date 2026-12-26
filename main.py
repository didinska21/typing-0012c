"""Write the typing-dots one-liner to /output/entry.txt (stdlib only)."""

import os

LINE = "He typed, stopped, typed, stopped — I've now eaten both emergency biscuits I keep in my desk for bad news, so this better be bad."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
