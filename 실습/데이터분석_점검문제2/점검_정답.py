# =====================================================================
#  데이터분석 점검 50문제 (2) -- 정답
# =====================================================================
#  문제마다 「# [P-N]」 머리줄 아래가 그 문제의 정답입니다.
# =====================================================================

import numpy as np
import pandas as pd

# [P-1] (1/50) 이동평균 창을 키우면
answer = "③"
print("답:", answer)
print()


# [P-2] (2/50) 흔들림 재기
s_3 = pd.Series([10, 11, 12, 20, 5])
print(s_3.rolling(3).std().round(2).tolist())
print()


# [P-3] (3/50) 급해진 걸까, 흔들리는 걸까
answer = "①"
print("답:", answer)
print()


# [P-4] (4/50) 주기가 있다고 말하기 전에
answer = "④"
print("답:", answer)
print()


# [P-5] (5/50) 추세를 빼도 남는 짝
answer = "①"
print("답:", answer)
print()


# [P-6] (6/50) 기준 주기 찾기
answer = "③"
print("답:", answer)
print()


# [P-7] (7/50) 1분씩 묶어 평균 내기
times = pd.date_range("2024-03-01 09:00:00", periods=12, freq="10s")
s = pd.Series(range(12), index=times)
one_min = s.resample("1min").mean()
print(one_min.tolist())
print()


# [P-8] (8/50) 빈칸 채우는 두 방법
answer = "①"
print("답:", answer)
print()


# [P-9] (9/50) 채웠는데 왜 그대로일까
answer = "②"
print("답:", answer)
print()


# [P-10] (10/50) 긴 빈칸의 정체
answer = "④"
print("답:", answer)
print()


# [P-11] (11/50) 값이 뚝 떨어진 까닭
answer = "④"
print("답:", answer)
print()


# [P-12] (12/50) 어느 센서가 더 흔들릴까
calm = pd.Series([10, 10, 10, 10, 10])
shaky = pd.Series([10, 14, 8, 15, 9])
print("조용한 센서:", round(calm.rolling(5).std().iloc[-1], 2))
print("흔들리는 센서:", round(shaky.rolling(5).std().iloc[-1], 2))
print()


# [P-13] (13/50) 0~1로 맞추기
x = pd.Series([640, 650, 660])
print("틀린 식:", ((x - x.min()) / x.max()).round(2).tolist())
norm = (x - x.min()) / (x.max() - x.min())
print("고친 식:", norm.tolist())
print()


# [P-14] (14/50) 비율은 무엇으로 나눴나
answer = "①"
print("답:", answer)
print()


# [P-15] (15/50) 상관을 바르게 읽기
answer = "③"
print("답:", answer)
print()


# [P-16] (16/50) 안 변하는 센서를 빼는 까닭
answer = "③"
print("답:", answer)
print()


# [P-17] (17/50) 통째로 빠진 시각 드러내기
times = pd.to_datetime(["2024-03-01 00:00", "2024-03-01 01:00", "2024-03-01 03:00"])
miss = pd.Series([10.0, 11.0, 13.0], index=times)
print("올리기 전 빈칸:", miss.isna().sum())
grid = miss.asfreq("1h")
print("올린 뒤 빈칸:", grid.isna().sum())
print()


# [P-18] (18/50) 네 구간의 화면 읽기
answer = "①"
print("답:", answer)
print()


# [P-19] (19/50) 상관 0.9의 틀린 해석
answer = "④"
print("답:", answer)
print()


# [P-20] (20/50) 새 엔진은 고장일까
answer = "②"
print("답:", answer)
print()


# [P-21] (21/50) 정답을 베끼는 열
answer = "④"
print("답:", answer)
print()


# [P-22] (22/50) 정확도 92.3%의 속임수
answer = "②"
print("답:", answer)
print()


# [P-23] (23/50) 처음 보는 문제로 채점하기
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


# [P-24] (24/50) 평균에서 몇 걸음 떨어졌나
rms = pd.Series([10, 16, 17])
center, spread, THRESHOLD = 10, 2, 3
z = ((rms - center) / spread).abs()
print("Z:", z.tolist())
print("이상:", (z > THRESHOLD).astype(int).tolist())
print()


