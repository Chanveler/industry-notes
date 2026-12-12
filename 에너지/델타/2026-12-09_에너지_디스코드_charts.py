#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""[에너지] 델타 2026-12-09 디스코드 그림 3장 (델타 원천 숫자 그대로)."""
import sys
sys.path.insert(0, "/Users/chanveler/.hermes/scripts")
from chart_kit import line, hbar

D = "/Users/chanveler/Claude/70. 섹터 백과/산업의 이해/에너지/델타/2026-12-09_에너지_디스코드_"

# 1) BAAJA가 늘리는 투자 — 막대
hbar(D + "1.png", "BAAJA가 늘리는 2027~30년 투자, 발전소 연결 쪽이 가장 큼",
     ["발전소 연결 투자", "기존 선로 보강(즉시)", "신규 간선(2028년~)", "보강 재원 확정"],
     [446, 85, 84, 44], unit="억 달러 · 법이 없을 때 대비 2027~30년 누적", fmt="{:,}",
     note="합계 FTM 투자 약 660억 달러 · 발전 접속계약 +85.3GW · DS투자증권 2026-12-07 추정")

# 2) 특대형 변압기 월별 수출 2026 — 선
line(D + "2.png", "한국 특대형 변압기 수출, 8월 이후 월 1.7억 달러 안팎을 유지",
     ["1월", "2월", "3월", "4월", "5월", "6월", "7월", "8월", "9월", "10월", "11월"],
     [123, 111, 132, 139, 127, 69, 121, 176, 167, 192, 173], unit="백만 달러",
     note="HS 8504.23(1만kVA 초과 유입식) · 1~10월 TRASS(LS증권 2026-11-17) · 11월 관세청 잠정치(NH투자증권 2026-12-01)")

# 3) BNEF 미국 육상풍력 전망 — 두 선 (라벨 겹침 방지: 상반기 전망은 아래, 하반기 전망은 위)
import chart_kit as ck
import matplotlib.pyplot as plt
fig, ax = plt.subplots(figsize=(8, 4.2), dpi=160)
X = ["27", "28", "29", "30", "31", "32", "33", "34", "35", "36"]
S = [("2026년 상반기 전망 (누적 77GW)", [8.4, 6.1, 4.3, 4.9, 6.8, 6.8, 8.1, 9.6, 10.7, 11.2], "#9aa5b1", -18),
     ("2026년 하반기 전망 (누적 93GW)", [8.3, 9.2, 8.3, 5.6, 6.9, 8.2, 9.4, 10.7, 12.2, 14.0], ck.BLUE, 9)]
for name, v, c, dy in S:
    ax.plot(X, v, color=c, lw=2.6, marker="o", ms=7, label=name)
    for x, y in zip(X, v):
        ax.annotate(f"{y}", (x, y), textcoords="offset points", xytext=(0, dy), ha="center", color=ck.INK, fontsize=10)
ax.set_ylim(2, 16.5)
ax.set_ylabel("GW", color=ck.SUB, rotation=0, labelpad=18)
ax.legend(frameon=False, loc="upper left")
ax.set_title("BNEF 미국 육상풍력 설치 전망, 반년 만에 2028~29년과 2033년 이후가 올라감", loc="left", color=ck.INK, fontsize=13, pad=12)
ck._style(ax); ax.grid(axis="y", color="#eaeef2")
ck._finish(fig, D + "3.png", "연간 설치량 · BNEF · 삼성증권 2026-12-03 차트 라벨")
print("ok")
