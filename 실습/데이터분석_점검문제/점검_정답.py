# =====================================================================
#  데이터분석 점검 110문제 -- 정답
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

# [P-1] (1/110) 숨은 글자 떼고 읽기
path = "data/17_열처리.csv"
first = open(path, encoding="utf-8").readline().strip()
print(repr(first[:5]))
first2 = open(path, encoding="utf-8-sig").readline().strip()
print(repr(first2[:4]))
print()


# [P-2] (2/110) 체온 평균과 범위
temps = [36.5, 37.2, 36.8, 38.1, 36.9]
print(round(sum(temps) / len(temps), 2))
print(round(max(temps) - min(temps), 1))
print()


# [P-3] (3/110) 작대기 긋기로 개수 세기
lots = ["로트A", "로트B", "로트A", "로트C", "로트A"]
kinds = {}
for lot in lots:
    kinds[lot] = kinds.get(lot, 0) + 1
print(kinds)
print()


# [P-4] (4/110) 결석한 친구의 키는 0cm 가 아니다
heights = ["150", "", "148", "152", ""]
zero = [0.0 if h == "" else float(h) for h in heights]
print("0 채우기:", sum(zero) / len(zero))
ok = [float(h) for h in heights if h != ""]
print("빈 칸 빼기:", sum(ok) / len(ok))
print()


# [P-5] (5/110) 평균에서 너무 먼 체온 찾기
temps = [36.5, 36.6, 36.4, 36.5, 38.9, 36.6]
avg = sum(temps) / len(temps)
spread = sum(abs(t - avg) for t in temps) / len(temps)
print("평균", round(avg, 2), "/ 흔들림", round(spread, 2))
print([t for t in temps if abs(t - avg) > 2 * spread])
print()


# [P-6] (6/110) 간식 가격 두 배로
prices = [1000, 1500, 2000]
print(prices * 2)
arr = np.array(prices)
print(arr * 2)
print()


# [P-7] (7/110) 깃발 간격 vs 똑같이 나누기
print(np.arange(0, 10, 2))
print(np.linspace(0, 1, 5))
print()


# [P-8] (8/110) 정수로 바꾸면 버려진다
raw = np.array([1.7, 2.3, 3.9])
print("astype(int):", raw.astype(int))
print("반올림:", np.round(raw).astype(int))
print()


# [P-9] (9/110) 손 든 친구만 나와요
cur = np.array([15, 18, 62, 17, 64])
print(cur > 50)
print(cur[cur > 50])
print((cur > 50).sum())
print()


# [P-10] (10/110) 과목별 평균, 학생별 평균
scores = np.array([[80, 90],
                   [60, 70],
                   [70, 80]])
print(scores.shape)
print(scores.mean(axis=0))
print(scores.mean(axis=1))
print()


# [P-11] (11/110) 빈 칸 있는 파일 읽기
path = "data/11_hydraulic_cooler.csv"
cool = np.genfromtxt(path, delimiter=",", skip_header=1, encoding="utf-8-sig")
print(cool.shape)
print()


# [P-12] (12/110) nan 은 == 로 못 센다
vib = np.array([0.52, np.nan, 0.55, np.nan, 0.51])
print("== 로 세기:", (vib == np.nan).sum())
print("isnan 으로 세기:", np.isnan(vib).sum())
print()


# [P-13] (13/110) 빈 칸 빼고 평균 내기
vib = np.array([2.0, np.nan, 4.0, np.nan, 6.0])
print("그냥 mean:", vib.mean())
print("nanmean:", np.nanmean(vib))
print()


# [P-14] (14/110) Z 점수로 튀는 값 찾기
ct = np.array([20, 21, 20, 22, 21, 20, 21, 22, 20, 60])
z = (ct - ct.mean()) / ct.std()
print(np.round(z, 2))
print(ct[np.abs(z) > 2])
print()


