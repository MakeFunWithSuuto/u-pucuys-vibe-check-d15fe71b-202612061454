import os

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write("Five lines of main.py wrapped in a 21-line MIT license: the only codebase where the legal boilerplate is the main feature and the program is its footnote.")
