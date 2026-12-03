# =====================================================================
#  데이터분석 점검 55문제 -- 정답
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

# [P-1] (1/55) 첫 칸 이름표에 붙은 숨은 글자
import csv
path = "data/17_열처리.csv"
with open(path, encoding="utf-8") as f:
    names = f.readline().strip().split(",")
print("utf-8 첫 칸:", repr(names[0]))
print("측정시각 찾기:", "측정시각" in names)
with open(path, encoding="utf-8-sig") as f:
    r = csv.reader(f)
    header = next(r)
    rows = list(r)
print("utf-8-sig 첫 칸:", repr(header[0]))
print("측정시각 찾기:", "측정시각" in header)
print("열", len(header), "개 / 줄", len(rows), "개")
print()


# [P-2] (2/55) 곱셈 하나로 빠진 줄 찾기
import csv
with open("data/17_열처리.csv", encoding="utf-8-sig") as f:
    r = csv.reader(f)
    next(r)
    rows = list(r)
counts = {}
for row in rows:
    counts[row[1]] = counts.get(row[1], 0) + 1
print(counts)
times = set(row[0] for row in rows)
print("시각", len(times), "x 배치", len(counts), "=", len(times) * len(counts), "/ 실제", len(rows))
times_c = set(row[0] for row in rows if row[1] == "로트C")
print("로트C 에 없는 시각:", sorted(times - times_c))
print()


# [P-3] (3/55) 평균은 비슷한데 흔들림은 두 배
import csv
with open("data/17_열처리.csv", encoding="utf-8-sig") as f:
    r = csv.reader(f)
    next(r)
    rows = list(r)


def stat(values):
    m = sum(values) / len(values)
    return {"개수": len(values), "평균": round(m, 2),
            "범위": round(max(values) - min(values), 2),
            "흔들림": round(sum(abs(v - m) for v in values) / len(values), 2)}


total = 0
for lot in ("로트A", "로트B", "로트C"):
    s = stat([float(row[2]) for row in rows if row[1] == lot])
    print(lot, s)
    total += s["개수"]
print("검산:", total, "/", len(rows))
print()


# [P-4] (4/55) 함정 확인 - 빈 칸을 0 으로 채우면
import csv
with open("data/17_열처리_공정.csv", encoding="utf-8-sig") as f:
    r = csv.reader(f)
    next(r)
    dirty = list(r)
op = [0.0 if row[4] == "" else float(row[4]) for row in dirty]
print("0 채우기:", round(sum(op) / len(op), 2), "/", len(op), "개로 나눔")
op_skip = [float(row[4]) for row in dirty if row[4] != ""]
blank = len(dirty) - len(op_skip)
print("빈 칸 빼기:", round(sum(op_skip) / len(op_skip), 2), "/", len(op_skip), "개로 나눔")
print("검산:", len(op_skip), "+", blank, "=", len(dirty))
print("이유: 0 을 더해도 합은 그대로인데 나누는 개수만 늘어서")
print()


# [P-5] (5/55) 평균에서 너무 먼 줄 찾기
import csv
with open("data/17_열처리.csv", encoding="utf-8-sig") as f:
    r = csv.reader(f)
    next(r)
    rows = list(r)
temps = [float(row[2]) for row in rows]
avg = sum(temps) / len(temps)
spread = sum(abs(t - avg) for t in temps) / len(temps)
print("평균", round(avg, 2), "/ 흔들림", round(spread, 2))
for k in (2, 3):
    far = [row for row in rows if abs(float(row[2]) - avg) > k * spread]
    print(k, "배 초과:", len(far), "건")
    for row in far:
        print("   ", row[1], row[0], row[2], row[5])
print()


# [P-6] (6/55) 리스트는 이어 붙이고, 배열은 계산한다
temps = [30, 30, 31, 29]
arr = np.array(temps)
print(temps * 2)
print(arr * 2)
print(arr * 1.8 + 32)
a = np.arange(0, 12, 3)
b = np.linspace(0, 12, 5)
print(a, len(a), a.dtype)
print(b, len(b), b.dtype)
print()


# [P-7] (7/55) 함정 확인 - 정수로 만들었더니 값이 깎였다
raw = np.array([1.7, -1.7, 2.3, 3.9, 2.5])
ints = np.array([0, 0, 0, 0, 0])
for i in range(5):
    ints[i] = raw[i]
print("넣은 결과:", ints)
print("astype(int):", raw.astype(int))
box = np.zeros(5)
for i in range(5):
    box[i] = raw[i]
print("소수 그릇:", box)
print("반올림 정수:", np.round(raw).astype(int))
print("이유: 정수 배열에 넣거나 astype(int) 하면 소수점 아래를 버린다")
print()


# [P-8] (8/55) 접었다 폈다 - 모양 바꾸기
seq = np.arange(12)
box = seq.reshape(3, 4)
print(box)
print(box.shape, box.ndim, box.size, box.dtype)
print(seq.reshape(-1, 2).shape)
print(box.flatten())
print("원본 그대로:", seq.shape)
try:
    seq.reshape(5, 3)
except ValueError as e:
    print("ValueError:", e)
print()


# [P-9] (9/55) 전류가 튄 줄 고르기
mct = np.loadtxt("data/10_mct_tool.csv", delimiter=",", skiprows=1,
                 usecols=(1, 2, 3, 4, 5), encoding="utf-8-sig")
print(mct.shape)
cur = mct[:, 2]
rpm = mct[:, 3]
tq = mct[:, 4]
print("전류 50 초과:", (cur > 50).sum(), "개 / 비율", (cur > 50).mean())
print("몇 번째 줄:", np.where(cur > 50)[0])
print("둘 다:", ((cur > 50) & (tq > 100)).sum(), "/ 하나라도:", ((cur > 50) | (tq > 100)).sum())
print("토크 100 초과 줄의 회전수:", rpm[tq > 100], "/ 전류:", cur[tq > 100])
print()


# [P-10] (10/55) 평균 하나로 보고하면 안 되는 이유
mct = np.loadtxt("data/10_mct_tool.csv", delimiter=",", skiprows=1,
                 usecols=(1, 2, 3, 4, 5), encoding="utf-8-sig")
tq = mct[:, 4]
print("토크 평균:", round(tq.mean(), 2), "/ 중앙값:", np.median(tq))
print("큰 값 5개:", np.sort(tq)[-5:])
print("표준편차 ddof=0:", round(tq.std(), 4), "/ ddof=1:", round(tq.std(ddof=1), 4))
down = mct.mean(axis=0)
print("열별 평균", len(down), "개:", np.round(down, 2).tolist())
print("검산:", round(mct[:, 0].sum() / len(mct), 2))
print()