# [P-15] (15/110) 차분으로 갑자기 변한 순간 찾기
oil = np.array([36.4, 38.9, 57.8, 57.8, 57.9])
gap = np.diff(oil)
print(gap)
print(gap.argmax())
print()

# [P-16] (16/110) 표를 열고 크기 보기
df = pd.read_csv("data/12_metro_compressor.csv", encoding="utf-8-sig")
print(df.shape)
print()


# [P-17] (17/110) 열 하나만 꺼내기
snack = pd.DataFrame({
    "이름": ["하나", "두리", "세찬"],
    "간식": ["초콜릿", "젤리", "초콜릿"],
    "개수": [3, 5, 7],
})
print(snack["개수"].tolist())
print(snack["개수"].sum())
print()


# [P-18] (18/110) 글자 칸은 세기
state = pd.Series(["가동", "정지", "정지", "가동", "정지"])
print(state.value_counts().to_dict())
print()


# [P-19] (19/110) 빈 칸 세기
temp = pd.DataFrame({
    "이름": ["하나", "두리", "세찬", "네모"],
    "체온": [36.5, None, 36.8, None],
    "키": [130, 128, None, 135],
})
print(temp.isna().sum().to_dict())
print()


# [P-20] (20/110) 번호표 없이 저장하기
kids = pd.DataFrame({"이름": ["하나", "두리", "세찬"], "키": [130, 128, 141]})
kids.to_csv("outputs/점검문제/P-20.csv", encoding="utf-8-sig", index=False)
back = pd.read_csv("outputs/점검문제/P-20.csv", encoding="utf-8-sig")
print(back.shape, list(back.columns))
print()


# [P-21] (21/110) 이름표로 칸 하나 꺼내기 (loc)
kids = pd.DataFrame({"이름": ["하나", "두리", "세찬"], "키": [130, 128, 141]})
print(kids.loc[1, "키"])
print()


# [P-22] (22/110) 자리로 맨 뒤 줄 꺼내기 (iloc)
kids = pd.DataFrame({"이름": ["하나", "두리", "세찬"], "키": [130, 128, 141]})
print(kids.iloc[-1]["이름"])
print()


# [P-23] (23/110) 조건에 맞는 줄만 고르기
kids = pd.DataFrame({"이름": ["하나", "두리", "세찬", "네모"], "키": [130, 128, 141, 135]})
tall = kids[kids["키"] > 132]
print(tall["이름"].tolist())
print()


# [P-24] (24/110) 큰 순서로 줄 세우기
kids = pd.DataFrame({"이름": ["하나", "두리", "세찬", "네모"], "키": [130, 128, 141, 135]})
ranked = kids.sort_values("키", ascending=False)
print(ranked["이름"].tolist())
print()


# [P-25] (25/110) 번호로 짝 맞춰 붙이기 (merge)
log = pd.DataFrame({"번호": [1, 2, 1, 3], "간식": ["초콜릿", "젤리", "사탕", "젤리"]})
roster = pd.DataFrame({"번호": [1, 2, 3], "모둠": ["해님", "달님", "별님"]})
joined = pd.merge(log, roster, on="번호", how="left")
print(joined["모둠"].tolist())
print()


# [P-26] (26/110) 값마다 비율로 세기
cooler = pd.Series(["정상", "정상", "고장", "정상"])
print(cooler.value_counts(normalize=True).to_dict())
print()


# [P-27] (27/110) 학년별로 모여 평균 키
kids = pd.DataFrame({
    "학년": [1, 1, 2, 2, 2],
    "키": [120, 124, 130, 134, 126],
})
print(kids.groupby("학년")["키"].mean().to_dict())
print()


# [P-28] (28/110) 묶기만 하면 숫자가 안 나와요
kids = pd.DataFrame({
    "학년": [1, 1, 2, 2, 2],
    "키": [120, 124, 130, 134, 126],
})
print(kids.groupby("학년")["키"].max().to_dict())
print()


