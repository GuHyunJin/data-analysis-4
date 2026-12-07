# =====================================================================
#  데이터분석 점검 60문제 -- 정답
# =====================================================================
#  문제마다 「# [P-N]」 머리줄 아래가 그 문제의 정답입니다.
#  변수 이름은 한 예입니다. 출력이 칸과 같으면 이름은 달라도 됩니다.
#  기대 출력은 pandas 3.1.2 · numpy 2.5 · Python 3.15 에서 받은 것입니다.
# =====================================================================

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
os.makedirs("outputs/점검문제", exist_ok=True)
plt.rcParams["font.family"] = "Malgun Gothic"  # 맥은 "AppleGothic"
plt.rcParams["axes.unicode_minus"] = False

# [P-1] (1/60) 숨은 글자 떼고 읽기
path = "data/17_열처리.csv"
first = open(path, encoding="utf-8").readline().strip()
print(repr(first[:5]))
first2 = open(path, encoding="utf-8-sig").readline().strip()
print(repr(first2[:4]))
print()


# [P-2] (2/60) 체온 평균과 범위
temps = [36.5, 37.2, 36.8, 38.1, 36.9]
print(round(sum(temps) / len(temps), 2))
print(round(max(temps) - min(temps), 1))
print()


# [P-3] (3/60) 작대기 긋기로 개수 세기
lots = ["로트A", "로트B", "로트A", "로트C", "로트A"]
kinds = {}
for lot in lots:
    kinds[lot] = kinds.get(lot, 0) + 1
print(kinds)
print()


# [P-4] (4/60) 결석한 친구의 키는 0cm 가 아니다
heights = ["150", "", "148", "152", ""]
zero = [0.0 if h == "" else float(h) for h in heights]
print("0 채우기:", sum(zero) / len(zero))
ok = [float(h) for h in heights if h != ""]
print("빈 칸 빼기:", sum(ok) / len(ok))
print()


# [P-5] (5/60) 평균에서 너무 먼 체온 찾기
temps = [36.5, 36.6, 36.4, 36.5, 38.9, 36.6]
avg = sum(temps) / len(temps)
spread = sum(abs(t - avg) for t in temps) / len(temps)
print("평균", round(avg, 2), "/ 흔들림", round(spread, 2))
print([t for t in temps if abs(t - avg) > 2 * spread])
print()


# [P-6] (6/60) 간식 가격 두 배로
prices = [1000, 1500, 2000]
print(prices * 2)
arr = np.array(prices)
print(arr * 2)
print()


# [P-7] (7/60) 깃발 간격 vs 똑같이 나누기
print(np.arange(0, 10, 2))
print(np.linspace(0, 1, 5))
print()


# [P-8] (8/60) 정수로 바꾸면 버려진다
raw = np.array([1.7, 2.3, 3.9])
print("astype(int):", raw.astype(int))
print("반올림:", np.round(raw).astype(int))
print()


# [P-9] (9/60) 손 든 친구만 나와요
cur = np.array([15, 18, 62, 17, 64])
print(cur > 50)
print(cur[cur > 50])
print((cur > 50).sum())
print()


# [P-10] (10/60) 과목별 평균, 학생별 평균
scores = np.array([[80, 90],
                   [60, 70],
                   [70, 80]])
print(scores.shape)
print(scores.mean(axis=0))
print(scores.mean(axis=1))
print()


# [P-11] (11/60) 빈 칸 있는 파일 읽기
path = "data/11_hydraulic_cooler.csv"
cool = np.genfromtxt(path, delimiter=",", skip_header=1, encoding="utf-8-sig")
print(cool.shape)
print()


# [P-12] (12/60) nan 은 == 로 못 센다
vib = np.array([0.52, np.nan, 0.55, np.nan, 0.51])
print("== 로 세기:", (vib == np.nan).sum())
print("isnan 으로 세기:", np.isnan(vib).sum())
print()


# [P-13] (13/60) 빈 칸 빼고 평균 내기
vib = np.array([2.0, np.nan, 4.0, np.nan, 6.0])
print("그냥 mean:", vib.mean())
print("nanmean:", np.nanmean(vib))
print()


