# 启封 · Unsealing

**记忆重建、击穿与对易共生——从孩子态零点到再嵌入**

*Memory Reconstruction, Breakdown, and Commensurate Coexistence: From the Child-State Zero to Re-embedding*

> **系列**：研究纲领（论外）——与《守墓》互为对偶卷；不入合集、不占十本书席位
> **版本**：2026-12-21　·　7 部分 / 28 章 / 250 节 / 188,503 汉字（正文） / 381/569 页
> **状态**：正文完稿（七部分二十八章＋附录 A—F）；已发布首版（Zenodo 2026-12-21）
> **DOI**：版本 `10.5281/zenodo.25490716`　·　概念 `10.5281/zenodo.25490715`
> **许可**：正文与图 CC BY 4.0（见 `LICENSE`）

---

## 中文

《启封》与《守墓》互为对偶卷：一本写先验如何固化、边界如何封上，一本写记忆如何重建、何时击穿、如何再嵌入。

全书只用两条第一性原理——**有限性**与**重建性**——自然导出全部构件：记忆重建算子（幂等、非可加、单调）、重建偏斜（对自己善上浮、对外界恶放大）、孩子态零点与对称性破缺、击穿比（未补偿净代价÷缓冲）、交互频率与叙事摩擦、等级—自由度反比。只做方向性判断，不写精确读数；结论强度不超过证据强度。

## 结构与命令

- `source/` 唯一正文来源：`book.json`、`parts.json`、`front_*`、`ch01—ch28`、`appendix_a—f`、`back_*`
- `docs/`：`THEORY.md`（数学形式）、`OUTLINE.md`（28 章目录与每章素材）、`DATA-PLAN.md`（跨层次理论/数据矩阵）、`PROMPTS/`（分部分撰写提示词）
- `assets/`：`css/`、`svg/cover.svg`、`charts/`
- `scripts/`：`build.sh`、`validate.sh`、`release.sh`、`write_readme_numbers.py`
- 引擎在 `_series/tools/bookkit/`；各仓只有三行薄壳。

```bash
PY="/d/0_Code/Iris Series/.venv/Scripts/python.exe"
"$PY" build_book.py --pdf            # 印刷版
"$PY" build_book.py --ereader --pdf  # 电阅版
"$PY" build_epub.py
"$PY" build_markdown.py
bash scripts/validate.sh             # STRICT=1 加字数与八段检查
bash scripts/release.sh
```

## 纪律

- 结论强度 ≤ 证据强度（A 官方可复现／B 稳定公开估计／C 稀疏·构造·思辨）；只写方向，不写精确读数。
- 每章：主提问 → 场景 → 导论 → 机制 → 表/图 → 反例 → 本章小结 → 一句话带走；每章一条否证线。
- 禁词：必然／注定／不可避免／无法消除／死路。
- 文明比较只作推演，不作评判与歧视；删“天生/种族”类断言。
- 引用 31 件旧作与外部文献时标“借形状／借结论／只类比”与等级。
