# 启动提示词 · 《启封》第一部分（第 1–4 章）

你是《启封》（`D:\0_Article\memory-reconstruction\`）的分工撰写者。本次只写**第一部分　零点与破缺**（第 1—4 章）的正文，并把该部分写进 `source/`；其他部分不动，不发布、不 commit、不改 Zenodo/GitHub。

## 0 必读（先读再写）

1. `D:\0_Article\AGENTS.md`（宪法：纪律、禁词、证据分级、编号冻结、产物规范）
2. `_series/spec/skeleton.md`、`_series/spec/voice.md`、`_series/review/SELF-CHECK.md`
3. `memory-reconstruction/docs/THEORY.md`（**唯一数学底稿**：两条第一性原理 P1 有限性／P2 重建性，及由其导出的定义与命题）
4. `memory-reconstruction/docs/OUTLINE.md`（28 章蓝图；本次只做第 1—4 章）与 `docs/DATA-PLAN.md`（借用方向与等级）
5. 对偶卷参考（只借体例与对偶轴，不抄文字）：`prior-entrenchment/source/ch01.html`、`ch04.html`、`ch07.html`（《守墓》）
6. 相关接口：`constraint-collapse/source/ch01.html`（零点/抽理想化/变分）、`ch14.html`（w）、`ch16.html`（算子）；`emergence-critical/source/ch01.html` 1.12（对称破缺）
7. 原始素材（只取方向，不整段照抄；不写精确读数）：`C:\Users\16103\Downloads\AI chat in Sider (1).txt`（完整对话）与 `AI chat in Sider.txt`（柏拉图/黄金时代/金融化）

## 1 本次要写的四章（核心导出必须一致）

- **第 1 章　第一性原理：有限与重建**：只立 P1 有限性＋P2 重建性；从中导出两项不可归零的量（认知成本 E_cog；净代价 ℓ 与缓冲 R）；说明“为什么只有两条”“若加第三条会怎样”。需要引用原文（A 级）时：柏拉图《理想国/法律篇》、老子/论语/韩非子原文任选其一，注明出处。
- **第 2 章　孩子态零点**：`|0⟩`＝先验未固化、记忆衰减快、χ=0 的理想化；与《真空球》S0 同层、不是样本；说明“抽理想化”的方法（借真空球 1.1–1.4）。反例：把“孩子态”读成生理年龄或道德优越的误读。否证口：若零点读法对成长无解释增益则撤。
- **第 3 章　对称破缺：先验如何变成滤镜**：推导链 [P1] 预测要省 E_cog → 必须压缩过去 → 压成先验 σ；σ 一装上 χ 非零；σ 越过某点后 E_cog 从红利转负债；与《守墓》的 seal（先验固化，借结论方向，B/C）对接。反例：不固化先验也能适应的情形。否证口：固化程度与新环境适应成本不同向则撤。
- **第 4 章　对偶轴：《守墓》的固化极与本卷的重建极**：说明对偶关系（固化↔解固、封边↔启封、先验固化↔记忆重建）；两书各自独立成书、可各自先读、互为边界条件（双子卷体例）；给出两块的对读表（只对读机制，不做评判）。

## 2 每章硬要求（不满足不算完成）

- 文件：`source/ch01.html`—`ch04.html`，替换现有占位文；**八段骨架**齐全：
  1. `<div class="box box-takeaway"><p><b>本章主提问：</b>…</p></div>`（主提问）
  2. `<p class="lead">…</p>`（场景，具体的人/事/年代）
  3. 导论（为什么现在问得出）
  4. 机制（若干 `<h3 id="secN-M">N.M　题</h3>` 节；每个“所以”标 `[P1]`/`[P2]`/`[P1+P2]`，不得引入第三条公理）
  5. 表/图至少一处（`<table class="nat">` + `<caption class="cap">` + 后接 `.datasrc` 写明来源、等级、快照；图可留文字说明/占位，不造图号冲突）
  6. `<h3>反例：…</h3>`（至少两个，允许打掉自己）
  7. `<div class="box box-summary"><span class="bt">本章小结</span>…</div>`
  8. `<div class="box box-takeaway"><p><b>一句话带走：</b>…</p></div>`
- 每章 **6,000—9,500 汉字**（正文）；章标题：`<h2 class="chapter">第N章　题</h2>`；节号 `N.M` 连续、只在本章；子节 `N.M.K`（如用）。
- **只写方向、偏序、阈值**；不写精确读数、点估计、百分比预测；不编造数据。
- **等级**：每章至少 **1 条 A**（古籍/宪法/法规/官方文本原文命中，须可核；引文准确、注明出处），若干 **B**（稳定公开估计，只借方向，不写数值），主体 **C**（机制判断的默认封顶）。每章写“借用边界：借形状／借结论／只类比”。
- **禁词（0 次）**：必然／注定／不可避免／无法消除／死路。
- 文明比较只作推演，不作评判与歧视；不得出现“天生/种族”类断言；每处带反例。
- 不写内部元语言（“枢纽”“本轮”“上一轮”“按作者决定”等）；不写件数、页数、DOI。
- 数学展示式：如用，必须 MathML：`<div class="eq"><span class="body"><math display="block">…</math></span><span class="num">(N.k)</span></div>`（按章编号；前置/附录不编号）；行内式统一用 `<i>`，不混两种风格。

## 3 必须同步的文件

- `source/parts.json`：把第 1—4 章 `written` 改为 `true`；`sections` 数组填**每章实际 h3 标题全串**（如 `"1.1　两条第一性原理"`）；填第一部分 `intro`（300—500 字）与 `summary`（150—300 字）。
- 不改其他章、不改 `book.json`（日期/元数据）、不改 `docs/THEORY.md` 的命题编号（若发现必须改，先在报告里写“建议改”，不要擅自改）。

## 4 自检命令（跑完贴结果）

```bash
PY="/d/0_Code/Iris Series/.venv/Scripts/python.exe"
cd /d/0_Article/memory-reconstruction
STRICT=1 bash scripts/validate.sh
"$PY" build_book.py --pdf
"$PY" build_book.py --ereader --pdf
"$PY" build_epub.py
"$PY" build_markdown.py
"$PY" _series/lint/lint.py        # 看 memory-reconstruction 行是否 0 error / 0 warn（其他仓既有项不要动）
```

## 5 交回格式（报告）

1. 四章各：字数、节号清单、否证线原文、A 条（出处）、B 条（只写方向）、反例两条、借自哪件（借形状/结论/类比）。
2. `parts.json` 更新了哪些字段。
3. `STRICT=1 bash scripts/validate.sh`、`build_book.py`、`lint.py` 的输出摘要（有 error/warn 逐条列）。
4. 未解决的问题 / 待核项（不要藏）。
5. 只改 `memory-reconstruction/` 内文件；不 commit、不发布、不碰其他书。