# [P-29] (29/110) 가로세로로 세기 (crosstab)
kids = pd.DataFrame({
    "학년": [1, 1, 2, 2, 2],
    "간식": ["초콜릿", "젤리", "초콜릿", "초콜릿", "젤리"],
})
print(pd.crosstab(kids["학년"], kids["간식"]))
print()


# [P-30] (30/110) 두 숫자가 같이 움직이나 (corr)
height = pd.Series([120, 130, 140, 150])
weight = pd.Series([25, 30, 34, 41])
print(round(height.corr(weight), 2))
print()

# [P-31] (31/110) 빈 칸 세기
df = pd.DataFrame({
    "이름": ["민수", "지아", "하준", "서연"],
    "키": [130, None, 128, None],
    "몸무게": [30, 28, None, 27],
})
print(df.isna().sum())
print()


# [P-32] (32/110) 평균은 빈 칸을 건너뛴다
s = pd.Series([10, None, 20])
print("평균:", s.mean())
print("평균을 낸 개수:", s.count())
print()


# [P-33] (33/110) 빈 칸은 == 로 못 찾는다
s = pd.Series([10, None, 20, None])
print("빈 칸 수:", s.isna().sum())
print()


# [P-34] (34/110) 999 로 숨은 빈 칸 꺼내기
P = "data/15_사출성형_로그.csv"
log = pd.read_csv(P, encoding="utf-8-sig")
clean = pd.read_csv(P, encoding="utf-8-sig", na_values={"배럴온도": [999]})
print("배럴온도 빈 칸:", log["배럴온도"].isna().sum(), "->", clean["배럴온도"].isna().sum())
print("배럴온도 평균:", round(log["배럴온도"].mean(), 2), "->", round(clean["배럴온도"].mean(), 2))
print()


# [P-35] (35/110) 빈 칸을 중앙값으로 채우기
s = pd.Series([130, None, 128, 132])
print(s.fillna(s.median()).tolist())
print()


# [P-36] (36/110) 줄 세워 4등분하기
s = pd.Series([18, 19, 20, 21, 22, 95])
print("Q1:", s.quantile(0.25))
print("중앙값:", s.quantile(0.5))
print("Q3:", s.quantile(0.75))
print()


# [P-37] (37/110) IQR 로 위 경계 만들기
q1, q3 = 19.25, 21.75
iqr = q3 - q1
print("위 경계:", q3 + 1.5 * iqr)
print()


# [P-38] (38/110) 경계 밖 값 찾기
s = pd.Series([18, 19, 20, 21, 22, 95])
lo, hi = 15.5, 25.5
far = (s < lo) | (s > hi)
print(s[far].tolist())
print()


# [P-39] (39/110) clip 으로 눌러 담기
s = pd.Series([18, 19, 20, 21, 22, 95])
hi = 25.5
print(s.clip(upper=hi).tolist())
print()


# [P-40] (40/110) 두 번 적힌 줄 찾고 지우기
df = pd.DataFrame({
    "이름": ["민수", "지아", "민수", "하준"],
    "키": [130, 125, 130, 128],
})
print("중복 줄:", df.duplicated().sum())
print("지운 뒤:", df.drop_duplicates().shape)
print()

# [P-41] (41/110) 첫 선 그래프 - 점 잇기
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


# [P-42] (42/110) 이름표와 안내 쪽지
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


# [P-43] (43/110) 반별 간식 막대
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


# [P-44] (44/110) 키 줄 세우기 - 히스토그램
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


# [P-45] (45/110) 키와 달리기 - 산점도와 기준선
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


# [P-46] (46/110) 그림 없이 칸별 개수 세기
data = [1, 2, 2, 3, 3, 3]

counts, edges = np.histogram(data, bins=3)
print(counts.tolist())
print()


# [P-47] (47/110) 다섯 숫자 상자 그림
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


# [P-48] (48/110) 몇 개인가, 몇 %인가
df = pd.DataFrame({
    "반": ["1반", "1반", "1반", "1반", "2반", "2반"],
    "안경": [True, False, False, False, True, False],
})
print("개수:", df.groupby("반")["안경"].sum().to_dict())

