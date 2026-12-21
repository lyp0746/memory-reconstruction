#!/usr/bin/env bash
# 组装交付包：release/ 放主文件 ＋ MANIFEST.txt ＋ SHA256SUMS。
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
[ -f .env.build ] && . ./.env.build
PY="${PYTHON:-python}"
BASE="${BASE:-memory-reconstruction}"

echo "== 构建最新产物 =="
bash scripts/build.sh >/dev/null
"$PY" scripts/write_readme_numbers.py

REL="$ROOT/release"
rm -rf "$REL"; mkdir -p "$REL"
copy() { if [ -f "$1" ]; then cp "$1" "$2"; echo "  + $(basename "$2")"; fi; }

copy output/book.pdf          "$REL/$BASE-print.pdf"
copy output/book-ereader.pdf  "$REL/$BASE-ereader.pdf"
copy output/book.epub         "$REL/$BASE.epub"
copy output/book.html         "$REL/$BASE.html"
copy output/book-ereader.html "$REL/$BASE-ereader.html"
copy output/markdown/book.md  "$REL/$BASE.md"
copy assets/$BASE-station.html "$REL/$BASE-station.html"
copy assets/svg/cover.svg "$REL/$BASE-cover.svg"
copy README.md "$REL/README.md"
copy RELEASE-NOTES.md "$REL/RELEASE-NOTES.md"

if [ -d output/markdown ]; then
  mkdir -p "$REL/$BASE-markdown"; cp -r output/markdown/. "$REL/$BASE-markdown/"
  "$PY" - "release/$BASE-markdown.zip" "output/markdown" <<'PY'
import os, sys, zipfile
out, src = sys.argv[1], sys.argv[2]
with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
    for root, _, files in os.walk(src):
        for f in files:
            p = os.path.join(root, f); z.write(p, os.path.relpath(p, src))
PY
  echo "  + $BASE-markdown.zip"
fi

"$PY" "$(dirname "$0")/write_manifest.py" "$REL" 2>/dev/null || true
echo "== release/ 已生成 =="; ls -lh "$REL"