# [P-11] (11/55) 빈 칸 있는 파일 읽고 표 합치기
path = "data/11_hydraulic_cooler.csv"
cool = np.genfromtxt(path, delimiter=",", skip_header=1, encoding="utf-8-sig")
print(cool.shape)
print("열별 빈 칸:", np.isnan(cool).sum(axis=0))
vib = cool[:, 2]
eff = cool[:, 3]
print("column_stack:", np.column_stack([vib, eff]).shape)
print("vstack:", np.vstack([vib, eff]).shape)
print("hstack:", np.hstack([vib, eff]).shape)
print("빈 칸 시점:", cool[np.isnan(vib), 0].astype(int))
print()


# [P-12] (12/55) 함정 확인 - nan 은 == 로 못 찾는다
cool = np.genfromtxt("data/11_hydraulic_cooler.csv", delimiter=",",
                     skip_header=1, encoding="utf-8-sig")
vib = cool[:, 2]
print("진동 평균:", vib.mean())
print("빈 칸 수:", (vib == np.nan).sum())
print("0.6 미만 + 0.6 이상:", (vib < 0.6).sum() + (vib >= 0.6).sum())
alive = (~np.isnan(vib)).sum()
print("빈 칸 수(isnan):", np.isnan(vib).sum(), "/ 성한 칸:", alive)
print("nanmean: %.4f" % np.nanmean(vib))
print("50 으로 나누면: %.4f" % (np.nansum(vib) / 50))
print("이유: nan 은 자기 자신과도 같지 않아서 == 로 비교하면 늘 False")
print()


# [P-13] (13/55) 3시그마가 놓친 값을 IQR 로 잡기
ct = np.loadtxt("data/11_diecasting_series.csv", delimiter=",",
                skiprows=1, usecols=1, encoding="utf-8-sig")
tick = np.arange(1, 51)
print("평균 %.2f / 표준편차 %.2f / 중앙값 %.2f" % (ct.mean(), ct.std(), np.median(ct)))
z = np.abs(ct - ct.mean()) / ct.std()
print("3시그마:", tick[z > 3], "/ 2시그마:", tick[z > 2])
q1, q3 = np.percentile(ct, [25, 75])
iqr = q3 - q1
low, high = q1 - 1.5 * iqr, q3 + 1.5 * iqr
print("Q1 %.2f / Q3 %.2f / IQR %.2f" % (q1, q3, iqr))
print("IQR 바깥:", tick[(ct < low) | (ct > high)])
print()


# [P-14] (14/55) 이동평균은 흐름, 차분은 순간
cool = np.genfromtxt("data/11_hydraulic_cooler.csv", delimiter=",",
                     skip_header=1, encoding="utf-8-sig")
cycle = cool[:, 0]
oil = cool[:, 1]
ma = np.convolve(oil, np.ones(5) / 5, mode="valid")
print("개수:", oil.size, "->", ma.size)
print("최댓값: %.1f -> %.2f" % (oil.max(), ma.max()))
gap = np.diff(oil)
print("차분", gap.size, "개 / 가장 크게 오름 %.1f" % gap.max(), "/ 시점", int(cycle[gap.argmax()]), "->", int(cycle[gap.argmax() + 1]))
z_raw = np.abs(oil - oil.mean()) / oil.std()
z_ma = np.abs(ma - ma.mean()) / ma.std()
print("3시그마 원본:", (z_raw > 3).sum(), "개 / 이동평균:", (z_ma > 3).sum(), "개")
print("진동 차분의 nan:", np.isnan(np.diff(cool[:, 2])).sum())
print()


# [P-15] (15/55) 심판 셋의 깃발 모으기
cool = np.genfromtxt("data/11_hydraulic_cooler.csv", delimiter=",",
                     skip_header=1, encoding="utf-8-sig")
cycle = cool[:, 0]
status = cool[:, 5]
three = np.column_stack([cool[:, 1], cool[:, 3], cool[:, 4]])
hits = np.abs((three - three.mean(axis=0)) / three.std(axis=0)) > 2
votes = hits.sum(axis=1)
print("센서별 깃발:", hits.sum(axis=0))
print("하나라도:", cycle[hits.any(axis=1)].astype(int))
print("둘 이상:", cycle[votes >= 2].astype(int))
print("셋 다:", cycle[hits.all(axis=1)].astype(int))
print("정답 칸:", cycle[status == 1].astype(int))
print()

# [P-16] (16/55) 표를 열자마자 뼈대 보기
df = pd.read_csv("data/12_metro_compressor.csv", encoding="utf-8-sig")
print("크기:", df.shape)
print("열 이름:", list(df.columns))
print("자료형:", df.dtypes.astype("str").value_counts().to_dict())
na = df.isna().sum()
print("빈 칸 있는 열:", na[na > 0].to_dict())
desc = df.describe()
print("describe 칸 수:", desc.shape[1], "/ 빠진 칸:", [c for c in df.columns if c not in desc.columns])
print()


# [P-17] (17/55) 대괄호 한 겹·두 겹과 읽을 때 고르기
df = pd.read_csv("data/12_metro_compressor.csv", encoding="utf-8-sig")
oil = df["오일온도"]
oil1 = df[["오일온도"]]
print("한 겹:", type(oil).__name__, oil.shape, "/ 두 겹:", type(oil1).__name__, oil1.shape)
raw = pd.read_csv("data/12_metro_small.csv", encoding="utf-8-sig", header=None)
print("header=None:", raw.shape, "/ 0번 줄 첫 칸:", raw.iloc[0, 0])
bytime = pd.read_csv("data/12_metro_compressor.csv", encoding="utf-8-sig", index_col="측정시각")
print("index_col:", bytime.shape, "/ 첫 이름표:", bytime.index[0])
part = pd.read_csv("data/12_metro_compressor.csv", encoding="utf-8-sig",
                   usecols=["측정시각", "오일온도"], nrows=3)
print("usecols + nrows:", part.shape, list(part.columns))
print()


# [P-18] (18/55) 오류 없이 한 칸이 된 표
semi = pd.read_csv("data/12_metro_compressor_semicolon.csv", encoding="utf-8-sig")
print("그냥 읽기:", semi.shape)
# print(semi["압축압력"].mean())   <- 돌리면 KeyError 로 멈춰서 # 로 막아 두었습니다
print("첫 열 이름:", repr(semi.columns[0]))
semi7 = pd.read_csv("data/12_metro_compressor_semicolon.csv", encoding="utf-8-sig", sep=";")
print("다시 읽기:", semi7.shape)
print(f"압축압력 평균: {semi7['압축압력'].mean():.4f}")
comma = pd.read_csv("data/12_metro_compressor.csv", encoding="utf-8-sig")
print("쉼표 파일과 같은가:", semi7.equals(comma))
print()