# [P-14] (14/60) Z 점수로 튀는 값 찾기
ct = np.array([20, 21, 20, 22, 21, 20, 21, 22, 20, 60])
z = (ct - ct.mean()) / ct.std()
print(np.round(z, 2))
print(ct[np.abs(z) > 2])
print()


# [P-15] (15/60) 차분으로 갑자기 변한 순간 찾기
oil = np.array([36.4, 38.9, 57.8, 57.8, 57.9])
gap = np.diff(oil)
print(gap)
print(gap.argmax())
print()

# [P-16] (16/60) 표를 열고 크기 보기
df = pd.read_csv("data/12_metro_compressor.csv", encoding="utf-8-sig")
print(df.shape)
print()


# [P-17] (17/60) 열 하나만 꺼내기
snack = pd.DataFrame({
    "이름": ["하나", "두리", "세찬"],
    "간식": ["초콜릿", "젤리", "초콜릿"],
    "개수": [3, 5, 7],
})
print(snack["개수"].tolist())
print(snack["개수"].sum())
print()


# [P-18] (18/60) 글자 칸은 세기
state = pd.Series(["가동", "정지", "정지", "가동", "정지"])
print(state.value_counts().to_dict())
print()


# [P-19] (19/60) 빈 칸 세기
temp = pd.DataFrame({
    "이름": ["하나", "두리", "세찬", "네모"],
    "체온": [36.5, None, 36.8, None],
    "키": [130, 128, None, 135],
})
print(temp.isna().sum().to_dict())
print()


# [P-20] (20/60) 번호표 없이 저장하기
kids = pd.DataFrame({"이름": ["하나", "두리", "세찬"], "키": [130, 128, 141]})
kids.to_csv("outputs/점검문제/P-20.csv", encoding="utf-8-sig", index=False)
back = pd.read_csv("outputs/점검문제/P-20.csv", encoding="utf-8-sig")
print(back.shape, list(back.columns))
print()


# [P-21] (21/60) 이름표로 칸 하나 꺼내기 (loc)
kids = pd.DataFrame({"이름": ["하나", "두리", "세찬"], "키": [130, 128, 141]})
print(kids.loc[1, "키"])
print()


# [P-22] (22/60) 자리로 맨 뒤 줄 꺼내기 (iloc)
kids = pd.DataFrame({"이름": ["하나", "두리", "세찬"], "키": [130, 128, 141]})
print(kids.iloc[-1]["이름"])
print()


# [P-23] (23/60) 조건에 맞는 줄만 고르기
kids = pd.DataFrame({"이름": ["하나", "두리", "세찬", "네모"], "키": [130, 128, 141, 135]})
tall = kids[kids["키"] > 132]
print(tall["이름"].tolist())
print()


# [P-24] (24/60) 큰 순서로 줄 세우기
kids = pd.DataFrame({"이름": ["하나", "두리", "세찬", "네모"], "키": [130, 128, 141, 135]})
ranked = kids.sort_values("키", ascending=False)
print(ranked["이름"].tolist())
print()


# [P-25] (25/60) 번호로 짝 맞춰 붙이기 (merge)
log = pd.DataFrame({"번호": [1, 2, 1, 3], "간식": ["초콜릿", "젤리", "사탕", "젤리"]})
roster = pd.DataFrame({"번호": [1, 2, 3], "모둠": ["해님", "달님", "별님"]})
joined = pd.merge(log, roster, on="번호", how="left")
print(joined["모둠"].tolist())
print()


# [P-26] (26/60) 값마다 비율로 세기
cooler = pd.Series(["정상", "정상", "고장", "정상"])
print(cooler.value_counts(normalize=True).to_dict())
print()


# [P-27] (27/60) 학년별로 모여 평균 키
kids = pd.DataFrame({
    "학년": [1, 1, 2, 2, 2],
    "키": [120, 124, 130, 134, 126],
})
print(kids.groupby("학년")["키"].mean().to_dict())
print()


# [P-28] (28/60) 묶기만 하면 숫자가 안 나와요
kids = pd.DataFrame({
    "학년": [1, 1, 2, 2, 2],
    "키": [120, 124, 130, 134, 126],
})
print(kids.groupby("학년")["키"].max().to_dict())
print()


