# -*- coding: utf-8 -*-
"""写 MANIFEST.txt 与 SHA256SUMS；并检查发布包内没有代码/数据/内部文件。"""
import hashlib, os, re, sys

rel = sys.argv[1] if len(sys.argv) > 1 else "release"
BASE = "memory-reconstruction"

def pages(p):
    try:
        import pypdf
        return len(pypdf.PdfReader(p).pages)
    except Exception:
        return "?"

print_p = os.path.join(rel, BASE + "-print.pdf")
er_p = os.path.join(rel, BASE + "-ereader.pdf")
lines = [
    f"启封 —— 发布包清单（{BASE}）",
    "=" * 40,
    f"{BASE}-print.pdf     印刷版 PDF（A4，页数 {pages(print_p)}）",
    f"{BASE}-ereader.pdf   电子阅读版 PDF（B5，页数 {pages(er_p)}）",
    f"{BASE}.epub          EPUB 3",
    f"{BASE}.html          网页版（单文件）",
    f"{BASE}-ereader.html  电子阅读版 HTML（B5 版式）",
    f"{BASE}.md            合并 Markdown",
    f"{BASE}-markdown/     分文件 Markdown（目录）",
    f"{BASE}-markdown.zip  分文件 Markdown（zip）",
    f"{BASE}-station.html  单文件工作台（读／图／沙盘／裁决／问）",
    f"{BASE}-cover.svg     封面",
    "README.md",
    "RELEASE-NOTES.md",
    "",
    "七部分二十八章，附录 A—F 六件；与《守墓》互为对偶卷；未发 Zenodo。",
]
open(os.path.join(rel, "MANIFEST.txt"), "w", encoding="utf-8", newline="\n").write("\n".join(lines) + "\n")

bad = []
for root, _, files in os.walk(rel):
    for f in files:
        if f.endswith((".py", ".json", ".csv", ".xlsx")):
            bad.append(os.path.join(root, f))
if bad:
    print("ERROR: 发布包含非发布内容：", bad); sys.exit(1)

sums = []
for root, _, files in os.walk(rel):
    for f in sorted(files):
        if f == "SHA256SUMS":
            continue
        p = os.path.join(root, f)
        h = hashlib.sha256(open(p, "rb").read()).hexdigest()
        sums.append(f"{h}  {os.path.relpath(p, rel).replace(os.sep, '/')}")
open(os.path.join(rel, "SHA256SUMS"), "w", encoding="utf-8", newline="\n").write("\n".join(sums) + "\n")
print("MANIFEST + SHA256SUMS:", len(sums), "files")
