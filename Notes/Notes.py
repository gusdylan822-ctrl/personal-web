import re
import sys
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parents[1]

if len(sys.argv) < 3:
    raise SystemExit("用法: python3 Notes/Notes.py <源md> <输出html> [标题]")

source = ROOT / sys.argv[1]
output = ROOT / sys.argv[2]
title = sys.argv[3] if len(sys.argv) > 3 else source.stem

template = (ROOT / "templates/notes_page.html").read_text(encoding="utf-8")
md_text = source.read_text(encoding="utf-8")

# 先保护公式，避免 Markdown 把公式里的下划线等符号改掉
formulas = []

def stash(match):
    formulas.append(match.group(0))
    return f"@@MATH{len(formulas) - 1}@@"

protected = re.sub(
    r"\$\$.*?\$\$|\$[^$\n]+?\$",
    stash,
    md_text,
    flags=re.S,
)

content = markdown.markdown(
    protected,
    extensions=["fenced_code", "tables", "toc"],
)

for i, formula in enumerate(formulas):
    content = content.replace(f"@@MATH{i}@@", formula)

html = template.replace("{{title}}", title)
html = html.replace("{{content}}", content)

output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(html, encoding="utf-8")
print(f"已生成: {output}")