# [P-19] (19/55) 평균이 가운데 값의 51배
df = pd.read_csv("data/12_metro_compressor.csv", encoding="utf-8-sig")
amp = df["모터전류"]
print(f"전체 {len(amp)}개 평균 {amp.mean():.4f}A / 중앙값 {amp.median():.2f}A / 배수 {amp.mean() / amp.median():.1f}")
for state in ["가동", "정지"]:
    part = amp[df["가동상태"] == state]
    print(f"{state} {len(part)}개 평균 {part.mean():.4f}A")
print()


# [P-20] (20/55) 날짜로 읽고, 번호표 없이 저장하기
timed = pd.read_csv("data/12_metro_compressor.csv", encoding="utf-8-sig", parse_dates=["측정시각"])
print("측정시각 자료형:", timed["측정시각"].dtype)
print("기록 기간:", timed["측정시각"].max() - timed["측정시각"].min())
small = pd.read_csv("data/12_metro_small.csv", encoding="utf-8-sig")
small.to_csv("outputs/점검문제/P-20_그냥.csv", encoding="utf-8-sig")
small.to_csv("outputs/점검문제/P-20.csv", encoding="utf-8-sig", index=False)
back1 = pd.read_csv("outputs/점검문제/P-20_그냥.csv", encoding="utf-8-sig")
back2 = pd.read_csv("outputs/점검문제/P-20.csv", encoding="utf-8-sig")
print("그냥 저장:", back1.shape, "첫 열", list(back1.columns)[0], "/ 원본과 같은가", back1.equals(small))
print("index=False:", back2.shape, "첫 열", list(back2.columns)[0], "/ 원본과 같은가", back2.equals(small))
print()


# [P-21] (21/55) 이름표로 고르기, 자리로 고르기
small = pd.read_csv("data/13_diecasting_small.csv", encoding="utf-8-sig")
print("loc[0:5] 줄 수:", len(small.loc[0:5]))
print("iloc[0:5] 줄 수:", len(small.iloc[0:5]))
print("0번 줄 형체력:", small.at[0, "형체력"], small.iat[0, 6])
print("맨 뒤 줄 샷:", small.iloc[-1]["샷"])
print("loc[10:14] 와 같은 샷:", small.iloc[10:15]["샷"].tolist())
print()


# [P-22] (22/55) 조건 두 개와 빈 칸
shot = pd.read_csv("data/13_diecasting_shot.csv", encoding="utf-8-sig")
both = shot[(shot["형체력"] > 350) & (shot["사이클타임"] > 30)]
print("둘 다 맞는 줄:", len(both))
mask = shot["형체력"] > 300
over = int(mask.sum())
under = int((shot["형체력"] <= 300).sum())
print(f"300 초과 {over} + 300 이하 {under} = {over + under}")
print("형체력 빈 칸:", int(shot["형체력"].isna().sum()))
print("~(300 초과) 줄 수:", len(shot[~mask]))
print()


# [P-23] (23/55) 조건을 짧게 쓰는 도구들
shot = pd.read_csv("data/13_diecasting_shot.csv", encoding="utf-8-sig")
master = pd.read_csv("data/13_diecasting_master.csv", encoding="utf-8-sig")
print("사이클타임 20~21 (양끝 포함):", int(shot["사이클타임"].between(20, 21).sum()))
print("사이클타임 20~21 (양끝 빼고):", int(shot["사이클타임"].between(20, 21, inclusive="neither").sum()))
print("불량 또는 주의:", int(shot["품질등급"].isin(["불량", "주의"]).sum()))
print("대장에 없는 설비의 줄:", int((~shot["설비ID"].isin(master["설비ID"])).sum()))
print("DIE-A 로 시작:", int(shot["설비ID"].str.startswith("DIE-A").sum()))
limit = 370
print("query:", shot.query("형체력 > 350 and 사이클타임 > 30").shape, shot.query("형체력 > @limit").shape)
print()


# [P-24] (24/55) 줄 세우기와 상위 5개
shot = pd.read_csv("data/13_diecasting_shot.csv", encoding="utf-8-sig")
up = shot.sort_values("형체력")
print("작은 순 맨 뒤 3개:", up["형체력"].tail(3).tolist())
print("진짜 최댓값:", shot["형체력"].max())
top = shot.nlargest(5, "형체력")
print("상위 5개 형체력:", top["형체력"].tolist())
print("상위 5개 샷:", top["샷"].tolist())
print("동점 포함하면:", len(shot.nlargest(5, "형체력", keep="all")), "줄")
two = shot.sort_values(["품질등급", "형체력"], ascending=[True, False], kind="stable")
print("등급순·형체력 큰 순 첫 3줄 샷:", two["샷"].head(3).tolist(), two["품질등급"].head(3).tolist())
print()


# [P-25] (25/55) 설비 대장 붙이기 - how 네 가지
shot = pd.read_csv("data/13_diecasting_shot.csv", encoding="utf-8-sig")
master = pd.read_csv("data/13_diecasting_master.csv", encoding="utf-8-sig")
print("로그에만:", sorted(set(shot["설비ID"]) - set(master["설비ID"])),
      "/ 대장에만:", sorted(set(master["설비ID"]) - set(shot["설비ID"])))
for how in ["inner", "left", "right", "outer"]:
    print(how, pd.merge(shot, master, on="설비ID", how=how).shape)
checked = pd.merge(shot, master, on="설비ID", how="outer", indicator=True)
print(checked["_merge"].value_counts().to_dict())
joined = pd.merge(shot, master, on="설비ID", how="inner", validate="many_to_one")
joined["형체력비율"] = (joined["형체력"] / joined["정격형체력"] * 100).round(1)
print("정격을 넘은 줄:", int((joined["형체력비율"] > 100).sum()))
print()


# [P-26] (26/55) 합이 117 인 개수 세기
hyd = pd.read_csv("data/14_hydraulic.csv", encoding="utf-8-sig")
valve = hyd["밸브상태"].copy()
valve.iloc[[2, 5, 9]] = None
print("그냥 센 합:", valve.value_counts().sum())
print("빈 칸까지 센 합:", valve.value_counts(dropna=False).sum())
r1 = valve.value_counts(normalize=True)["정상"]
r2 = valve.value_counts(normalize=True, dropna=False)["정상"]
print(f"정상 비율: {r1:.4f} (분모 117) / {r2:.4f} (분모 120)")
print()