# [P-29] (29/60) 가로세로로 세기 (crosstab)
kids = pd.DataFrame({
    "학년": [1, 1, 2, 2, 2],
    "간식": ["초콜릿", "젤리", "초콜릿", "초콜릿", "젤리"],
})
print(pd.crosstab(kids["학년"], kids["간식"]))
print()


# [P-30] (30/60) 두 숫자가 같이 움직이나 (corr)
height = pd.Series([120, 130, 140, 150])
weight = pd.Series([25, 30, 34, 41])
print(round(height.corr(weight), 2))
print()

# [P-31] (31/60) 빈 칸 세기
df = pd.DataFrame({
    "이름": ["민수", "지아", "하준", "서연"],
    "키": [130, None, 128, None],
    "몸무게": [30, 28, None, 27],
})
print(df.isna().sum())
print()


# [P-32] (32/60) 평균은 빈 칸을 건너뛴다
s = pd.Series([10, None, 20])
print("평균:", s.mean())
print("평균을 낸 개수:", s.count())
print()


# [P-33] (33/60) 빈 칸은 == 로 못 찾는다
s = pd.Series([10, None, 20, None])
print("빈 칸 수:", s.isna().sum())
print()


# [P-34] (34/60) 999 로 숨은 빈 칸 꺼내기
P = "data/15_사출성형_로그.csv"
log = pd.read_csv(P, encoding="utf-8-sig")
clean = pd.read_csv(P, encoding="utf-8-sig", na_values={"배럴온도": [999]})
print("배럴온도 빈 칸:", log["배럴온도"].isna().sum(), "->", clean["배럴온도"].isna().sum())
print("배럴온도 평균:", round(log["배럴온도"].mean(), 2), "->", round(clean["배럴온도"].mean(), 2))
print()


# [P-35] (35/60) 빈 칸을 중앙값으로 채우기
s = pd.Series([130, None, 128, 132])
print(s.fillna(s.median()).tolist())
print()


# [P-36] (36/60) 줄 세워 4등분하기
s = pd.Series([18, 19, 20, 21, 22, 95])
print("Q1:", s.quantile(0.25))
print("중앙값:", s.quantile(0.5))
print("Q3:", s.quantile(0.75))
print()


# [P-37] (37/60) IQR 로 위 경계 만들기
q1, q3 = 19.25, 21.75
iqr = q3 - q1
print("위 경계:", q3 + 1.5 * iqr)
print()


# [P-38] (38/60) 경계 밖 값 찾기
s = pd.Series([18, 19, 20, 21, 22, 95])
lo, hi = 15.5, 25.5
far = (s < lo) | (s > hi)
print(s[far].tolist())
print()


# [P-39] (39/60) clip 으로 눌러 담기
s = pd.Series([18, 19, 20, 21, 22, 95])
hi = 25.5
print(s.clip(upper=hi).tolist())
print()


# [P-40] (40/60) 두 번 적힌 줄 찾고 지우기
df = pd.DataFrame({
    "이름": ["민수", "지아", "민수", "하준"],
    "키": [130, 125, 130, 128],
})
print("중복 줄:", df.duplicated().sum())
print("지운 뒤:", df.drop_duplicates().shape)
print()

# [P-41] (41/60) 첫 선 그래프 - 점 잇기
plt.close("all")
x = [1, 2, 3, 4, 5]
temp = [855, 857, 860, 862, 865]

plt.plot(x, temp)

plt.title("가마 온도 5회 측정")
plt.savefig("outputs/점검문제/P-41.png", dpi=100, bbox_inches="tight")
# ── 확인용 (지우지 마세요) ──
lines = plt.gca().get_lines()
print("선 개수:", len(lines))
print("점 개수:", len(lines[0].get_xdata()) if lines else 0)
plt.show()
print()


# [P-42] (42/60) 이름표와 안내 쪽지
plt.close("all")
day = [1, 2, 3]
team1 = [10, 20, 15]
team2 = [12, 18, 22]
plt.plot(day, team1, label="1모둠")

plt.plot(day, team2, label="2모둠")
plt.legend()

