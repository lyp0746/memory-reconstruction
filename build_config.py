# -*- coding: utf-8 -*-
"""启封（memory-reconstruction）构建配置。引擎见 _series/tools/bookkit/book.py。"""
ROOT_NAME = 'memory-reconstruction'

FRONT = [
    ('题记', 'front_epigraph.html', 'epigraph'),
    ('导论　重建不是回放', 'front_introduction.html', 'intro'),
    ('术语与符号','front_terms.html','terms'),
    ('路线图','front_roadmap.html','roadmap'),
]
BACK = [
    ('结论','back_conclusion.html','conclusion'),
    ('附录 A　形式化与证明','appendix_a.html','apxA'),
    ('附录 B　数据与复现','appendix_b.html','apxB'),
    ('附录 C　协议与稳健性','appendix_c.html','apxC'),
    ('附录 D　可证伪登记簿','appendix_d.html','apxD'),
    ('附录 E　工具与清单','appendix_e.html','apxE'),
    ('附录 F　证据与数据缺口','appendix_f.html','apxF'),
    ('参考文献与来源','back_references.html','references'),
    ('阅读指南','back_guide.html','guide'),
    ('本系列','back_series.html','series'),
    ('后记','back_postscript.html','postscript'),
]
MERGE_PARAGRAPHS = False
FORMULA_LAB = False
FLOW_TABLES = True
PART_ART = True
EXTRA_TERMS = False

merge_paragraphs = MERGE_PARAGRAPHS
formula_lab = FORMULA_LAB
flow_tables = FLOW_TABLES
part_art = PART_ART
extra_terms = EXTRA_TERMS
front = FRONT
back = BACK