# [P-27] (27/55) 숫자를 칸에 담아 세고, 가로세로로 세기
hyd = pd.read_csv("data/14_hydraulic.csv", encoding="utf-8-sig")
band = pd.cut(hyd["온도"], bins=[30, 40, 50, 60], labels=["낮음", "보통", "높음"])
print("온도 칸:", band.value_counts().sort_index().to_dict(), "/ 칸 밖:", int(band.isna().sum()))
print(pd.crosstab(hyd["냉각기상태"], hyd["운전부하"], margins=True, margins_name="합계"))
rate = pd.crosstab(hyd["냉각기상태"], hyd["운전부하"], normalize="index")
print("저하 중 고부하 비율:", round(rate.loc["저하", "고부하"], 3))
print(pd.crosstab(band, hyd["냉각기상태"]))
print()


# [P-28] (28/55) 상태별 카드 한 장과 줄마다 붙은 평균
hyd = pd.read_csv("data/14_hydraulic.csv", encoding="utf-8-sig")
report = hyd.groupby("냉각기상태").agg(
    줄수=("온도", "count"),
    온도평균=("온도", "mean"),
    온도퍼짐=("온도", "std"),
).round(3)
print(report)
print("가장 뜨거운 상태:", report["온도평균"].idxmax(), report["온도평균"].max())
t = hyd[["냉각기상태", "온도"]].copy()
t["상태평균"] = hyd.groupby("냉각기상태")["온도"].transform("mean").round(3)
t["평균과의차"] = (t["온도"] - t["상태평균"]).round(3)
first = t.iloc[0]
print("줄 수:", len(t), "/ 첫 줄:", first["냉각기상태"], first["온도"], first["상태평균"], first["평균과의차"])
print()


# [P-29] (29/55) 세 줄짜리 칸 가리기
hyd = pd.read_csv("data/14_hydraulic.csv", encoding="utf-8-sig")
mean_cell = hyd.pivot_table(index="냉각기상태", columns="운전부하", values="온도", aggfunc="mean")
cnt_cell = hyd.pivot_table(index="냉각기상태", columns="운전부하", values="온도", aggfunc="count")
print(cnt_cell)
print(f"저하 x 고부하: 평균 {mean_cell.loc['저하', '고부하']:.2f} / {cnt_cell.loc['저하', '고부하']:.0f}줄")
print(mean_cell.where(cnt_cell >= 10).round(2))
print()


# [P-30] (30/55) 쪼개 보니 뒤집힌 상관 - 산점도로 보기
hyd = pd.read_csv("data/14_hydraulic.csv", encoding="utf-8-sig")
print(f"전체 {len(hyd)}줄: {hyd['온도'].corr(hyd['진동']):+.4f}")
fig, ax = plt.subplots(figsize=(7, 5))
for name, part in hyd.groupby("냉각기상태"):
    r = part["온도"].corr(part["진동"])
    print(f"{name} {len(part)}줄: {r:+.4f}")
    ax.scatter(part["온도"], part["진동"], s=20, label=f"{name} (r={r:+.2f})")
ax.set_title("온도와 진동 - 냉각기상태별")
ax.set_xlabel("온도")
ax.set_ylabel("진동")
ax.legend()
plt.savefig("outputs/점검문제/P-30.png", dpi=100, bbox_inches="tight")
plt.show()
print("점 묶음 수:", len(ax.collections), "/ 제목:", ax.get_title())
print()

# [P-31] (31/55) 빈 칸 세고, 분모와 같이 말하기
df = pd.read_csv("data/15_사출성형_공정.csv", encoding="utf-8-sig")
cnt = df.isna().sum()
total = cnt.sum()
print("표 크기:", df.shape)
print("전체 빈 칸:", total)
print("빈 칸 있는 열:", (cnt > 0).sum(), "개")
print("가장 많이 빈 열:", cnt[cnt == cnt.max()].index.tolist(), cnt.max())
print(f"표 전체 칸 중: {total / df.size * 100:.2f}% ({total}/{df.size})")
row_any = df.isna().any(axis=1)
print(f"빈 칸 있는 줄: {row_any.mean() * 100:.1f}% ({row_any.sum()}/{len(df)})")
print()


# [P-32] (32/55) == 로 찾은 빈 칸과 평균의 분모
df = pd.read_csv("data/15_사출성형_공정.csv", encoding="utf-8-sig")
speed = df["최대사출속도"]
print("== 로 찾은 빈 칸:", (speed == np.nan).sum())
print("평균:", round(speed.mean(), 2))
print("isna 로 찾은 빈 칸:", speed.isna().sum())
print("평균을 낸 개수:", speed.count(), "/ 전체 줄:", len(speed))
print("0 으로 채운 평균:", round(speed.fillna(0).mean(), 2))
print("이유: NaN 은 자기 자신과도 같지 않아서 == 로는 한 줄도 안 걸린다")
print()


# [P-33] (33/55) 숫자로 숨은 빈 칸 꺼내기
P = "data/15_사출성형_로그.csv"
log = pd.read_csv(P, encoding="utf-8-sig")
RULES = {"배럴온도": [999], "사출압력": [0], "스크루속도": [-999]}
clean = pd.read_csv(P, encoding="utf-8-sig", na_values=RULES)
wrong = pd.read_csv(P, encoding="utf-8-sig", na_values=[0])
print("배럴온도 평균:", round(log["배럴온도"].mean(), 2), "->", round(clean["배럴온도"].mean(), 2))
print("전체 빈 칸:", log.isna().sum().sum(), "->", clean.isna().sum().sum())
print("열별 빈 칸:", clean.isna().sum()[clean.isna().sum() > 0].to_dict())
print("목록으로 줬을 때 불량여부 빈 칸:", wrong["불량여부"].isna().sum())
print()


# [P-34] (34/55) 개수가 같아도 같은 줄일까
df = pd.read_csv("data/15_사출성형_공정.csv", encoding="utf-8-sig")
a, b = df["최대사출압"].isna(), df["전환압력"].isna()
print("최대사출압 빈 칸:", a.sum(), "/ 전환압력 빈 칸:", b.sum())
print("둘 다:", (a & b).sum(), "/ 하나라도:", (a | b).sum(), "/ 한쪽만:", (a ^ b).sum())
c, d = df["최대사출속도"].isna(), df["감압시간"].isna()
print("속도·감압 둘 다:", (c & d).sum(), "/ 한쪽만:", (c ^ d).sum())
print("사출기별 속도 빈 칸:", c.groupby(df["사출기"]).sum().to_dict())
print("사출기별 속도 빈 칸 비율:", c.groupby(df["사출기"]).mean().round(3).to_dict())
print()