plt.title("모둠별 점수")
plt.savefig("outputs/점검문제/P-42.png", dpi=100, bbox_inches="tight")
# ── 확인용 (지우지 마세요) ──
ax = plt.gca()
print("선 개수:", len(ax.get_lines()))
print("범례:", [t.get_text() for t in ax.get_legend().get_texts()] if ax.get_legend() else "없음")
plt.show()
print()


# [P-43] (43/60) 반별 간식 막대
plt.close("all")
classes = ["1반", "2반", "3반"]
snacks = [12, 7, 9]

plt.bar(classes, snacks)

plt.title("반별 간식 개수")
plt.ylabel("개수")
plt.savefig("outputs/점검문제/P-43.png", dpi=100, bbox_inches="tight")
# ── 확인용 (지우지 마세요) ──
bars = plt.gca().patches
print("막대 개수:", len(bars))
print("막대 높이:", [int(b.get_height()) for b in bars])
plt.show()
print()


# [P-44] (44/60) 키 줄 세우기 - 히스토그램
plt.close("all")
heights = [141, 143, 146, 147, 148, 149, 151, 152, 154, 158]

plt.hist(heights, bins=4)

plt.title("반 친구 키 분포")
plt.xlabel("키(cm)")
plt.ylabel("사람 수")
plt.savefig("outputs/점검문제/P-44.png", dpi=100, bbox_inches="tight")
# ── 확인용 (지우지 마세요) ──
bars = plt.gca().patches
print("칸 개수:", len(bars))
print("칸별 사람 수:", [int(b.get_height()) for b in bars])
plt.show()
print()


# [P-45] (45/60) 키와 달리기 - 산점도와 기준선
plt.close("all")
height = [140, 145, 150, 155, 160]
record = [9.8, 9.5, 9.1, 8.8, 8.4]

plt.scatter(height, record)
plt.axhline(y=9.0, color="red", linestyle="--")

plt.xlabel("키(cm)")
plt.ylabel("50m 기록(초)")
plt.savefig("outputs/점검문제/P-45.png", dpi=100, bbox_inches="tight")
# ── 확인용 (지우지 마세요) ──
ax = plt.gca()
print("점 개수:", len(ax.collections[0].get_offsets()) if ax.collections else 0)
print("가로선 개수:", len(ax.get_lines()))
plt.show()
print()


# [P-46] (46/60) 그림 없이 칸별 개수 세기
data = [1, 2, 2, 3, 3, 3]

counts, edges = np.histogram(data, bins=3)
print(counts.tolist())
print()


# [P-47] (47/60) 다섯 숫자 상자 그림
plt.close("all")
scores = pd.Series([60, 65, 70, 72, 75, 78, 80, 20])

print("중앙값:", scores.median())
plt.boxplot([scores.values])

plt.title("수학 점수 박스플롯")
plt.savefig("outputs/점검문제/P-47.png", dpi=100, bbox_inches="tight")
# ── 확인용 (지우지 마세요) ──
dots = sum(len(l.get_ydata()) for l in plt.gca().get_lines() if l.get_marker() == "o")
print("수염 밖 점:", dots, "개")
plt.show()
print()


# [P-48] (48/60) 몇 개인가, 몇 %인가
df = pd.DataFrame({
    "반": ["1반", "1반", "1반", "1반", "2반", "2반"],
    "안경": [True, False, False, False, True, False],
})
print("개수:", df.groupby("반")["안경"].sum().to_dict())

print("비율:", (df.groupby("반")["안경"].mean() * 100).to_dict())
print()


# [P-49] (49/60) 상관 표에서 글자 열 빼기
df = pd.DataFrame({
    "온도": [1, 2, 3, 4],
    "출력": [8, 6, 4, 2],
    "라인": ["주간", "야간", "주간", "야간"],
})
# print(df.corr())   <- 앞의 # 를 지우고 돌려 보세요. ValueError 가 납니다. 다시 # 를 붙이세요.

print(df.corr(numeric_only=True))
print()


# [P-50] (50/60) 칸마다 제목 달기
plt.close("all")
fig, axes = plt.subplots(1, 2, figsize=(8, 3))
axes[0].bar(["주간", "야간"], [7, 3])
axes[1].hist([1, 2, 2, 3, 3, 3], bins=3)

