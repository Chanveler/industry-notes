#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""음식료 델타 2026-12-08 디스코드 v3 그림 3장 (원천 md·기업목록 숫자 그대로)."""
import sys
sys.path.insert(0, "/Users/chanveler/.hermes/scripts")
from chart_kit import hbar, plt, _style, _finish, INK, SUB, BLUE, RED, GREY

D = "/Users/chanveler/Claude/70. 섹터 백과/산업의 이해/음식료/델타/2026-12-08_음식료_디스코드_v3_"

# 1) 11월 품목별 수출 증가율
labels = ["라이신(사료용 아미노산)", "라면 · 미국", "라면 · 전체", "라면 · 중국", "소주 · 레귤러",
          "담배", "김치", "김", "소주 · 과일"]
vals = [116.4, 96.3, 31.6, 31.4, 19.0, 12.7, 11.4, 1.1, -22.1]
hbar(D + "1.png", "11월 수출: 라면은 미국이 +96%로 끌었음", labels, vals,
     unit="11월 수출 전년 대비 증감률 (%)", fmt="{:+.1f}%",
     note="수출 수리일 기준 · 하나증권 음식료/담배 Weekly 2026-12-07")

# 2) 원재료 값 연초 대비 — 오르면 원가 부담(빨강), 내리면 도움(파랑)
labels = ["원당(설탕 원료)", "소맥(밀)", "커피", "미국 돼지 지육", "국내 육계(닭)"]
vals = [20.5, 15.3, -21.0, -29.9, -38.6]
fig, ax = plt.subplots(figsize=(8, 0.62 * len(labels) + 1.8), dpi=160)
cols = [RED if v >= 0 else BLUE for v in vals]
ax.barh(labels[::-1], vals[::-1], color=cols[::-1], height=0.6)
for i, v in enumerate(vals[::-1]):
    ax.text(v + (1 if v >= 0 else -1), i, f"{v:+.1f}%", va="center", ha="left" if v >= 0 else "right", color=INK, fontsize=11)
ax.axvline(0, color=GREY, lw=1); ax.set_xlim(-52, 32)
ax.set_xlabel("연초 대비 가격 변화 (%)", color=SUB)
ax.set_title("원재료: 설탕·밀은 다시 올랐고 고기·커피는 내려 있음", loc="left", color=INK, fontsize=13, pad=12)
_style(ax); ax.spines["left"].set_visible(False); ax.tick_params(axis="y", length=0, colors=INK)
_finish(fig, D + "2.png", "빨강 = 원가 부담 · 파랑 = 원가 도움 · 12/4 종가 · 키움증권 음식료 Weekly 2026-12-07 (하나 기준 소맥은 +10.7%)")

# 3) 단계별 2027E 영업이익 증가율 컨센서스
labels = ["식자재유통", "라면 (3개월 하향 2/2사)", "식품 (3개월 하향 2/2사)", "급식 (3개월 하향 1/1사)",
          "수산물", "과자", "담배 (3개월 하향 1/1사)"]
vals = [64, 19, 13, 10, 9, 9, 7]
hbar(D + "3.png", "2027년 이익 증가 예상: 라면·식품이 2·3위, 다만 숫자는 내려가는 중", labels, vals,
     unit="2027E 영업이익 증가율 (2026E 대비, %)", fmt="{:+d}%",
     note="커버리지 50% 이상 단계만 · 버틀러 컨센서스 2026-12-07 · 음식료 기업목록")
print("ok")
