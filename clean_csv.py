import unicodedata

path = "data/livsmedelsverket/nutrients.csv"

with open(path, encoding="utf-8") as f:
    text = f.read()

# 1. Find out which invisible characters are in the file
found = {c for c in text
         if unicodedata.category(c) in ("Cf", "Cc", "Zs")
         and c not in "\n\r\t "}
for c in found:
    print(repr(c), unicodedata.name(c, "unknown"), text.count(c), "times")

# 2. Clean them up
cleaned = []
for c in text:
    cat = unicodedata.category(c)
    if c in "\n\r\t ":
        cleaned.append(c)       # keep normal whitespace
    elif cat == "Zs":
        cleaned.append(" ")     # odd spaces → normal space
    elif cat in ("Cf", "Cc"):
        continue                # invisible / control characters → remove
    else:
        cleaned.append(c)

with open(path, "w", encoding="utf-8") as f:
    f.write("".join(cleaned))

print("Done.")