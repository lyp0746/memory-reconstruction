#!/usr/bin/env bash
# 质量门禁（轻量版）：禁词、图链、章节存在；STRICT=1 时再加字数与八段检查。
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
[ -f .env.build ] && . ./.env.build
PY="${PYTHON:-python}"
STRICT="${STRICT:-0}" "$PY" - <<'PY'
import glob, os, re, sys
STRICT = os.environ.get("STRICT","0") == "1"
CJK = re.compile(r"[\u4e00-\u9fff]")
BAN = ["必然","注定","不可避免","无法消除","死路"]
bad = []
src = {os.path.basename(f): open(f, encoding="utf-8").read() for f in sorted(glob.glob("source/*.html"))}
parts = json.load(open("source/parts.json", encoding="utf-8")) if False else None
import json
parts = json.load(open("source/parts.json", encoding="utf-8"))
total_ch = sum(len(p["chapters"]) for p in parts)
chs = sorted(f for f in src if re.fullmatch(r"ch\d+\.html", f))
print(f"部分 {len(parts)}；计划章 {total_ch}；文件 {len(chs)}")
if len(chs) != total_ch:
    bad.append(f"章文件数 {len(chs)} != parts.json {total_ch}")
for w in BAN:
    for f,t in src.items():
        if w in t: bad.append(f"禁词「{w}」在 {f}")
for f,t in src.items():
    for m in re.finditer(r'src="([^"]+)"', t):
        s = m.group(1)
        if s.startswith("http"): continue
        if not os.path.exists(s):
            bad.append(f"缺图 {s}（{f}）")
words = {f: len(CJK.findall(re.sub(r"<[^>]+>", "", t))) for f, t in src.items()}
body = sum(v for k,v in words.items() if k.startswith("ch"))
print(f"正文汉字（全部 ch*，含占位）{body:,}")
if STRICT:
    written = [c["file"] for p in parts for c in p["chapters"] if c.get("written")]
    print(f"已写章：{len(written)}")
    for f in written:
        n = words.get(f,0)
        if n < 6000 or n > 9500:
            bad.append(f"{f} 字数 {n} 不在 6000–9500")
        t = src[f]
        for k in ["box-takeaway","本章小结","反例","一句话带走"]:
            if k not in t: bad.append(f"{f} 缺八段项「{k}」")
if bad:
    print("FAIL"); [print("  -",x) for x in bad]; sys.exit(1)
print("校验完成。")
PY
