#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""조선 델타 2026-12-07 디스코드 v3 그림 3장 (원천 md·조선 기업목록 숫자 그대로)."""
import sys
sys.path.insert(0, "/Users/chanveler/.hermes/scripts")
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from chart_kit import hbar, INK, SUB, BLUE, RED, _style, _finish

D = "/Users/chanveler/Claude/70. 섹터 백과/산업의 이해/조선/델타/2026-12-07_조선_디스코드_v3_"

# 1) 인도 예정량 추이 vs 2027 수주 추정 119 — 선 + 기준선
yrs = ["2026E", "2027E", "2028E", "2029E", "2030E"]
dl = [89, 114, 134, 118, 52]
fig, ax = plt.subplots(figsize=(8, 4.4), dpi=160)
ax.plot(yrs, dl, color=BLUE, lw=2.6, marker="o", ms=7, label="전 세계 인도 예정량(건조량)")
for x, y in zip(yrs, dl):
    ax.annotate(f"{y}", (x, y), textcoords="offset points", xytext=(0, -20 if y in (min(dl), 114) else 9), ha="center", color=INK, fontsize=11)
ax.axhline(119, color=RED, lw=1.6, ls="--", label="2027년 전 세계 수주 추정 119")
ax.plot("2028E", 134, "o", ms=13, mfc="none", mec=RED, mew=2)
ax.set_ylim(30, 160); ax.set_ylabel("백만GT", color=SUB, rotation=0, labelpad=24)
ax.legend(frameon=False, loc="lower left")
ax.set_title("2028년 건조량(134)이 2027년 수주 추정(119)을 넘음 → 잔고가 줄 수 있는 첫해", loc="left", color=INK, fontsize=12.5, pad=12)
_style(ax); ax.grid(axis="y", color="#eaeef2")
_finish(fig, D + "1.png", "삼성증권 「조선 2027년 전망」 2026-12-04 추정 · 가정 = 잔고의 94% 정상 인도 · 2026년 1~11월 발주 1억 9,100만GT")

# 2) 엔진사 잔고·수주 중 중국 조선소 비중
hbar(D + "2.png", "엔진 일감 절반이 중국 조선소 몫",
     ["한화엔진 수주 중 중국 (2021)", "한화엔진 수주 중 중국 (2025)",
      "한화엔진 잔고 중 중국 (2023말)", "한화엔진 잔고 중 중국 (3Q26)", "HD현대마린엔진 잔고 중 중국"],
     [28.6, 44.5, 28, 48, 52.9], unit="중국 조선소 비중 (%)", fmt="{:g}%",
     note="SK증권 2026-11-29 · 한화엔진 3Q26 중국 잔고 2.5조 원, 2026년 잔고 증가분의 61%가 중국")

# 3) 단계별 컨센서스 영업이익 증가율
hbar(D + "3.png", "증권사 이익 전망은 아직 증가, 기자재가 조선사보다 빠름",
     ["조선기자재 2027E", "조선기자재 2028E", "조선사 2027E", "조선사 2028E"],
     [30, 24, 17, 16], unit="전년 대비 영업이익 증가율 (%, 컨센서스)", fmt="{:+g}%",
     note="버틀러 컨센서스 2026-12-07 · 조선사 8.1→9.4→10.5조, 기자재 1.4→1.9→2.2조 · 2027E 3개월 하향 조선사 3/5·기자재 10/14")
print("ok")
