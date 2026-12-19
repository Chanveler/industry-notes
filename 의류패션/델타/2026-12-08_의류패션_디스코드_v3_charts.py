#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""[의류패션] 델타 2026-12-08 디스코드 v3 그림 3장 (원천 md·의류패션 기업목록 숫자 그대로)."""
import os, sys
sys.path.insert(0, "/Users/chanveler/.hermes/scripts")
import matplotlib.pyplot as plt
from chart_kit import line, hbar, BLUE, RED, GREY, INK, SUB, _style

D = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(D, "2026-12-08_의류패션_디스코드_v3_")

# 1) 미국 의류 수입 중 비중 — 중국에서 빠진 물량은 ASEAN으로 (범례가 숫자와 겹치지 않게 직접 그림)
labels = ["2017년", "2026년 1~7월"]
fig, ax = plt.subplots(figsize=(8, 4.2), dpi=160)
for name, vals, c in [("중국", [33.8, 11.5], RED), ("ASEAN", [25.3, 36.9], BLUE)]:
    ax.plot(labels, vals, color=c, lw=2.6, marker="o", ms=7, label=name)
    for x, y in zip(labels, vals):
        ax.annotate(f"{y:.1f}%", (x, y), textcoords="offset points", xytext=(0, -20 if y == 11.5 else 9),
                    ha="center", color=INK, fontsize=10.5)
ax.set_ylim(5, 43); ax.set_ylabel("%", color=SUB, rotation=0, labelpad=14)
ax.legend(frameon=False, loc="center right")
ax.set_title("중국에서 빠진 물량은 중미가 아니라 동남아로 갔다", loc="left", color=INK, fontsize=13, pad=12)
_style(ax); ax.grid(axis="y", color="#eaeef2")
fig.text(0.01, 0.01, "미국 의류 수입 중 비중 · 같은 기간 중미(CAFTA-DR)+USMCA는 13~15%에서 제자리 · 한국기업평가 2026-11-30(OTEXA)", color=SUB, fontsize=9)
fig.tight_layout(rect=(0, 0.045, 1, 1)); fig.savefig(P + "1.png"); plt.close(fig)

# 2) 도착원가 — 원산지를 맞춘 중미산 vs 아시아
fig, axes = plt.subplots(1, 2, figsize=(9, 4.4), dpi=160, gridspec_kw={"width_ratios": [1.25, 1]})
panels = [("합성 자켓 1벌", ["중미(원산지 충족)", "방글라데시", "베트남", "중국"], [21.3, 25.5, 27.3, 31.1]),
          ("면 티셔츠 1장", ["중미(원산지 충족)", "베트남"], [5.8, 5.4])]
for ax, (ttl, labs, vals) in zip(axes, panels):
    best = min(vals)
    cols = [BLUE if v == best else GREY for v in vals]
    ys = list(range(len(vals)))[::-1] if len(vals) == 4 else [3, 2]
    ax.barh(ys, vals, color=cols, height=0.55); ax.set_yticks(ys); ax.set_yticklabels(labs)
    for i, v in zip(ys, vals):
        ax.text(v + max(vals) * 0.02, i, f"{v:.1f}달러", va="center", color=INK, fontsize=10.5)
    ax.set_xlim(0, max(vals) * 1.35); ax.set_title(ttl, loc="left", color=INK, fontsize=12)
    _style(ax); ax.spines["left"].set_visible(False); ax.tick_params(axis="y", length=0, colors=INK)
    ax.set_xticks([]); ax.set_ylim(-0.6, 3.6) if len(vals) == 2 else ax.set_ylim(-0.6, 3.4)
    ax.spines["bottom"].set_visible(False)
fig.suptitle("미국에 도착한 값으로 보면 중미는 합성 자켓에서만 싸다", x=0.01, ha="left", color=INK, fontsize=13)
fig.text(0.01, 0.01, "도착원가 = 수출항 인도가(FOB) + 물류비 + 관세 · 파랑 = 가장 쌈 · 원단가는 국가마다 같다고 가정 · 한국기업평가 2026-11-30", color=SUB, fontsize=9)
fig.tight_layout(rect=(0, 0.05, 1, 0.95)); fig.savefig(P + "2.png"); plt.close(fig)

# 3) 단계별 영업이익 컨센서스 증가율
hbar(P + "3.png", "의류브랜드가 1위지만 2027년 증가율 차이는 2%p뿐",
     ["의류브랜드 2027E", "의류제조 2027E", "의류브랜드 2028E", "의류제조 2028E"], [6, 4, 8, 10],
     unit="영업이익 컨센서스 증가율 (%)", fmt="{:+}%",
     note="의류브랜드 5개사·의류제조 1개사(영원무역) · 2027E 하향 5/5개사·1/1개사 · 차이 2%p는 계산 · 버틀러 2026-12-07(의류패션 기업목록)")
print("ok")