axes[0].set_title("라인별 이상 건수")
axes[1].set_title("값 분포")

fig.tight_layout()
fig.savefig("outputs/점검문제/P-50.png", dpi=100, bbox_inches="tight")
# ── 확인용 (지우지 마세요) ──
print("칸 개수:", len(fig.axes))
print("칸 제목:", [a.get_title() for a in fig.axes])
plt.show()
print()


# [P-51] (51/60) 처음 보는 표 훑기
raw = pd.read_csv("data/19_열처리_공정.csv", encoding="utf-8-sig")

print("크기:", raw.shape)
print("빈 칸:", raw.isna().sum().sum())
print()


# [P-52] (52/60) 두 번 적힌 줄 지우기
df = pd.DataFrame({
    "이름": ["민준", "서연", "민준", "지우"],
    "체온": [36.5, 36.8, 36.5, 37.9],
})
print("지우기 전:", len(df))

print("지운 뒤:", len(df.drop_duplicates()))
print()


# [P-53] (53/60) 빈 칸을 가운데 값으로 채우기
temps = pd.Series([36.5, None, 36.8, 37.0, None])
print("빈 칸:", temps.isna().sum())

filled = temps.fillna(temps.median())
print(filled.tolist())
print()


# [P-54] (54/60) 두 조건 묶기 - 괄호
df = pd.DataFrame({
    "마모": [100, 220, 250, 180],
    "토크": [50.5, 40.2, 50.1, 60.3],
})
# picked = df["마모"] > 200 & df["토크"] > 45   <- 앞의 # 를 지우고 돌려 보세요. TypeError 가 납니다.

picked = (df["마모"] > 200) & (df["토크"] > 45)
print(picked.tolist())
print()


# [P-55] (55/60) 정제 -> 집계 -> 그래프 한 장
plt.close("all")
df = pd.DataFrame({
    "번호": [1, 2, 3, 4, 5, 6, 6],
    "구간": ["앞", "앞", "앞", "뒤", "뒤", "뒤", "뒤"],
    "판정": [0, 0, 1, 1, 0, 1, 1],
})
# 1단계 정제: 두 번 적힌 줄 지우기
clean = df.drop_duplicates()
print("중복 지운 뒤:", len(clean), "줄")
# 2단계 집계: 구간별 이상(판정 1) 건수
counts = pd.Series(dtype=int)   # 아래 TODO 에서 바꿉니다

counts = clean.groupby("구간")["판정"].sum()

print(counts.to_dict())
# 3단계 그래프
plt.bar(counts.index, counts.values)
plt.title("구간별 이상 건수")
plt.savefig("outputs/점검문제/P-55.png", dpi=100, bbox_inches="tight")
# ── 확인용 (지우지 마세요) ──
print("막대 높이:", [int(b.get_height()) for b in plt.gca().patches])
plt.show()
print()


# [P-56] (56/60) 줄을 섞으면 사라지는 것
answer = "③"
print("답:", answer)
print()


# [P-57] (57/60) 글자를 진짜 시각으로 바꾸기
ts = pd.DataFrame({"timestamp": ["2024-03-01 07:00:00", "2024-03-01 08:00:00"]})
ts["timestamp"] = pd.to_datetime(ts["timestamp"])
print("시:", ts["timestamp"].dt.hour.tolist())
print()


# [P-58] (58/60) 빈칸 0개면 빠진 시각도 0개일까
answer = "②"
print("답:", answer)
print()


# [P-59] (59/60) 빈칸 있는 줄을 지우면
answer = "③"
print("답:", answer)
print()


# [P-60] (60/60) 엔진이 바뀌는 자리의 가짜 변화
cm = pd.DataFrame({
    "unit_nr": [1, 1, 2, 2, 3, 3, 4, 4, 5, 5],
    "s_4": [1400, 1402, 1390, 1391, 1405, 1403, 1398, 1399, 1401, 1404],
})
print("틀린 코드의 NaN:", cm["s_4"].diff().isna().sum())
change = cm.groupby("unit_nr")["s_4"].diff()
print("고친 코드의 NaN:", change.isna().sum())
print()