# [P-25] (25/50) 헛맞춤 4를 읽는 법
answer = "②"
print("답:", answer)
print()


# [P-26] (26/50) 평소의 기준은 누구로
answer = "③"
print("답:", answer)
print()


# [P-27] (27/50) -1과 1을 1과 0으로
pred = np.array([1, -1, 1, 1, -1])
print((pred == -1).astype(int).tolist())
print()


# [P-28] (28/50) 임계값을 낮추면
answer = "②"
print("답:", answer)
print()


# [P-29] (29/50) 이상은 고장일까
answer = "고장이라고 단정했다. 점검을 권해야 한다"
print("답:", answer)
print()


# [P-30] (30/50) 공정한 비교
answer = "④"
print("답:", answer)
print()


# [P-31] (31/50) 30 이하면 1
df = pd.DataFrame({"RUL": [150, 45, 30, 8]})
df["failure_soon"] = (df["RUL"] <= 30).astype(int)
print(df["failure_soon"].tolist())
print()


# [P-32] (32/50) 숲이 답을 정하는 법
answer = "①"
print("답:", answer)
print()


# [P-33] (33/50) 점수가 이상하게 높은 까닭
features = ["sensor_2", "sensor_7", "sensor_15", "RUL"]
features.remove("RUL")
print(features)
print()


# [P-34] (34/50) 공짜 점수 82.8%
answer = "③"
print("답:", answer)
print()


# [P-35] (35/50) 센서 중요도 읽기
answer = "②"
print("답:", answer)
print()


# [P-36] (36/50) 놓친 고장은 어느 칸
answer = "③"
print("답:", answer)
print()


# [P-37] (37/50) 재현율 구하기
tp, fn, fp = 37, 23, 15
recall = tp / (tp + fn)
print("재현율:", round(recall, 2))
print()


# [P-38] (38/50) 정확도 0.8, 재현율 0.0
answer = "①"
print("답:", answer)
print()


# [P-39] (39/50) 순서가 바뀐 채점
def recall_score(answer, guess):     # 사이킷런의 recall_score 를 흉내 낸 작은 함수
    caught = sum(a == 1 and g == 1 for a, g in zip(answer, guess))
    return round(caught / sum(answer), 2)

y_test = [1, 1, 1, 1, 0, 0]          # 정답
y_pred = [1, 1, 0, 0, 0, 1]          # 예측
print("틀린 재현율:", recall_score(y_pred, y_test))
print("진짜 재현율:", recall_score(y_test, y_pred))
print()


# [P-40] (40/50) 손해가 적은 임계값
answer = "②"
print("답:", answer)
print()


# [P-41] (41/50) 빠진 것은 무엇
answer = "④"
print("답:", answer)
print()


# [P-42] (42/50) 회귀의 정답 열 고르기
engines = pd.DataFrame({"s2": [641.8, 643.1], "failure_soon": [0, 1], "RUL": [120, 15]})
y_rul = engines["RUL"]
print(y_rul.tolist())
print()


# [P-43] (43/50) 길게 본 예측
answer = "②"
print("답:", answer)
print()


# [P-44] (44/50) MAE는 약속일까
answer = "MAE 는 평균일 뿐 보장이 아니다"
print("답:", answer)
print()


# [P-45] (45/50) 본 문제와 새 문제
answer = "④"
print("답:", answer)
print()


# [P-46] (46/50) 브랜치를 쓰는 까닭
answer = "②"
print("답:", answer)
print()


# [P-47] (47/50) 만들고 바로 옮겨 가기
answer = "-b"
print("답:", answer)
print()


# [P-48] (48/50) push 가 거절됐을 때
answer = "④"
print("답:", answer)
print()


# [P-49] (49/50) origin 과 upstream
answer = "①"
print("답:", answer)
print()


# [P-50] (50/50) 충돌을 다 풀었을까
answer = "③"
print("답:", answer)
print()
