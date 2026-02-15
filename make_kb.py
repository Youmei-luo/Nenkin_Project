import re

with open("nenkin_result.txt", encoding="utf-8") as f:
    text = f.read()

# 段落分割
chunks = re.split(r'\n{2,}', text)

clean = []
for c in chunks:
    c = c.strip()
    if len(c) > 40:
        clean.append(c)

# 保存
with open("kb.txt", "w", encoding="utf-8") as f:
    for i, c in enumerate(clean):
        f.write(f"[{i}]\n{c}\n\n")

print("KB created:", len(clean), "chunks")