# [P-35] (35/55) 지울까 채울까
df = pd.read_csv("data/15_사출성형_공정.csv", encoding="utf-8-sig")
dropped = df.dropna()
lost = (len(df) - len(dropped)) * df.shape[1] - df.isna().sum().sum()
print("줄 지우기:", df.shape, "->", dropped.shape)
print("같이 사라진 멀쩡한 값:", lost)
print(f"불량 비율: {df['불량여부'].mean() * 100:.1f}% -> {dropped['불량여부'].mean() * 100:.1f}%")
med = df.groupby("사출기")["최대사출압"].transform("median")
filled = df["최대사출압"].fillna(med)
print("사출기별 중앙값:", df.groupby("사출기")["최대사출압"].median().to_dict())
print("채운 뒤 빈 칸:", df["최대사출압"].isna().sum(), "->", filled.isna().sum())
print("표준편차:", round(df["최대사출압"].std(), 2), "->", round(filled.std(), 2))
print()


# [P-36] (36/55) 사분위수와 IQR 경계
cast = pd.read_csv("data/16_diecasting.csv", encoding="utf-8-sig")
cycle = cast["사이클타임"]
print("줄 수:", len(cycle), "/ 계산에 쓴 값:", cycle.count())
q1, q3 = cycle.quantile(0.25), cycle.quantile(0.75)
iqr = q3 - q1
lo, hi = q1 - 1.5 * iqr, q3 + 1.5 * iqr
far = (cycle < lo) | (cycle > hi)
print("Q1:", q1, "Q3:", q3, "IQR:", round(iqr, 3))
print("경계:", round(lo, 4), "~", round(hi, 4))
print("경계 밖:", far.sum(), "개", sorted(cycle[far].tolist()))
print("평균:", round(cycle.mean(), 2), "/ 중앙값:", cycle.median())
print()


# [P-37] (37/55) clip 뒤에 바뀐 칸 세기
cast = pd.read_csv("data/16_diecasting.csv", encoding="utf-8-sig")
cycle = cast["사이클타임"]
q1, q3 = cycle.quantile(0.25), cycle.quantile(0.75)
lo, hi = q1 - 1.5 * (q3 - q1), q3 + 1.5 * (q3 - q1)
sq = cycle.clip(lower=lo, upper=hi)
print("바뀐 칸:", (cycle != sq).sum())
print("진짜 바뀐 칸:", ((cycle != sq) & cycle.notna()).sum())
print("경계값과 같은 칸:", (sq == hi).sum())
print("평균:", round(cycle.mean(), 2), "->", round(sq.mean(), 2))
print("이유: NaN != NaN 이 True 라서 빈 칸 14개가 같이 세졌다")
print()


# [P-38] (38/55) 경계 밖이면 불량일까
cast = pd.read_csv("data/16_diecasting.csv", encoding="utf-8-sig")
cycle = cast["사이클타임"]
q1, q3 = cycle.quantile(0.25), cycle.quantile(0.75)
far = (cycle < q1 - 1.5 * (q3 - q1)) | (cycle > q3 + 1.5 * (q3 - q1))
kind = pd.Series("경계 안", index=cast.index, name="분류")
kind[far] = "경계 밖"
kind[cycle.isna()] = "미측정"
print(pd.crosstab(kind, cast["상태"]))
print("경계 밖인데 정상인 샷:", cast.loc[far & (cast["상태"] == 0), "샷"].tolist())
z = (cycle - cycle.mean()) / cycle.std()
print("IQR 후보:", far.sum(), "개 / |Z|>3 후보:", (z.abs() > 3).sum(), "개", cycle[z.abs() > 3].tolist())
print()


# [P-39] (39/55) 두 번 적힌 줄 - subset 과 keep
cast = pd.read_csv("data/16_diecasting.csv", encoding="utf-8-sig")
MEAS = ["실린더압력", "주조압력", "사이클타임", "비스킷두께", "형체력"]
print("전체 열 기준 중복:", cast.duplicated().sum(), "/ 얽힌 줄:", cast.duplicated(keep=False).sum())
print("얽힌 샷 번호:", sorted(cast.loc[cast.duplicated(keep=False), "샷"].unique().tolist()))
print("지운 뒤:", cast.drop_duplicates().shape, "/ 샷 번호 수:", cast["샷"].nunique())
dup = cast.duplicated(subset=MEAS)
print("측정 5열 기준 중복:", dup.sum())
print("그중 측정값이 전부 빈 줄:", (dup & cast[MEAS].isna().all(axis=1)).sum())
first = cast.drop_duplicates(subset=MEAS, keep="first")
last = cast.drop_duplicates(subset=MEAS, keep="last")
print("keep=first:", len(first), "줄, 상태 1", (first["상태"] == 1).sum(), "줄")
print("keep=last:", len(last), "줄, 상태 1", (last["상태"] == 1).sum(), "줄")
print()


# [P-40] (40/55) 같은 규칙을 다른 표·다른 열에
weld = pd.read_csv("data/16_welding.csv", encoding="utf-8-sig")
cast = pd.read_csv("data/16_diecasting.csv", encoding="utf-8-sig")
MEAS = ["실린더압력", "주조압력", "사이클타임", "비스킷두께", "형체력"]
s = weld["통전전류"]
q1, q3 = s.quantile(0.25), s.quantile(0.75)
far = (s < q1 - 1.5 * (q3 - q1)) | (s > q3 + 1.5 * (q3 - q1))
print(pd.crosstab(far.rename("경계 밖"), weld["판정"]))
marks = pd.DataFrame(index=cast.index)
for col in MEAS:
    x = cast[col]
    q1, q3 = x.quantile(0.25), x.quantile(0.75)
    marks[col] = (x < q1 - 1.5 * (q3 - q1)) | (x > q3 + 1.5 * (q3 - q1))
print("열별 경계 밖:", marks.sum().to_dict())
any_far = marks.any(axis=1)
bad = cast["상태"] == 1
print("한 열이라도 경계 밖:", any_far.sum(), "줄")
print(f"상태 1 중 잡힌 줄: {(any_far & bad).sum()}/{bad.sum()} = {(any_far & bad).sum() / bad.sum() * 100:.1f}%")
print()

# [P-41] (41/55) 로트A와 로트C 온도를 한 그림에
plt.close("all")
df = pd.read_csv("data/17_열처리.csv", encoding="utf-8-sig")
lot_a = df[df["배치"] == "로트A"]
lot_c = df[df["배치"] == "로트C"]

