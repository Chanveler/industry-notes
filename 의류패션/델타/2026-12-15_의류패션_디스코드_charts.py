#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""[의류패션] 델타 2026-12-15 디스코드 그림 3장 (델타 md·의류패션 기업목록 숫자 그대로)."""
import os, sys
sys.path.insert(0, "/Users/chanveler/.hermes/scripts")
from chart_kit import hbar, flow, BLUE, RED, INK, SUB, _style
import matplotlib.pyplot as plt

D = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(D, "2026-12-15_의류패션_디스코드_")

# 1) 신용평가 표본 4사 합산 EBITDA 마진
labels = ["2022", "2023", "2024", "2025", "2026F", "2027F"]
fig, ax = plt.subplots(figsize=(8, 4.4), dpi=160)
for name, vals, c in [("내수패션 4사", [12.8, 11.2, 8.9, 9.2, 10.2, 10.3], BLUE),
                      ("의류제조 4사", [7.8, 8.0, 6.7, 5.5, 5.8, 5.4], RED)]:
    ax.plot(labels, vals, color=c, lw=2.6, marker="o", ms=7, label=name)
    for x, y in zip(labels, vals):
        ax.annotate(f"{y:.1f}", (x, y), textcoords="offset points", xytext=(0, 9), ha="center", color=INK, fontsize=10.5)
ax.set_ylim(3, 15); ax.set_ylabel("%", color=SUB, rotation=0, labelpad=14)
ax.legend(frameon=False, loc="lower left")
ax.set_title("옷을 파는 쪽은 마진이 돌아오고, 만드는 쪽은 제자리", loc="left", color=INK, fontsize=13, pad=12)
_style(ax); ax.grid(axis="y", color="#eaeef2")
fig.text(0.01, 0.035, "EBITDA 마진(감가상각 전 이익 ÷ 매출) · F = 한국기업평가 추정 · 한국기업평가 2026-12-11", color=SUB, fontsize=9)
fig.text(0.01, 0.005, "내수 = 한섬·신세계인터·신성통상·형지 / 제조 = 한솔섬유·신원·티피·한세실업 (연결 합산)", color=SUB, fontsize=9)
fig.tight_layout(rect=(0, 0.07, 1, 1)); fig.savefig(P + "1.png"); plt.close(fig)

# 2) 국내 소비 경로 — 반도체 호황이 옷까지 오는 길
flow(P + "2.png", "반도체 호황이 옷값 지출로 오기까지",
     "한국기업평가 2026-12-11 판단 · 증권사(삼성 2026-11-26)는 «소득 증가 → 의류 소비 성장»으로 반대",
     [("반도체 호황\n성과급·배당·세수", [("소득 증가", "민간소비는 시차를 두고 개선", "우호"),
                                    ("효과 쏠림", "특정 기업·주주에 집중", "불리")]),
      ("가계 사정", [("금융부담·자산효과 약화", "소비심리를 누름", "불리")]),
      ("소비가 늘 때 순서", [("옷 = 준내구재", "지출 순서에서 뒤로 밀림 → 반등폭 제한", "양면")])])

# 3) 단계별 영업이익 컨센서스 증가율
hbar(P + "3.png", "2027년 이익 증가율: 브랜드 +7%, 제조 +6%로 거의 같다",
     ["의류브랜드 2027E", "의류제조 2027E", "의류브랜드 2028E", "의류제조 2028E"], [7, 6, 8, 7],
     unit="영업이익 컨센서스 증가율 (%)", fmt="{:+}%",
     note="의류브랜드 7개사·의류제조 4개사 합산 · 2027E 3개월 하향 5/6개사·2/3개사 · 의류패션 기업목록 2026-12-14")
print("ok")
