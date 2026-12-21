# 启动提示词 · 《启封》第二部分（第 5—8 章）

你是《启封》（`D:\0_Article\memory-reconstruction\`）的分工撰写者。本次只写**第二部分　重建算子**（第 5—8 章）的正文并写入 `source/`；其他部分不动，不发布、不 commit、不改 Zenodo/GitHub。

## 0 必读（先读再写）

- `D:\0_Article\AGENTS.md`
- `_series/spec/skeleton.md`、`_series/spec/voice.md`、`_series/review/SELF-CHECK.md`
- `memory-reconstruction/docs/THEORY.md`（唯一数学底稿；**不得引入第三条公理**）
- `memory-reconstruction/docs/OUTLINE.md`（本次只做第 5—8 章）与 `docs/DATA-PLAN.md`
- 已写的第一部分 `source/ch01.html`—`ch04.html`（文风、等级标注、`[P1]/[P2]` 标法照旧对齐）；`source/parts.json`
- 接口参考：`constraint-collapse/source/ch16.html`（算子代数）、`ch14.html`（w 向量）；`resolution-grain/source/ch03.html`（四算子）；`capacity-cascade/source/ch09.html`（容量与重建边界）；`distinction-evolution` 相关章；`prior-entrenchment/source/ch03.html`（编码/取法）
- 素材（只取方向、不抄读数）：`C:\Users\16103\Downloads\AI chat in Sider (1).txt`、`AI chat in Sider.txt`

## 1 本次四章（核心导出须与 THEORY 一致）

- **第 5 章　重建算子：幂等、非可加、单调**：从 P2＋P1 导出 Ψ̂ 的三条性质（幂等无逆元；顺序依赖：Ψ̂(g→b)≠Ψ̂(b→g)；单调）；说明它不是回放，也不是《真空球》的 $A$（码不对称）或 $N$（操作非对易）；反例至少两条（如高频重读看似可逆、顺序无关的极端情形）；否证口：若重建可逆或顺序无关（同事件两序的稳定读数无差）则撤。A 级可引古籍原文（如「逝者如斯」/「濯足」类，须逐字核原文，不确定则不引）。
- **第 6 章　重建偏斜：对自己与对外界**：命题 1：$\chi_{\text{self}}\ge0,\ \chi_{\text{ext}}\le0$（借用负面偏差、损失厌恶、自利归因的**方向**，B，不写数值）；2×3 六格只作机制读法（不可排序、不可合成；引真空球 2.3）；否证口：同一事件自我／外界两栏折旧比无系统差异则撤。反例：文化差异、制度外锚把偏斜拉平、单侧材料。
- **第 7 章　分类代数：序型、阈值与同族签名**：状态空间是**乘积格**（χ 两轴 × η 两档 × f 两档 × L/G × h/d 偏序），不合成标量；同族签名（真空球 ch17）；阈值只约定（η*=1；f_c 用签名判）；反例：试图压成单标量/链的失败；否证口：若各分量可压成单一标量且不丢判据则撤。需要展示式时用 MathML 并按章编号 `(7.k)`。
- **第 8 章　与四书算子代数的接口**：一张对照表（真空球 ch16 的退化/组合/层间 + 粗码四算子 + 区分 + 遗忘），明确**借形状/借结论/只类比**与等级；**撞名表**（ν 是粗码的权重符号，本卷不用；w 在真空球是代价归属向量、在粗码是错一次的代价；θ 是真空球快慢比、f 另名；A/N 与 χ 分开）。反例：接口不能互译的三处；否证口：若接口互相矛盾，记入对照表并降级。

## 2 每章硬要求

- 替换 `source/ch05.html`—`ch08.html` 占位；八段齐全：`box-takeaway` 主提问 → `<p class="lead">` 场景（≤250 汉字）→ 导论 → 机制（多条 `<h3 id="secN-M">N.M　题</h3>`；每个“所以”标 `[P1]`/`[P2]`/`[P1+P2]`）→ 表/图至少一处（`table.nat` + `caption.cap` + `.datasrc` 来源/等级/快照）→ `<h3>反例：…</h3>`（至少两条）→ `box-summary` 本章小结 → `box-takeaway` 一句话带走。
- **小节标题去重（强制）**：`N.M　本章否证线（写死）：<章题短名>` 与 `N.M　三条判断句：<章题短名>`（短名＝章题冒号前那句；如 `5.x　本章否证线（写死）：重建算子`）。
- 每章 6,000—9,500 汉字；章标题 `<h2 class="chapter">第N章　题</h2>`；节号 `N.M` 连续。
- **只写方向、偏序、阈值**；不写精确读数、点估计、百分比；不编造数据。每章至少 1 条 A（古籍/现代原文或制度文本，逐字核，注明出处）、若干 B（只借方向）、主体 C；写借用边界。
- 禁词 0 次：必然／注定／不可避免／无法消除／死路。
- 不写内部元语言（“枢纽”“本轮”“上一轮”“按作者决定”等）；不写件数、页数、DOI。
- 展示式若用：`<div class="eq"><span class="body"><math display="block">…</math></span><span class="num">(N.k)</span></div>`（按章编号）；行内式统一 `<i>`，不混。

## 3 必须同步

- `source/parts.json`：第 5—8 章 `written` 改 `true`；`sections` 填每章实际 h3 标题全串；填第二部分 `intro`（300—500 字）与 `summary`（150—300 字）。
- 不改其他章、不改 `book.json`、不改 `docs/THEORY.md` 命题编号（须改时先在报告里写“建议改”）。

## 4 自检命令（跑完贴结果）

```bash
PY="/d/0_Code/Iris Series/.venv/Scripts/python.exe"
cd /d/0_Article/memory-reconstruction
STRICT=1 bash scripts/validate.sh
"$PY" build_book.py --pdf
"$PY" build_book.py --ereader --pdf
"$PY" build_epub.py
"$PY" build_markdown.py
"$PY" _series/lint/lint.py      # 应 error 0 / warn 0
```

## 5 交回格式

1) 四章各：字数、节号清单、否证线原文、A 条（出处）、B 条（只写方向）、反例两条、借自哪件（借形状/结论/类比）。
2) `parts.json` 更新了哪些字段。
3) `validate.sh`、`build_book.py`、`lint.py` 输出摘要（有 error/warn 逐条列）。
4) 未解决/待核项（不要藏）。
5) 只改 `memory-reconstruction/` 内文件；不 commit、不发布、不碰其他书。