plt.figure(figsize=(10, 4))
plt.plot(lot_a["측정시각"], lot_a["온도"], marker="o", label="로트A")
plt.plot(lot_c["측정시각"], lot_c["온도"], marker="s", label="로트C")
plt.title("로트별 측정시각별 온도 변화")
plt.xlabel("측정시각")
plt.ylabel("온도(℃)")
plt.xticks(rotation=45)
plt.legend()
plt.savefig("outputs/점검문제/P-41.png", dpi=100, bbox_inches="tight")
low2 = lot_a.sort_values("온도").head(2)
print("로트A 가장 낮은 두 시각:", low2["측정시각"].tolist(), low2["온도"].tolist())
print("그때 상태:", low2["상태"].tolist())

# ── 확인용 (지우지 마세요) ──
ax = plt.gca()
legend = ax.get_legend()
print("선 개수:", len(ax.get_lines()))
print("범례:", [t.get_text() for t in legend.get_texts()] if legend else "없음")
print("가로축 첫 칸:", ax.get_xticklabels()[0].get_text() if ax.get_xticklabels() else "없음")
plt.show()
print()


# [P-42] (42/55) 배치별 평균 온도 막대
plt.close("all")
df = pd.read_csv("data/17_열처리.csv", encoding="utf-8-sig")

temp_mean = df.groupby("배치")["온도"].mean()
print(temp_mean.round(2).to_dict())
gap = (temp_mean.max() - temp_mean.min()) / temp_mean.min() * 100
print(f"가장 높은 배치와 낮은 배치 차이: {gap:.2f}%")
plt.bar(temp_mean.index, temp_mean.values, color=["blue", "blue", "red"])
plt.title("배치별 평균 온도")
plt.ylabel("온도(℃)")
plt.savefig("outputs/점검문제/P-42.png", dpi=100, bbox_inches="tight")

# ── 확인용 (지우지 마세요) ──
ax = plt.gca()
print("막대 개수:", len(ax.patches))
print("세로축 시작:", ax.get_ylim()[0])
plt.show()
print()


# [P-43] (43/55) 열 하나만 plot 하면 가로축은?
plt.close("all")
df = pd.read_csv("data/17_열처리.csv", encoding="utf-8-sig")
lot_c = df[df["배치"] == "로트C"]

line, = plt.plot(lot_c["온도"])
print("고치기 전 x 처음 3개:", [int(v) for v in line.get_xdata()[:3]])

print("이유: 판다스 열을 하나만 넣으면 x 자리에 그 열의 줄 번호(30~43)가 들어간다")
plt.figure()
plt.plot(lot_c["온도"].reset_index(drop=True))
plt.title("로트C 온도 (측정 순서)")
plt.xlabel("측정 순서")
plt.ylabel("온도(℃)")
plt.savefig("outputs/점검문제/P-43.png", dpi=100, bbox_inches="tight")

# ── 확인용 (지우지 마세요) ──
xs = plt.gca().get_lines()[0].get_xdata() if plt.gca().get_lines() else []
print("고친 뒤 x 처음 3개:", [int(v) for v in xs[:3]])
print("도화지 수:", len(plt.get_fignums()))
plt.show()
print()


# [P-44] (44/55) 분포와 관계를 한 도화지에
plt.close("all")
df = pd.read_csv("data/17_열처리.csv", encoding="utf-8-sig")

mean, std = df["온도"].mean(), df["온도"].std()
low, high = mean - 2 * std, mean + 2 * std
outside = df[(df["온도"] < low) | (df["온도"] > high)]
print(f"정상 범위: {low:.2f} ~ {high:.2f}")
print(outside[["온도", "OP값", "상태"]])
print("온도-OP값 상관:", round(df["온도"].corr(df["OP값"]), 3))

plt.figure(figsize=(10, 4))
plt.subplot(1, 2, 1)
plt.hist(df["온도"], bins=10)
plt.axvline(x=low, color="red", linestyle="--")
plt.axvline(x=high, color="red", linestyle="--")
plt.title("온도 분포")
plt.xlabel("온도(℃)")
plt.ylabel("개수")
plt.subplot(1, 2, 2)
color_map = df["상태"].map({"정상": "blue", "승온": "red"})
plt.scatter(df["온도"], df["OP값"], color=color_map, alpha=0.6)
plt.axhline(y=90, color="red", linestyle="--")
plt.title("온도와 OP값")
plt.xlabel("온도(℃)")
plt.ylabel("OP값(%)")
plt.suptitle("열처리 온도 요약")
plt.tight_layout()
plt.savefig("outputs/점검문제/P-44.png", dpi=100, bbox_inches="tight")

# ── 확인용 (지우지 마세요) ──
axes = plt.gcf().axes
print("칸 개수:", len(axes))
if len(axes) == 2:
    print("왼쪽 막대 수:", len(axes[0].patches), "/ 오른쪽 점 수:", len(axes[1].collections[0].get_offsets()))
plt.show()
print()


# [P-45] (45/55) 채우기가 남긴 흔적을 그림으로
plt.close("all")
proc = pd.read_csv("data/17_열처리_공정.csv", encoding="utf-8-sig")

before = proc["OP값"].dropna()
after = proc["OP값"].fillna(proc["OP값"].mean())
print("개수:", len(before), "->", len(after))
print("평균:", round(before.mean(), 2), "->", round(after.mean(), 2))
print("표준편차:", round(before.std(), 2), "->", round(after.std(), 2))
plt.figure(figsize=(10, 4))
plt.subplot(1, 2, 1)
counts_b, edges, _ = plt.hist(before, bins=10)
plt.title("빈 칸을 버리고")
plt.xlabel("OP값(%)")
plt.ylabel("개수")
plt.subplot(1, 2, 2)
counts_a, _, _ = plt.hist(after, bins=10)
plt.title("평균으로 채우고")
plt.xlabel("OP값(%)")
plt.ylabel("개수")
plt.suptitle("같은 열, 처리만 다름")
plt.tight_layout()
plt.savefig("outputs/점검문제/P-45.png", dpi=100, bbox_inches="tight")
print("버린 쪽:", [int(c) for c in counts_b])
print("채운 쪽:", [int(c) for c in counts_a])
for i in range(10):
    if counts_b[i] != counts_a[i]:
        print(f"달라진 칸: {edges[i]:.1f} ~ {edges[i + 1]:.1f} ({int(counts_b[i])} -> {int(counts_a[i])})")

# ── 확인용 (지우지 마세요) ──
axes = plt.gcf().axes
print("칸 제목:", [a.get_title() for a in axes])
print("칸별 막대 수:", [len(a.patches) for a in axes])
plt.show()
print()


# [P-46] (46/55) 칸 수가 결론을 바꾼다
plt.close("all")
df = pd.read_csv("data/18_열처리.csv", encoding="utf-8-sig")
temp = df["소입로온도"]

