import markdown

with open("templates/notes_page.html", encoding="utf-8") as f:
    template = f.read()

with open("MD_files/图像表示与描述、匹配.md", encoding="utf-8") as f:
    md_text = f.read()

content = markdown.markdown(md_text)
html = template.replace("{{title}}", "图像表示与描述、匹配")
html = html.replace("{{content}}", content)

with open("Notes/DIP/图像表示与描述、匹配.html", "w", encoding="utf-8") as f:
    f.write(html)