print("비율:", (df.groupby("반")["안경"].mean() * 100).to_dict())
print()


# [P-49] (49/110) 상관 표에서 글자 열 빼기
df = pd.DataFrame({
    "온도": [1, 2, 3, 4],
    "출력": [8, 6, 4, 2],
    "라인": ["주간", "야간", "주간", "야간"],
})
# print(df.corr())   <- 앞의 # 를 지우고 돌려 보세요. ValueError 가 납니다. 다시 # 를 붙이세요.

print(df.corr(numeric_only=True))
print()


# [P-50] (50/110) 칸마다 제목 달기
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


# [P-51] (51/110) 처음 보는 표 훑기
raw = pd.read_csv("data/19_열처리_공정.csv", encoding="utf-8-sig")

print("크기:", raw.shape)
print("빈 칸:", raw.isna().sum().sum())
print()


# [P-52] (52/110) 두 번 적힌 줄 지우기
df = pd.DataFrame({
    "이름": ["민준", "서연", "민준", "지우"],
    "체온": [36.5, 36.8, 36.5, 37.9],
})
print("지우기 전:", len(df))

print("지운 뒤:", len(df.drop_duplicates()))
print()


# [P-53] (53/110) 빈 칸을 가운데 값으로 채우기
temps = pd.Series([36.5, None, 36.8, 37.0, None])
print("빈 칸:", temps.isna().sum())

filled = temps.fillna(temps.median())
print(filled.tolist())
print()


# [P-54] (54/110) 두 조건 묶기 - 괄호
df = pd.DataFrame({
    "마모": [100, 220, 250, 180],
    "토크": [50.5, 40.2, 50.1, 60.3],
})
# picked = df["마모"] > 200 & df["토크"] > 45   <- 앞의 # 를 지우고 돌려 보세요. TypeError 가 납니다.

picked = (df["마모"] > 200) & (df["토크"] > 45)
print(picked.tolist())
print()


# [P-55] (55/110) 정제 -> 집계 -> 그래프 한 장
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


# [P-56] (56/110) 줄을 섞으면 사라지는 것
answer = "③"
print("답:", answer)
print()


# [P-57] (57/110) 글자를 진짜 시각으로 바꾸기
ts = pd.DataFrame({"timestamp": ["2024-03-01 07:00:00", "2024-03-01 08:00:00"]})
ts["timestamp"] = pd.to_datetime(ts["timestamp"])
print("시:", ts["timestamp"].dt.hour.tolist())
print()


# [P-58] (58/110) 빈칸 0개면 빠진 시각도 0개일까
answer = "②"
print("답:", answer)
print()


# [P-59] (59/110) 빈칸 있는 줄을 지우면
answer = "③"
print("답:", answer)
print()


# [P-60] (60/110) 엔진이 바뀌는 자리의 가짜 변화
cm = pd.DataFrame({
    "unit_nr": [1, 1, 2, 2, 3, 3, 4, 4, 5, 5],
    "s_4": [1400, 1402, 1390, 1391, 1405, 1403, 1398, 1399, 1401, 1404],
})
print("틀린 코드의 NaN:", cm["s_4"].diff().isna().sum())
change = cm.groupby("unit_nr")["s_4"].diff()
print("고친 코드의 NaN:", change.isna().sum())
print()


# [P-61] (61/110) 이동평균 창을 키우면
answer = "③"
print("답:", answer)
print()


# [P-62] (62/110) 흔들림 재기
s_3 = pd.Series([10, 11, 12, 20, 5])
print(s_3.rolling(3).std().round(2).tolist())
print()


# [P-63] (63/110) 급해진 걸까, 흔들리는 걸까
answer = "①"
print("답:", answer)
print()


# [P-64] (64/110) 주기가 있다고 말하기 전에
answer = "④"
print("답:", answer)
print()


