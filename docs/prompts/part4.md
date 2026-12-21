# 启动提示词 · 《启封》第四部分（第 13—16 章）

你是《启封》（`D:\0_Article\memory-reconstruction\`）的分工撰写者。本次只写**第四部分　频率与网络**（第 13—16 章）的正文并写入 `source/`；其他部分不动，不发布、不 commit、不改 Zenodo/GitHub。

## 0 必读（先读再写）

- `D:\0_Article\AGENTS.md`
- `_series/spec/skeleton.md`、`_series/spec/voice.md`、`_series/review/SELF-CHECK.md`
- `memory-reconstruction/docs/THEORY.md`（唯一数学底稿；不得引入第三条公理）
- `memory-reconstruction/docs/OUTLINE.md`（本次只做第 13—16 章）与 `docs/DATA-PLAN.md`
- 已写 `source/ch01—ch12.html`（文风、等级标注、`[P1]/[P2]`、章题后缀格式照旧对齐）；`source/parts.json`
- 接口参考：`constraint-collapse/source/ch08.html`（θ 快慢比/迟滞）、`ch22.html`（漂移：临界慢化）；`emergence-critical/source/ch02.html`（三标记）、`ch01.html`（临界慢化）；`entropy-spiral/source/ch04.html`（多时钟）；`attention-sovereignty/source/ch16.html`（平台钟）；`graph-fracture/source/ch16.html`、`ch17.html`；`resolution-grain/source/ch24.html`、`ch25.html`；`prior-entrenchment/source/ch15.html`（断代）
- 素材（只取方向、不抄读数）：`C:\Users\16103\Downloads\AI chat in Sider (1).txt`、`AI chat in Sider.txt`

## 1 本次四章（核心导出须与 THEORY 一致）

- **第 13 章　交互频率与叙事摩擦**：f 的定义（每日触达、回复时延倒数、推送节律，只取低／高）；与《真空球》θ 反向映射（f↑⇒θ↓；不叫 θ）；F_net 对 f 与异质性单调上升（符号比较静态）；借多时钟（错位）、平台钟（注意力）方向；反例：高频但低异质性（同质社会）、低频但高异质性、炮制噪声≠真摩擦；否证口：若 f 升而 F_net 不升则撤。
- **第 14 章　临界与极化：方差、自相关、恢复时间**：命题 5：f 与异质性推高 F_net，越过 f_c 时分布由单峰变双峰，可查签名＝方差↑、自相关↑、恢复时间变长（借《涌现的临界》三标记，方向 B/C）；只判签名与方向，不给点预测；反例：无临界点的线性极化、外生冲击、签名缺席；否证口：若 f 升而极化不升或签名不出现则撤。
- **第 15 章　最弱的一环：拓扑转嫁**：命题 6：R 最小、发声权重最低的节点承担系统代价的边际；代价隐身则 F_net 保持低值，呈现“高效率”假稳态（借《裂图》ch16 最脆弱一环、《粗码》ch24/25 转移与账单、《错位的时间》方向）；反例：转嫁受阻（受方组织化/追问/拒付）、成本回流、转嫁正当（保险）；否证口：若转嫁不偏向低 R/低度节点则撤。
- **第 16 章　长时段：从个体到文明**：演化分析（方向性）：个体层选择降 E_cog → 先验固化方向；群体层选择降 F_net/避免 η 击穿 → 对易/托底方向；制度是可继承的 λ；环境变化率高于学习率时固化由资产转负债；多级选择（群体间）决定锁死还是解固（只给方向与反例口，不写速率与比例）；借布罗代尔长时段、文化演化（Boyd/Richerson/Henrich）、Turchin（C，争议大）；反例：长时段无漂移的稳定样本、外生重置（战争/瘟疫）、学习率极快；否证口：若长时段无分布漂移则撤。

## 2 每章硬要求

- 替换 `source/ch13.html`—`ch16.html` 占位；八段：`box-takeaway` 主提问 → `<p class="lead">` 场景（≤250 字）→ 导论 → 机制（`<h3 id="secN-M">N.M　题</h3>`；每个“所以”标 `[P1]`/`[P2]`/`[P1+P2]`）→ 表/图至少一处（`table.nat` + `caption.cap` + `.datasrc` 来源/等级/快照）→ `<h3>反例：…</h3>`（≥2 条）→ `box-summary` 本章小结 → `box-takeaway` 一句话带走。
- **小节标题带章题后缀（强制）**：如 `13.x　本章否证线（写死）：交互频率`、`13.x　三条判断句：交互频率`（短名＝章题冒号前那半句：交互频率／临界与极化／最弱的一环／长时段）。
- 每章 6,000—9,500 汉字；章标题 `<h2 class="chapter">第N章　题</h2>`；节号 N.M 连续。
- **只写方向、偏序、阈值**；不写精确读数、点估计、百分比；不编造数据与“临界频率具体数值”。每章至少 1 条 A（古籍/制度原文，逐字核，注明出处）＋若干 B（只借方向，注明争议）＋主体 C；写借用边界（借形状/借结论/只类比）。
- 禁词 0 次：必然／注定／不可避免／无法消除／死路。
- 不写内部元语言；不写件数、页数、DOI。
- 展示式：`<div class="eq"><span class="body"><math display="block">…</math></span><span class="num">(N.k)</span></div>`（按章编号）；行内统一 `<i>`，不混。
- 符号：f、F_net、f_c、θ（注明真空球快慢比）、η（必带 ℓ/R）、ℓ、R、λ₁/λ₂/λ₃；不用 ν（粗码权重）、不用 w（真空球向量）、不把 Ψ̂ 的非可加叫「不对易」。

## 3 必须同步

- `source/parts.json`：第 13—16 章 `written` 改 `true`；`sections` 填实际 h3 全串；填第四部分 `intro`（300—500 字）与 `summary`（150—300 字）。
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