for b in (8, 24):
    counts, _ = np.histogram(temp, bins=b)
    print(b, counts.tolist())
print("855.3 미만:", (temp < 855.3).sum(), "/ 866 초과:", (temp > 866).sum())
bad = df[df["판정"] == "이상"]["소입로온도"]
print("이상 줄 중 양 끝에 있는 수:", ((bad < 855.3) | (bad > 866)).sum(), "/", len(bad))
plt.hist(temp, bins=17, density=True, edgecolor="white")
plt.title("소입로온도 분포 (y축 = 밀도, bins=17)")
plt.xlabel("소입로온도(℃)")
plt.ylabel("밀도")
plt.savefig("outputs/점검문제/P-46.png", dpi=100, bbox_inches="tight")

# ── 확인용 (지우지 마세요) ──
bars = plt.gca().patches
print("막대 개수:", len(bars))
print("막대 넓이 합:", round(sum(p.get_height() * p.get_width() for p in bars), 3))
plt.show()
print()


# [P-47] (47/55) 박스플롯 다섯 숫자와 울타리
plt.close("all")
df = pd.read_csv("data/18_열처리.csv", encoding="utf-8-sig")
ctrl = df["제어출력"]

q1, q3 = ctrl.quantile(0.25), ctrl.quantile(0.75)
iqr = q3 - q1
lo, hi = q1 - 1.5 * iqr, q3 + 1.5 * iqr
print("Q1·중앙값·Q3:", round(q1, 2), round(ctrl.median(), 2), round(q3, 2))
print("울타리:", round(lo, 2), round(hi, 2))
print("울타리 밖:", ((ctrl < lo) | (ctrl > hi)).sum(), "개")
inside = ctrl[(ctrl >= lo) & (ctrl <= hi)]
print("수염 끝(실제 값):", inside.min(), inside.max())
plt.boxplot([ctrl.values])
plt.xticks([1], ["제어출력"])
plt.ylabel("제어출력(%)")
plt.title("제어출력 박스플롯")
plt.savefig("outputs/점검문제/P-47.png", dpi=100, bbox_inches="tight")

# ── 확인용 (지우지 마세요) ──
dots = sum(len(l.get_ydata()) for l in plt.gca().get_lines() if l.get_marker() == "o")
print("그림 속 수염 밖 점:", dots, "개")
plt.show()
print()


# [P-48] (48/55) 상관 표에서 사라진 열
plt.close("all")
df = pd.read_csv("data/18_열처리.csv", encoding="utf-8-sig")
cm = df.corr(numeric_only=True)
print("df 열 수:", df.shape[1], "/ 상관 표 크기:", cm.shape)

print("빠진 열:", [c for c in df.columns if c not in cm.columns])
pairs = cm.abs().where(~np.eye(len(cm), dtype=bool)).stack()
a, b = pairs.idxmax()
print("가장 센 짝:", a, b, round(cm.loc[a, b], 3))
fig, ax = plt.subplots(figsize=(7, 6))
im = ax.imshow(cm.values, cmap="coolwarm", vmin=-1, vmax=1)
ax.set_xticks(range(len(cm)), cm.columns, rotation=30)
ax.set_yticks(range(len(cm)), cm.index)
ax.set_title("숫자 열 상관 히트맵")
fig.colorbar(im, ax=ax)
fig.savefig("outputs/점검문제/P-48.png", dpi=100, bbox_inches="tight")

# ── 확인용 (지우지 마세요) ──
imgs = plt.gca().get_images()
print("색의 양 끝:", tuple(float(v) for v in imgs[0].get_clim()) if imgs else "그림 없음")
plt.show()
print()


# [P-49] (49/55) 섞으면 묻히는 관계
plt.close("all")
df = pd.read_csv("data/18_열처리.csv", encoding="utf-8-sig")
lines = ["주간", "야간", "특근"]

temp, ctrl = df["소입로온도"], df["제어출력"]
print("순서 바꿔 재기:", round(temp.corr(ctrl), 3), round(ctrl.corr(temp), 3))
print("전체:", round(ctrl.corr(df["건조출력"]), 3))
by_line = {}
for name in lines:
    part = df[df["라인"] == name]
    by_line[name] = round(float(part["제어출력"].corr(part["건조출력"])), 3)
print("라인별:", by_line)
fig, axes = plt.subplots(1, 3, figsize=(13, 4), sharex=True, sharey=True)
for ax, name in zip(axes, lines):
    part = df[df["라인"] == name]
    ax.scatter(part["제어출력"], part["건조출력"], alpha=0.5)
    ax.set_title(name)
    ax.set_xlabel("제어출력(%)")
axes[0].set_ylabel("건조출력")
fig.suptitle("라인별 제어출력-건조출력")
fig.tight_layout()
fig.savefig("outputs/점검문제/P-49.png", dpi=100, bbox_inches="tight")

# ── 확인용 (지우지 마세요) ──
axs = plt.gcf().axes
print("칸 제목:", [a.get_title() for a in axs])
print("세 칸 가로 자가 같다:", len(axs) == 3 and len({a.get_xlim() for a in axs}) == 1)
print("세 칸 세로 자가 같다:", len(axs) == 3 and len({a.get_ylim() for a in axs}) == 1)
plt.show()
print()


# [P-50] (50/55) 네 칸 리포트 한 장
plt.close("all")
df = pd.read_csv("data/18_열처리.csv", encoding="utf-8-sig")
lines = ["주간", "야간", "특근"]

cross = df.groupby(["라인", "판정"]).size().unstack(fill_value=0).reindex(lines)[["정상", "이상"]]
ratio = cross["이상"] / cross.sum(axis=1) * 100
print(cross)
print("이상 비율(%):", ratio.round(1).to_dict())
print("세정기 표준편차:", df.groupby("라인")["세정기"].std().reindex(lines).round(3).to_dict())

fig, axes = plt.subplots(2, 2, figsize=(11, 8))
axes[0][0].hist(df["소입로온도"], bins=17)
axes[0][0].set_title("소입로온도 분포")
axes[0][1].boxplot([df[df["라인"] == n]["세정기"].values for n in lines])
axes[0][1].set_xticks([1, 2, 3], lines)
axes[0][1].set_title("라인별 세정기")
axes[1][0].scatter(df["소입로온도"], df["제어출력"], alpha=0.3)
axes[1][0].set_title("온도-제어출력")
axes[1][1].bar(lines, ratio.values)
axes[1][1].set_ylabel("이상 비율(%)")
axes[1][1].set_title("라인별 이상 비율")
fig.suptitle("열처리 공정 리포트")
fig.tight_layout()
fig.savefig("outputs/점검문제/P-50.png", dpi=100, bbox_inches="tight")

