# ⚠️ 一次性迁移脚本（2026-11-29 使用），请勿再运行。
# 它会用主站仓库 03_blog/PACBIO学习手册/src/ 的旧稿覆盖本仓库的
# src/content/book/ 与 public/figures/，直接手改的内容会被冲掉。
# 现在的内容源是 src/content/book/ 本身。

import pathlib
import re
import shutil
import sys

SRC = pathlib.Path(r"D:\project\project-01-website\03_blog\PACBIO学习手册\src")
FIG = pathlib.Path(r"D:\project\project-01-website\materials\book-assets\figures")
OUT = pathlib.Path(r"D:\project\project-02-PacBioStudyBook\src\content\book")
PUB = pathlib.Path(r"D:\project\project-02-PacBioStudyBook\public")

UPDATED = "2026-11-29"
BASE = "/pacbio-book/"

SPECIAL = {
    "intro": ("导读", "这本书怎么用", 0),
    "appendix": ("附录", "速查表、术语与常见问题", 13),
}

rows = []
OUT.mkdir(parents=True, exist_ok=True)

for path in sorted(SRC.glob("*.md")):
    stem = path.stem
    slug = re.sub(r"^\d+-", "", stem)
    text = path.read_text(encoding="utf-8").lstrip("\ufeff")
    lines = text.splitlines()

    title = ""
    start = 0
    for i, line in enumerate(lines):
        m = re.match(r"^#\s+(.+?)\s*$", line)
        if m:
            title = m.group(1)
            start = i + 1
            break
    if start < len(lines) and lines[start].strip() == "":
        start += 1
    body = "\n".join(lines[start:]).strip() + "\n"
    body = body.replace("](figures/", f"]({BASE}figures/")

    if slug in SPECIAL:
        label, name, order = SPECIAL[slug]
    else:
        m = re.match(r"^第\s*(\d+)\s*章\s*(.+)$", title)
        if not m:
            print(f"!! cannot parse title: {title}", file=sys.stderr)
            sys.exit(1)
        order = int(m.group(1))
        label = f"第 {order} 章"
        name = m.group(2).strip()

    front = (
        "---\n"
        f"order: {order}\n"
        f'label: "{label}"\n'
        f'name: "{name}"\n'
        f'updated: "{UPDATED}"\n'
        "---\n\n"
    )
    target = OUT / f"{slug}.md"
    target.write_text(front + body, encoding="utf-8")
    rows.append((order, slug, label, name, len(body)))

for row in sorted(rows):
    print(f"{row[0]:>2}  {row[1]:<9}  {row[2]} {row[3]}  ({row[4]} chars)")

# figures
dest = PUB / "figures"
if dest.exists():
    shutil.rmtree(dest)
shutil.copytree(FIG, dest)
print(f"figures copied: {sum(1 for _ in dest.rglob('*') if _.is_file())} files")
