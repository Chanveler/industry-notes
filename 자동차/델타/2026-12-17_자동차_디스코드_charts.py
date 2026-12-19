#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""[자동차] 델타 2026-12-17 디스코드 그림 3장 (원천 = 델타 보고서 숫자)."""
import sys
sys.path.insert(0, "/Users/chanveler/.hermes/scripts")
from chart_kit import line, hbar, flow

D = "/Users/chanveler/Claude/70. 섹터 백과/산업의 이해/자동차/델타/2026-12-17_자동차_디스코드_"

# 1) 국내 2사 월별 도매 YoY — 선 2개
m = ["1월", "2월", "5월", "6월", "7월", "8월", "10월", "11월"]
import matplotlib.pyplot as plt
import chart_kit as K
fig, ax = plt.subplots(figsize=(8, 4.2), dpi=160)
for name, vals, c, dy in [("현대차", [-1.0, -5.1, -7.7, -6.0, -5.1, -14.2, -6.2, -5.9], K.RED, -16),
                          ("기아", [2.5, -3.3, 2.7, 10.0, 12.8, 5.4, 9.8, 6.1], K.BLUE, 9)]:
    ax.plot(m, vals, color=c, lw=2.6, marker="o", ms=7, label=name)
    for x, y in zip(m, vals):
        ax.annotate("{:+.1f}%".format(y), (x, y), textcoords="offset points", xytext=(0, dy),
                    ha="center", color=K.INK, fontsize=10)
ax.set_ylim(-20, 17)
ax.axhline(0, color="#d0d7de", lw=1)
ax.set_ylabel("%", color=K.SUB, rotation=0, labelpad=14)
ax.legend(frameon=False, loc="lower left", ncol=2)
ax.set_title("같은 그룹인데 기아는 늘고 현대차는 줄어듦 (2026 월별 도매, 전년 대비)", loc="left", color=K.INK, fontsize=13, pad=12)
K._style(ax); ax.grid(axis="y", color="#eaeef2")
K._finish(fig, D + "1.png", "3·4·9월은 원천 수치 없음 · 유진투자증권 2026-03~12 · BNK투자증권 12-14")

# 2) 중국 11월 승용 증감률 — 막대
hbar(D + "2.png", "중국 11월: 안에서는 덜 팔리고, 밖으로 더 많이 보냄",
     ["수출", "NEV(전기·플러그인) 소매", "도매", "전체 소매", "내연기관(HEV 포함) 소매"],
     [47, -5.8, -10, -23, -48], unit="2026년 11월 승용차, 전년 대비 (%)", fmt="{:+}%",
     note="CPCA 승용 기준 · NEV 소매 침투율 72.6% · BNK투자증권 12-14")

# 3) 원인 → 국내 부품사 흐름
flow(D + "3.png", "중국 로봇 수출통제와 삼성의 진입이 국내 부품사에 미치는 길",
     "12/29 시행 · CES 2027(1월) 전후",
     [("중국 로봇 수출 허가제\n(보행 로봇·관절·SW)",
       [("국내 감속기·구동 모듈 부품사", "해외 고객의 세컨드 소스 수요", "우호"),
        ("미국 공장을 가진 자동차 부품사", "미국의 탈중국 조달과 맞물림", "우호"),
        ("중국 부품 쓰는 해외 휴머노이드사", "허가 대기·조달 불확실", "불리")]),
      ("삼성·LG 휴머노이드 진입\n(CES 2027 공개)",
       [("현대차그룹 로봇 협력사", "고객 늘지만 독점 계약 요구", "양면"),
        ("공급 능력 작은 핵심 부품사", "고객사 간 선점 경쟁 격화", "우호")])])
print("ok")