# ── 확인용 (지우지 마세요) ──
fig_now = plt.gcf()
print("칸 개수:", len(fig_now.axes))
print("칸 제목:", [a.get_title() for a in fig_now.axes])
print("전체 제목:", fig_now.get_suptitle())
plt.show()
print()


# [P-51] (51/55) 처음 보는 지저분한 표 훑고 씻기
raw = pd.read_csv("data/19_열처리_공정.csv", encoding="utf-8-sig")

print("크기·빈 칸:", raw.shape, raw.isna().sum().sum())
print("판정 값:", raw["판정"].value_counts().to_dict())
hours = pd.to_numeric(raw["측정시각"].str[11:13])
print("시 범위:", hours.min(), hours.max(), "/ 24시 이상:", (hours >= 24).sum())
print("똑같은 줄:", raw.duplicated().sum())
print("쌍둥이 줄 번호:", raw[raw.duplicated(keep=False)].index.tolist())
heat = raw.drop_duplicates().reset_index(drop=True)
print("지운 뒤:", heat.shape, heat.isna().sum().sum())
print()


# [P-52] (52/55) 통째로 dropna 하면 남는 것
raw = pd.read_csv("data/19_열처리_공정.csv", encoding="utf-8-sig")
heat = raw.drop_duplicates().reset_index(drop=True)

sensors = [c for c in heat.columns if c.startswith("sensor_")]
col_na = heat[sensors].isna().sum()
row_na = heat[sensors].isna().sum(axis=1)
print("열별 개수:", len(col_na), "/ 행별 개수:", len(row_na))
print("빈 칸 합:", col_na.sum(), row_na.sum(), "/ 빈 칸 없는 줄:", (row_na == 0).sum())
print("빈 칸 있는 열:", (col_na > 0).sum(), "개")
left = heat.dropna()
print("dropna 뒤:", left.shape[0], "줄")
for t in (22, 20, 18):
    print("thresh", t, "->", heat.dropna(thresh=t).shape[0], "줄")
before = round((heat["판정"] == 1).mean() * 100, 1)
after = round((left["판정"] == 1).mean() * 100, 1)
print(f"이상 비율: {before}% -> {after}%")
print()


# [P-53] (53/55) 채우고 나서 이상치를 재면
raw = pd.read_csv("data/19_열처리_공정.csv", encoding="utf-8-sig")
heat = raw.drop_duplicates().reset_index(drop=True)

def iqr_flags(values, k=1.5):
    q1, q3 = values.quantile(0.25), values.quantile(0.75)
    iqr = q3 - q1
    return (values < q1 - k * iqr) | (values > q3 + k * iqr)

filled = heat.copy()
filled["sensor_06"] = filled["sensor_06"].fillna(filled["sensor_06"].median())
print("채운 뒤 이상치:", iqr_flags(filled["sensor_06"]).sum())

print("채우기 전 이상치:", iqr_flags(heat["sensor_06"]).sum())
print("채운 칸 수:", heat["sensor_06"].isna().sum())
for name, s in (("채우기 전", heat["sensor_06"]), ("채운 뒤", filled["sensor_06"])):
    print(name, "IQR:", round(s.quantile(0.75) - s.quantile(0.25), 3))
print("이유: 같은 값으로 많이 채우면 가운데 절반이 좁아져 울타리도 좁아진다")
print()


# [P-54] (54/55) 정확도 94점짜리 엉터리 규칙
ai4i = pd.read_csv("data/19_ai4i_샘플.csv", encoding="utf-8-sig")

def grade(picked, truth):
    hit = int((picked & truth).sum())
    miss = int((~picked & truth).sum())
    false_alarm = int((picked & ~truth).sum())
    n = int(picked.sum())
    precision = round(hit / n * 100, 1) if n else 0.0
    recall = round(hit / int(truth.sum()) * 100, 1)
    return {"고른줄": n, "맞춤": hit, "놓침": miss, "헛맞춤": false_alarm,
            "정밀도%": precision, "재현율%": recall}

truth = ai4i["고장여부"] == 1
print("고장:", truth.sum(), "건 / '전부 정상' 정확도:", round((~truth).mean() * 100, 1))
print("전부 정상:", grade(pd.Series(False, index=ai4i.index), truth))
rule_and = (ai4i["공구마모_min"] > 200) & (ai4i["토크_Nm"] > 45)
rule_or = (ai4i["공구마모_min"] > 200) | (ai4i["토크_Nm"] > 45)
print("그리고:", grade(rule_and, truth))
print("또는:", grade(rule_or, truth))
print("타입별 고장 건수:", ai4i[truth]["제품타입"].value_counts().to_dict())
print("타입별 고장 비율:", (ai4i.groupby("제품타입")["고장여부"].mean() * 100).round(1).to_dict())
print()


# [P-55] (55/55) 정제 -> 집계 -> 그래프 한 장
plt.close("all")
raw = pd.read_csv("data/19_열처리_공정.csv", encoding="utf-8-sig")

heat = raw.drop_duplicates().reset_index(drop=True)
sensors = [c for c in heat.columns if c.startswith("sensor_")]
drop_cols = [c for c in sensors if heat[c].isna().mean() > 0.20]
heat = heat.drop(columns=drop_cols)
print("버린 열:", drop_cols)
print("정제 뒤:", heat.shape)
heat["구간"] = pd.cut(heat.index, bins=[-1, 74, 149, 224, 299],
                    labels=["1~75줄", "76~150줄", "151~225줄", "226~300줄"])
by_part = heat.groupby("구간", observed=True).agg(
    줄수=("판정", "size"),
    이상건수=("판정", lambda col: int((col == 1).sum())),
)
by_part["이상비율"] = (by_part["이상건수"] / by_part["줄수"] * 100).round(1)
print(by_part)
front = by_part["이상건수"].iloc[0]
back = by_part["이상건수"].iloc[2:].sum()
print(f"앞 75줄 {front}건, 뒤 150줄 {back}건 (전체 {by_part['이상건수'].sum()}건뿐이라 단정은 못 한다)")
plt.bar(by_part.index.astype(str), by_part["이상비율"])
plt.title("측정 구간별 이상 비율")
plt.xlabel("측정 구간")
plt.ylabel("이상 비율(%)")
plt.savefig("outputs/점검문제/P-55.png", dpi=100, bbox_inches="tight")

# ── 확인용 (지우지 마세요) ──
ax = plt.gca()
print("막대 높이:", [round(float(p.get_height()), 1) for p in ax.patches])
print("제목:", ax.get_title())
plt.show()
print()
