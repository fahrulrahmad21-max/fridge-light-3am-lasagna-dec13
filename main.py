import os

LINE = "3 a.m.: he's eating cold lasagna, whispering 'just checking it's still good' — at breakfast he'll blame the cat, who is somehow also wearing sauce."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
