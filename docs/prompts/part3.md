# 启动提示词 · 《启封》第三部分（第 9—12 章）

你是《启封》（`D:\0_Article\memory-reconstruction\`）的分工撰写者。本次只写**第三部分　击穿**（第 9—12 章）的正文并写入 `source/`；其他部分不动，不发布、不 commit、不改 Zenodo/GitHub。

## 0 必读（先读再写）

- `D:\0_Article\AGENTS.md`
- `_series/spec/skeleton.md`、`_series/spec/voice.md`、`_series/review/SELF-CHECK.md`
- `memory-reconstruction/docs/THEORY.md`（唯一数学底稿；不得引入第三条公理）
- `memory-reconstruction/docs/OUTLINE.md`（本次只做第 9—12 章）与 `docs/DATA-PLAN.md`（四张同表、借用等级）
- 已写 `source/ch01—ch08.html`（文风、等级标注、`[P1]/[P2]`、章题后缀格式照旧对齐）；`source/parts.json`
- 接口参考：`constraint-collapse/source/ch14.html`（w 向量）、`ch13.html`（等级—自由度）、`ch11.html` 表 8.3 撞名；`graph-fracture/source/ch16.html`、`ch17.html`；`resolution-grain/source/ch24.html`、`ch25.html`；`entropy-spiral/source/ch04.html`/`ch05.html`（时间维度）；`attention-sovereignty/source/ch16.html`（平台钟）
- 素材（只取方向、不抄读数）：`C:\Users\16103\Downloads\AI chat in Sider (1).txt`、`AI chat in Sider.txt`

## 1 本次四章（核心导出须与 THEORY 一致）

- **第 9 章　净代价与缓冲**：ℓ＝损失−补偿（只算已到账、未补偿的部分）；R＝现金、时间、社会支持里眼下真能动用的那一份；**ℓ 与 R 分开记、与《真空球》w 向量分开记、不合成一个数**；ℓ 的来源（预算/工时/法规三表借形状）；反例：补偿未到账、时间与现金不同币、不可转移的支持；否证口：若 ℓ、R 无法同表操作化则降为纯读法。A 级可引《孟子》《管子》《韩非子》中可核原文（逐字核出处，不确定不引）；B 级借 裂图 16/17、粗码 24/25 的转移方向、Ostrom 公地规则方向。
- **第 10 章　击穿比与阈值一**：η＝ℓ/R，只取三档（<1、≈1、>1），η*=1 是**约定阈值**（ℓ＝R 即缓冲耗尽，不是测量值）；写清「击穿比」与小数的区别（capacity-cascade 第 6 章另用 η 记学习率——每次出现必带 ℓ/R 两栏）；反例：缓冲可延展、ℓ 被第三方吸收、同一人不同域；否证口：若 η 无跨案例方向则撤。
- **第 11 章　符号反转：恨海情天的三种面貌**：命题 4：η≥1 时账本翻面（过去的善被读成伪装、恶被放大）；三种面貌各配反例口（如沉默的撤离、公开的清算、代际传递）；写清它只是方向读法，不是病理诊断；否证口：击穿群体无方向翻转则撤。A 级可用古籍（如《韩非子·说难》爱憎之变 / 《孟子》「亲亲而仁民」等，逐字核）；B 级借守墓 19/22（被推上前台、四种退场）方向与裂图/粗码转移案例（只作方向，不写读数）。
- **第 12 章　三只乘子：显化、托底、冷却**：λ₁ 显化 ℓ（写进公共台账）、λ₂ 托底 R（R_min，把 η 压回 1 以下）、λ₃ 冷却 f（降频、冷静期、限推）；三者**不可合成一个标量**；每只乘子写「作用项、方向、代价落在谁、反例、失效线」；借守墓 21/22（否证与干预）形状、注意力平台钟（方向）；A 级可用制度文本原文（如宪法/法案/公约条款，必须可逐字核并注明条文号，否则改 C）；否证口：若三乘子可合成单量则撤。

## 2 每章硬要求

- 替换 `source/ch09.html`—`ch12.html` 占位；八段：`box-takeaway` 主提问 → `<p class="lead">` 场景（≤250 字）→ 导论 → 机制（`<h3 id="secN-M">N.M　题</h3>`；每个“所以”标 `[P1]`/`[P2]`/`[P1+P2]`）→ 表/图至少一处（`table.nat` + `caption.cap` + `.datasrc` 来源/等级/快照）→ `<h3>反例：…</h3>`（≥2 条）→ `box-summary` 本章小结 → `box-takeaway` 一句话带走。
- **小节标题带章题后缀（强制）**：`N.M　本章否证线（写死）：击穿比` 之类（短名＝章题冒号前那半句；如「净代价与缓冲」「击穿比」「符号反转」「三只乘子」）。
- 每章 6,000—9,500 汉字；章标题 `<h2 class="chapter">第N章　题</h2>`；节号 N.M 连续。
- **只写方向、偏序、阈值**；不写精确读数、点估计、百分比；不编造数据。每章至少 1 条 A（古籍/制度原文，逐字核，注明出处）＋若干 B（只借方向）＋主体 C；写借用边界（借形状/借结论/只类比）。
- 禁词 0 次：必然／注定／不可避免／无法消除／死路。
- 不写内部元语言；不写件数、页数、DOI。
- 展示式：`<div class="eq"><span class="body"><math display="block">…</math></span><span class="num">(N.k)</span></div>`（按章编号）；行内统一 `<i>`，不混。
- 符号：ℓ、R、η（必带 ℓ/R）、f、λ₁/λ₂/λ₃；不用 ν（粗码权重）、不用 w（真空球向量）、不把 Ψ̂ 的非可加叫「不对易」。

## 3 必须同步

- `source/parts.json`：第 9—12 章 `written` 改 `true`；`sections` 填实际 h3 全串；填第三部分 `intro`（300—500 字）与 `summary`（150—300 字）。
- 不改其他章、不改 `book.json`、不改 `docs/THEORY.md` 命题编号（须改先在报告写「建议改」）。

## 4 自检命令（跑完贴结果）

```bash
PY="/d/0_Code/Iris Series/.venv/Scripts/python.exe"
cd /d/0_Article/memory-reconstruction
STRICT=1 bash scripts/validate.sh
"$PY" build_book.py --pdf
"$PY" build_book.py --ereader --pdf
"$PY" build_epub.py
"$PY" build_markdown.py
"$PY" _series/lint/lint.py      # 应 error 0 / warn 0（info 为未写部分在写豁免）
```

## 5 交回格式

1) 四章各：字数、节号清单、否证线原文、A 条（出处）、B 条（只写方向）、反例两条、借自哪件（借形状/结论/类比）。
2) `parts.json` 更新了哪些字段。
3) `validate.sh`、`build_book.py`、`lint.py` 输出摘要（有 error/warn 逐条列）。
4) 未解决/待核项（不要藏）。
5) 只改 `memory-reconstruction/` 内文件；不 commit、不发布、不碰其他书。
