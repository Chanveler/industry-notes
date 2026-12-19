#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""[에너지] 델타 2026-12-16 디스코드 그림 3장 (델타 원천 숫자 그대로)."""
import sys
sys.path.insert(0, "/Users/chanveler/.hermes/scripts")
from chart_kit import line, hbar

D = "/Users/chanveler/Claude/70. 섹터 백과/산업의 이해/에너지/델타/2026-12-16_에너지_디스코드_"

# 1) ERCOT Batch Zero 단계별 용량 — 막대
hbar(D + "1.png", "텍사스 접속 심사: 신청의 63%가 빠지고 기저 48.3GW가 남음",
     ["9월 사전 제외 (373건)", "12월 실격 (18건)", "연구 대상 (136건)", "미가동 기저 부하 (98건)", "이미 가동 (110건)"],
     [302.2, 11.2, 107.3, 48.3, 24.5], unit="GW", fmt="{:,}",
     note="ERCOT Batch Zero 12/10 검증 결과 · 75MW 이상 대형부하 · 대신증권 2026-12-14 표 1·그림 1")

# 2) ERCOT 데이터센터 동시피크 전망 — 선
line(D + "2.png", "ERCOT 데이터센터 동시피크 전망, 2030년 37.7GW",
     ["2025", "2026E", "2027F", "2028F", "2029F", "2030F"],
     [8.2, 11.4, 16.2, 22.4, 30.1, 37.7], unit="GW", fmt="{:,}",
     note="대신증권 기본 시나리오(2026-12-14 그림 6) · 보수 26.1GW / 낙관 51.8GW · ERCOT 공식 37.9~38.2GW")

# 3) SEIA 미국 태양광 신규 설치 — 선 (라벨 겹침 방지: 점마다 위/아래 지정)
import chart_kit as ck
import matplotlib.pyplot as plt
fig, ax = plt.subplots(figsize=(8, 4.2), dpi=160)
X = ["2024", "2025", "2026E", "2027F", "2028F", "2029F", "2030F", "2031F"]
Y = [50.5, 44.1, 46.7, 47.3, 50.3, 48.6, 46.3, 41.9]
DY = [9, -20, -20, 9, 9, 9, 9, -20]
ax.plot(X, Y, color=ck.BLUE, lw=2.6, marker="o", ms=7)
for x, y, dy in zip(X, Y, DY):
    ax.annotate(f"{y}", (x, y), textcoords="offset points", xytext=(0, dy), ha="center", color=ck.INK, fontsize=10.5)
ax.plot(X[4], Y[4], "o", ms=12, mfc="none", mec=ck.RED, mew=2)
ax.set_ylim(39, 53)
ax.set_ylabel("GW", color=ck.SUB, rotation=0, labelpad=18)
ax.set_title("SEIA 미국 태양광 설치 전망, 2027년 보합 뒤 2028년 고점", loc="left", color=ck.INK, fontsize=13, pad=12)
ck._style(ax); ax.grid(axis="y", color="#eaeef2")
ck._finish(fig, D + "3.png", "SEIA 12/8 전망(2026~31 평균 47GW, 기존 대비 +5.4%) · NH투자증권 2026-12-14 그림 3")
print("ok")