# [P-65] (65/110) 추세를 빼도 남는 짝
answer = "①"
print("답:", answer)
print()


# [P-66] (66/110) 기준 주기 찾기
answer = "③"
print("답:", answer)
print()


# [P-67] (67/110) 1분씩 묶어 평균 내기
times = pd.date_range("2024-03-01 09:00:00", periods=12, freq="10s")
s = pd.Series(range(12), index=times)
one_min = s.resample("1min").mean()
print(one_min.tolist())
print()


# [P-68] (68/110) 빈칸 채우는 두 방법
answer = "①"
print("답:", answer)
print()


# [P-69] (69/110) 채웠는데 왜 그대로일까
answer = "②"
print("답:", answer)
print()


# [P-70] (70/110) 긴 빈칸의 정체
answer = "④"
print("답:", answer)
print()


# [P-71] (71/110) 값이 뚝 떨어진 까닭
answer = "④"
print("답:", answer)
print()


# [P-72] (72/110) 어느 센서가 더 흔들릴까
calm = pd.Series([10, 10, 10, 10, 10])
shaky = pd.Series([10, 14, 8, 15, 9])
print("조용한 센서:", round(calm.rolling(5).std().iloc[-1], 2))
print("흔들리는 센서:", round(shaky.rolling(5).std().iloc[-1], 2))
print()


# [P-73] (73/110) 0~1로 맞추기
x = pd.Series([640, 650, 660])
print("틀린 식:", ((x - x.min()) / x.max()).round(2).tolist())
norm = (x - x.min()) / (x.max() - x.min())
print("고친 식:", norm.tolist())
print()


# [P-74] (74/110) 비율은 무엇으로 나눴나
answer = "①"
print("답:", answer)
print()


# [P-75] (75/110) 상관을 바르게 읽기
answer = "③"
print("답:", answer)
print()


# [P-76] (76/110) 안 변하는 센서를 빼는 까닭
answer = "③"
print("답:", answer)
print()


# [P-77] (77/110) 통째로 빠진 시각 드러내기
times = pd.to_datetime(["2024-03-01 00:00", "2024-03-01 01:00", "2024-03-01 03:00"])
miss = pd.Series([10.0, 11.0, 13.0], index=times)
print("올리기 전 빈칸:", miss.isna().sum())
grid = miss.asfreq("1h")
print("올린 뒤 빈칸:", grid.isna().sum())
print()


# [P-78] (78/110) 네 구간의 화면 읽기
answer = "①"
print("답:", answer)
print()


# [P-79] (79/110) 상관 0.9의 틀린 해석
answer = "④"
print("답:", answer)
print()


# [P-80] (80/110) 새 엔진은 고장일까
answer = "②"
print("답:", answer)
print()


# [P-81] (81/110) 정답을 베끼는 열
answer = "④"
print("답:", answer)
print()


# [P-82] (82/110) 정확도 92.3%의 속임수
answer = "②"
print("답:", answer)
print()


# [P-83] (83/110) 처음 보는 문제로 채점하기
X_train, y_train = [1, 2, 3], ["정상", "정상", "이상"]
X_test, y_test = [4, 5], ["이상", "정상"]
memo = dict(zip(X_train, y_train))   # 공부한 문제의 답을 외움

def predict(X):                      # 외운 문제는 외운 답, 모르면 "정상"
    return [memo.get(x, "정상") for x in X]

def score(y, guess):                 # 맞힌 비율
    return sum(a == b for a, b in zip(y, guess)) / len(y)

print("공부한 문제:", score(y_train, predict(X_train)))
print("처음 보는 문제:", score(y_test, predict(X_test)))
print()


# [P-84] (84/110) 평균에서 몇 걸음 떨어졌나
rms = pd.Series([10, 16, 17])
center, spread, THRESHOLD = 10, 2, 3
z = ((rms - center) / spread).abs()
print("Z:", z.tolist())
print("이상:", (z > THRESHOLD).astype(int).tolist())
print()


