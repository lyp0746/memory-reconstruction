# -*- coding: utf-8 -*-
"""按实测刷新 README 的「版本」行与「结构」行（未成稿时也安全）。"""
import glob, json, os, re, sys
from pathlib import Path
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parent.parent
CJK = re.compile(r"[\u4e00-\u9fff]")
def strip(h): return re.sub(r"<[^>]+>", "", h)
date = json.load(open(ROOT/"source"/"book.json", encoding="utf-8")).get("date","")
parts = json.load(open(ROOT/"source"/"parts.json", encoding="utf-8"))
chfiles = sorted((ROOT/"source").glob("ch*.html"))
body = sum(len(CJK.findall(strip(f.read_text(encoding="utf-8")))) for f in chfiles)
written = sum(1 for p in parts for c in p["chapters"] if c.get("written"))
sections = sum(len(c.get("sections",[])) for p in parts for c in p["chapters"])
pags = "-"
pdf = ROOT/"output"/"book.pdf"; er = ROOT/"output"/"book-ereader.pdf"
if pdf.exists():
    try:
        pags = f"{len(PdfReader(str(pdf)).pages)}/{len(PdfReader(str(er)).pages)}"
    except Exception: pass
line = f"> **版本**：{date}　·　{len(parts)} 部分 / {len(parts[0]['chapters'])*len(parts)} 章 / {sections} 节 / {body:,} 汉字（正文） / {pags} 页\n"
p = ROOT/"README.md"; t = p.read_text(encoding="utf-8")
t2 = re.sub(r"^> \*\*版本\*\*：.*$", line.rstrip("\n"), t, flags=re.M)
if t2 == t and "> **版本**" not in t:
    t2 = t.replace("---", line + "---", 1)
p.write_text(t2, encoding="utf-8")
print("README:", line.strip())
