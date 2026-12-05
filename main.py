import os

LINE = "Before anyone panics: the last backup is on Kevin's laptop, and Kevin is on a flight."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
entry_path = os.path.join(out_dir, "entry.txt")
with open(entry_path, "w", encoding="utf-8", newline="\n") as f:
    f.write(LINE)