# [P-85] (85/110) 헛맞춤 4를 읽는 법
answer = "②"
print("답:", answer)
print()


# [P-86] (86/110) 평소의 기준은 누구로
answer = "③"
print("답:", answer)
print()


# [P-87] (87/110) -1과 1을 1과 0으로
pred = np.array([1, -1, 1, 1, -1])
print((pred == -1).astype(int).tolist())
print()


# [P-88] (88/110) 임계값을 낮추면
answer = "②"
print("답:", answer)
print()


# [P-89] (89/110) 이상은 고장일까
answer = "고장이라고 단정했다. 점검을 권해야 한다"
print("답:", answer)
print()


# [P-90] (90/110) 공정한 비교
answer = "④"
print("답:", answer)
print()


# [P-91] (91/110) 30 이하면 1
df = pd.DataFrame({"RUL": [150, 45, 30, 8]})
df["failure_soon"] = (df["RUL"] <= 30).astype(int)
print(df["failure_soon"].tolist())
print()


# [P-92] (92/110) 숲이 답을 정하는 법
answer = "①"
print("답:", answer)
print()


# [P-93] (93/110) 점수가 이상하게 높은 까닭
features = ["sensor_2", "sensor_7", "sensor_15", "RUL"]
features.remove("RUL")
print(features)
print()


# [P-94] (94/110) 공짜 점수 82.8%
answer = "③"
print("답:", answer)
print()


# [P-95] (95/110) 센서 중요도 읽기
answer = "②"
print("답:", answer)
print()


# [P-96] (96/110) 놓친 고장은 어느 칸
answer = "③"
print("답:", answer)
print()


# [P-97] (97/110) 재현율 구하기
tp, fn, fp = 37, 23, 15
recall = tp / (tp + fn)
print("재현율:", round(recall, 2))
print()


# [P-98] (98/110) 정확도 0.8, 재현율 0.0
answer = "①"
print("답:", answer)
print()


# [P-99] (99/110) 순서가 바뀐 채점
def recall_score(answer, guess):     # 사이킷런의 recall_score 를 흉내 낸 작은 함수
    caught = sum(a == 1 and g == 1 for a, g in zip(answer, guess))
    return round(caught / sum(answer), 2)

y_test = [1, 1, 1, 1, 0, 0]          # 정답
y_pred = [1, 1, 0, 0, 0, 1]          # 예측
print("틀린 재현율:", recall_score(y_pred, y_test))
print("진짜 재현율:", recall_score(y_test, y_pred))
print()


# [P-100] (100/110) 손해가 적은 임계값
answer = "②"
print("답:", answer)
print()


# [P-101] (101/110) 빠진 것은 무엇
answer = "④"
print("답:", answer)
print()


# [P-102] (102/110) 회귀의 정답 열 고르기
engines = pd.DataFrame({"s2": [641.8, 643.1], "failure_soon": [0, 1], "RUL": [120, 15]})
y_rul = engines["RUL"]
print(y_rul.tolist())
print()


# [P-103] (103/110) 길게 본 예측
answer = "②"
print("답:", answer)
print()


# [P-104] (104/110) MAE는 약속일까
answer = "MAE 는 평균일 뿐 보장이 아니다"
print("답:", answer)
print()


# [P-105] (105/110) 본 문제와 새 문제
answer = "④"
print("답:", answer)
print()


# [P-106] (106/110) 브랜치를 쓰는 까닭
answer = "②"
print("답:", answer)
print()


# [P-107] (107/110) 만들고 바로 옮겨 가기
answer = "-b"
print("답:", answer)
print()


# [P-108] (108/110) push 가 거절됐을 때
answer = "④"
print("답:", answer)
print()


# [P-109] (109/110) origin 과 upstream
answer = "①"
print("답:", answer)
print()


# [P-110] (110/110) 충돌을 다 풀었을까
answer = "③"
print("답:", answer)
print()
