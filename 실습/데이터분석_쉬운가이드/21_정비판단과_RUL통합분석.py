# =====================================================================
# 21단원. 정비 판단과 RUL 통합 분석
# =====================================================================

# 모델이 낸 숫자를 "그래서 무엇을 하라"는 말로 바꾸고, 엔진이 앞으로 얼마나 더 돌지 숫자로 맞혀 봐요.


# =====================================================================
# 시작하기 전에
# =====================================================================

# [이 단원에서 배우는 것]

# - 숫자를 정비 판단 문장으로 바꾸는 틀 ([1])
# - 이상한 소리 찾기를 다시 해 보고 문장으로 쓰기 ([2]~[5])
# - '곧 고장' 맞히기를 다시 해 보고 놓침 세기 ([6]~[11])
# - '몇 사이클 남았나'를 숫자로 맞히는 RUL 회귀 ([12]~[17])
# - 모두 합쳐 최종 리포트 만들기 ([18]~[20])

# [쓰는 데이터]

# | 파일 (data 폴더) | 무엇이 들었나 | 쓰는 곳 |
# | `29_mimii_features.csv` | 설비 소리를 숫자 셋으로 줄인 표. 220줄 5열 | [2]~[5] |
# | `29_cmapss_fd001_sample.csv` | 엔진 30대의 운전 기록. 5419줄 10열 | [6]~[20] |
# | `29_cmapss_snapshot.csv` | 엔진 30대의 '지금' 모습. 한 대에 한 줄, 30줄 10열 | [18]~[20] |

# - 소리 표의 열: `machine_id`(설비 이름) · `rms` · `spectral_centroid`
#   · `zero_crossing_rate` · `label`(0 정상, 1 이상). 교재의 zcr이
#   `zero_crossing_rate`예요.
# - 엔진 표의 열: `unit_id`(엔진 번호) · `cycle`(몇 번째 운전) · 센서 여섯
#   개(`s2` 등) · `RUL`(남은 수명) · `failure_soon`(곧 고장이면 1).
# - 엔진 기록은 NASA가 컴퓨터로 흉내 낸 항공기 엔진 자료(C-MAPSS)의 일부예요.
# - 18·19단원의 표와 비슷해 보이지만 다른 표예요. 숫자를 섞어 비교하지 마세요.
# - 센서 단위는 파일에 없어요. 그냥 '기록된 숫자'로 봐요.

# [만드는 파일] — `outputs/21_정비판단_RUL/` 폴더에 그림 세 장이 생겨요.
# `그림1_소리_판정.png`([4]), `그림2_RUL_실제와_예측.png`([16]),
# `그림3_스냅샷_등급.png`([20])예요. 원본 CSV는 읽기만 해요.

# [공부하는 법]

# - 17~20단원을 먼저 하고 오세요.
# - 위에서부터 코드를 치고 실행해요. 그다음 실행 화면과 비교해요.
# - '직접 해 보기'는 연습 문제예요. 먼저 짜 보고 바로 아래 코드와 맞춰 보세요.
# - [4]·[16]·[20]에서 그림 창이 떠요. 창을 닫아야 넘어가요. 싫으면 `plt.show()` 앞에
#   `#`을 붙이세요.
# - scikit-learn이 필요해요(`pip install scikit-learn`, 맥은 `pip3`).
#   화면 숫자는 1.9.1 판이에요. 다른 판은 조금 다를 수 있어요.

# [조심] 이 단원에서 꼭 가져갈 결론 둘이에요. 첫째, '평균 오차(MAE)만큼 여유를 두면 안전하다'는
# 말을 믿지 마세요. 그 안에 드는 예측은 59.6%뿐이에요([17]). 둘째, 스냅샷 30줄은 새 엔진이
# 아니에요. 학습 표에 이미 있는 줄이에요([19]).

# 먼저 준비 코드예요. 도구를 불러오고 파일 위치와 저장 폴더를 정해요.


import os                           # 파일 경로를 다루는 파이썬 기본 모듈

import matplotlib.pyplot as plt     # 그래프 도구. 관례상 plt 로 줄여 부릅니다
import numpy as np                  # 숫자 묶음 계산 도구. 절댓값(abs) · 제곱근(sqrt) · 자르기(clip) · 분위수(quantile) · -1/1 바꾸기(where) 등에 씁니다
import pandas as pd                 # 표를 다루는 라이브러리. 관례상 pd
from matplotlib import font_manager   # 이 컴퓨터에 깔린 글꼴 목록을 알려 주는 도구
from sklearn.ensemble import IsolationForest, RandomForestClassifier    # 18 파일의 IsolationForest · 19 파일의 랜덤 포레스트
from sklearn.linear_model import LinearRegression                       # 이 파일에서 새로 씁니다. 직선으로 숫자를 맞히는 모델([14])
from sklearn.metrics import (accuracy_score, classification_report, confusion_matrix, f1_score,
                             mean_absolute_error, mean_squared_error, precision_score, r2_score, recall_score)
from sklearn.model_selection import train_test_split                    # 학습용·평가용 나누기. 17 파일 [7]
from sklearn.preprocessing import StandardScaler                        # 값의 크기 맞추기. 18 파일 [14]


def dp(name):
    """data 폴더 안의 파일 경로를 만들어 주는 작은 도우미 함수 (13~20 파일과 같은 함수)

    어느 폴더에서 실행해도 data 폴더를 찾도록 후보 세 개 중 실제로 있는 걸 고릅니다.
    """
    here = os.path.dirname(os.path.abspath(__file__))
    for c in (
        os.path.join("data", name),
        os.path.join(here, "data", name),
        os.path.join(here, "..", "data", name),
    ):
        if os.path.exists(c):
            return c
    return os.path.join("data", name)


MIMII = dp("29_mimii_features.csv")          # 220행 5열. 설비 6대의 소리 특징 ([2]~[5])
CMAPSS = dp("29_cmapss_fd001_sample.csv")    # 5419행 10열. 엔진 30대의 사이클 기록 ([6]~[20])
SNAPSHOT = dp("29_cmapss_snapshot.csv")      # 30행 10열. 엔진 30대의 '지금' 한 줄씩 ([18]~[20])

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "outputs", "21_정비판단_RUL")
os.makedirs(OUT, exist_ok=True)   # exist_ok=True 가 없으면 두 번째 실행에서 FileExistsError

# - `LinearRegression`은 이번에 처음 쓰는 도구예요. 직선으로 숫자를 맞혀요([14]).
# - `dp(...)`는 data 폴더를 대신 찾아 주는 도우미예요.

# 화면에 보여 줄 짧은 폴더 이름이에요.


OUT_SHOW = "outputs/21_정비판단_RUL"


# 그림 속 한글이 깨지지 않게 글꼴을 골라요.


for font_name in ("Malgun Gothic", "AppleGothic", "NanumGothic"):
    if font_name in {f.name for f in font_manager.fontManager.ttflist}:
        plt.rcParams["font.family"] = font_name
        break
plt.rcParams["axes.unicode_minus"] = False     # 음수의 빼기 기호가 네모로 깨지는 것 방지


# 이 단원 내내 쓸 이름들을 미리 정해요. `np.inf`는 '끝없이 큰 수'라는 뜻이에요.


FEATURES = ["rms", "spectral_centroid", "zero_crossing_rate"]   # 소리 특징 셋. label 은 넣지 않습니다
SENSORS = ["s2", "s3", "s4", "s7", "s11", "s15"]                # 엔진 센서 여섯. RUL 은 넣지 않습니다
GRADES = ["즉시정비", "계획정비", "정상운영"]                     # [17] 의 등급 이름 셋
BINS = [-np.inf, 30, 60, np.inf]                                # 등급 경계. np.inf = 끝없이 큼(무한대)
GRADE_COLOR = {"즉시정비": "tab:red", "계획정비": "tab:orange", "정상운영": "tab:green"}   # 그림 ③ 의 색




# =====================================================================
# 1. 숫자를 정비 말로 바꾸기
# =====================================================================

# 모델은 "M03, 점수 -0.12, flag 1"처럼 말해요. 이것만 들어서는 무엇을 할지 몰라요. 그래서
# 사람 말로 바꾸는 틀을 만들어요.

# [새 낱말] 정비 판단 문장 = 대상·근거·판단·조치 네 가지가 다 든 한 문장. 읽은 사람이 바로 움직일
# 수 있어야 해요.

# | 요소 | 뜻 | 예 |
# | 대상 | 어느 설비인가 | M03, 엔진 10 |
# | 근거 | 데이터 숫자 (꼭 숫자!) | rms가 정상의 1.8배 |
# | 판단 | 상태를 한마디로 | 이상 상태 |
# | 조치 | 무엇을 할까 | 다음 점검 때 우선 확인 |

# [비유] 일기예보예요. "서울은(대상) 비 올 확률이 70%로(근거) 비가 오겠습니다(판단). 우산을
# 챙기세요(조치)." 다만 비는 오후에 맞았는지 알지만, 정비는 미리 고치면 판단이 맞았는지 모를 때가
# 많아요. 그래서 근거 숫자를 꼭 남겨요.



def judgement(target, evidence, status, action):
    """정비 판단 문장 한 줄을 만듭니다. 대상 · 근거 · 판단 · 조치 넷을 다 받아야 만들어집니다."""
    return f"{target}: {evidence} -> {status}. {action}"


print("=" * 60)
print("[1] 숫자를 정비 판단으로")
print("    모델 출력 그대로:", "M03 | anomaly_score = -0.12 | flag = 1")
print("    판단 문장       :", judgement("M03", "음향 특징이 정상 범위를 크게 벗어남", "이상 판정",
                                    "다음 정기 점검 때 베어링 상태부터 확인"))

# [코드 풀이]

# - `def judgement(target, evidence, status, action)`은 네 칸을 받아
#   문장을 만드는 함수예요. [5]와 [20]에서 다시 써요.
# - 하나라도 빼면 TypeError가 나요. 빠뜨리지 못하게 막아 주는 거예요.

# +------------------------------------------------------------
# | [실제 화면] 이렇게 나오면 맞습니다
# |   [1] 숫자를 정비 판단으로
# |       모델 출력 그대로: M03 | anomaly_score = -0.12 | flag = 1
# |       판단 문장       : M03: 음향 특징이 정상 범위를 크게 벗어남 -> 이상 판정. 다음 정기 점검 때 베어링 상태부터 확인
# |
# +------------------------------------------------------------

# [화면 읽기]

# - 첫 줄만 보면 -0.12가 나쁜 건지 알 수 없어요.
# - 둘째 줄에는 대상·판단·조치가 있어요. 그런데 근거에 숫자가 없어요. '크게 벗어남'이 얼마인지 몰라요.
#   숫자는 [5]에서 넣어요.
# - 이 두 줄은 교재의 예예요. 진짜 계산은 [2]부터예요.

# [한 줄 정리] 좋은 판단 문장은 '누가, 왜(숫자), 어떤 상태, 무엇을 할까'예요.


# =====================================================================
# 2. 소리 표 열기
# =====================================================================

# 설비 소리 표를 열어 봐요. 정상 소리와 이상한 소리의 평균도 비교해요.

# [새 낱말] rms = 소리 세기(얼마나 큰가). spectral_centroid = 소리 높이.
# zero_crossing_rate = 소리 거칠기. 설비가 아프면 소리가 크고, 높고, 거칠어진다고 봐요.

# [직접 해 보기 (교재 29_01 실습 A-1)]

# - 목표: 이상한 소리의 평균이 정상보다 모두 큰지 확인해요.
# - 순서: CSV 열기 → `head`·`info`·`shape` → `value_counts`.
# - 예상: (220, 5), 정상 180, 이상 40.


sound = pd.read_csv(MIMII)
print("=" * 60)
print("[2] 소리 자료 표 열기")
print(sound.head(3).to_string())
sound.info()
print("    크기:", sound.shape)
print("    라벨별 줄 수:", sound["label"].value_counts().to_dict())
print("    라벨별 평균")
print(sound.groupby("label")[FEATURES].mean().round(4).to_string())
ratio = sound[sound["label"] == 1][FEATURES].mean() / sound[sound["label"] == 0][FEATURES].mean()
print("    이상 평균 / 정상 평균 (배):", ratio.round(2).to_dict())
print("    machine_id:", sound["machine_id"].nunique(), "종류 ->", sound["machine_id"].value_counts().sort_index().to_dict())


# [코드 풀이]

# - `sound.groupby("label")[FEATURES].mean()`은 정상끼리, 이상끼리 묶어
#   평균을 내요.
# - `ratio`는 이상 평균이 정상 평균의 몇 배인지예요.
# - `nunique()`는 설비가 몇 종류인지 세요.

# +------------------------------------------------------------
# | [실제 화면] 이렇게 나오면 맞습니다
# |   [2] 소리 자료 표 열기
# |     machine_id     rms  spectral_centroid  zero_crossing_rate  label
# |   0        M01  0.4657             1637.9              0.0671      0
# |   1        M02  0.3597             1618.3              0.0807      0
# |   2        M03  0.2476             1919.5              0.0869      0
# |   <class 'pandas.DataFrame'>
# |   RangeIndex: 220 entries, 0 to 219
# |   Data columns (total 5 columns):
# |    #   Column              Non-Null Count  Dtype
# |   ---  ------              --------------  -----
# |    0   machine_id          220 non-null    str
# |    1   rms                 220 non-null    float64
# |    2   spectral_centroid   220 non-null    float64
# |    3   zero_crossing_rate  220 non-null    float64
# |    4   label               220 non-null    int64
# |   dtypes: float64(3), int64(1), str(1)
# |   memory usage: 8.7 KB
# |       크기: (220, 5)
# |       라벨별 줄 수: {0: 180, 1: 40}
# |       라벨별 평균
# |             rms  spectral_centroid  zero_crossing_rate
# |   label
# |   0      0.3172          1856.8933              0.0848
# |   1      0.5734          2538.7300              0.1504
# |       이상 평균 / 정상 평균 (배): {'rms': 1.81, 'spectral_centroid': 1.37, 'zero_crossing_rate': 1.77}
# |       machine_id: 6 종류 -> {'M01': 37, 'M02': 37, 'M03': 37, 'M04': 37, 'M05': 36, 'M06': 36}
# |
# +------------------------------------------------------------

# [화면 읽기]

# - 220줄 5열, 정상 180, 이상 40, 빈칸 없음이에요.
# - 이상한 소리는 세기 1.81배, 높이 1.37배, 거칠기 1.77배예요.
# - 설비는 6대뿐이에요. 220줄은 설비 220대가 아니라 설비 6대의 녹음 220조각이에요. [5]에서
#   중요해져요.

# [조심] 교재에는 rms가 '0.30 → 0.58(약 2배)'이라고 나와요. 이 파일로는 0.3172 →
# 0.5734, 1.81배예요. 소리 높이도 교재는 '1850 → 2600', 이 파일은 1856.8933 →
# 2538.73(1.37배)이에요.

# [한 줄 정리] 표를 열면 '한 줄이 무엇인가'부터 봐요. 여기서는 녹음 한 조각이에요.


# =====================================================================
# 3. 이상한 소리 골라내기
# =====================================================================

# 정답을 안 보여 주고 이상한 소리를 찾아요. 18단원의 IsolationForest를 써요.

# [비유] 운동장에 선을 그어 아이들을 나눠요. 구석에 혼자 선 아이는 선 몇 번이면 혼자 남아요. 이렇게
# 빨리 혼자 남는 줄을 '이상'으로 봐요.

# [새 낱말] contamination = '몇 %를 이상으로 볼까'를 정하는 손잡이. 이상이 40줄(약
# 18%)이라 0.18로 둬요. 이 값은 사람이 정해요.

# [직접 해 보기 (교재 29_01 실습 A-2)]

# - 목표: 정답 없이 소리 특징만으로 이상을 판정해요. `label`은 X에 넣지 않아요.
# - 순서: 특징 3개를 X로 → `contamination=0.18`로 학습 → -1은 1로, 1은 0으로
#   바꿔 `anomaly` 열에.
# - 예상: 이상 40줄.


X_sound = sound[FEATURES]                                    # 특징 셋만. label 은 넣지 않습니다
iso = IsolationForest(contamination=0.18, random_state=42)   # random_state 고정 - 몇 번을 돌려도 같은 답
iso.fit(X_sound)
raw = iso.predict(X_sound)                                   # -1 = 이상, 1 = 정상
sound["anomaly"] = np.where(raw == -1, 1, 0)                 # -1 이면 1, 아니면 0
print("=" * 60)
print("[3] IsolationForest 판정")
print("    X 의 열:", list(X_sound.columns), "/ label 이 들어 있나:", "label" in X_sound.columns)
print("    predict 가 준 값:", pd.Series(raw).value_counts().to_dict())
print("    anomaly 열:", sound["anomaly"].value_counts().to_dict(), "/ 이상 비율", round(sound["anomaly"].mean() * 100, 1), "%")


# [코드 풀이]

# - `iso.predict(...)`는 이상을 -1, 정상을 1로 줘요.
# - `np.where(raw == -1, 1, 0)`은 "-1이면 1, 아니면 0으로 바꿔"예요.
# - `random_state=42`는 몇 번을 돌려도 같은 답이 나오게 해요.

# +------------------------------------------------------------
# | [실제 화면] 이렇게 나오면 맞습니다
# |   [3] IsolationForest 판정
# |       X 의 열: ['rms', 'spectral_centroid', 'zero_crossing_rate'] / label 이 들어 있나: False
# |       predict 가 준 값: {1: 180, -1: 40}
# |       anomaly 열: {0: 180, 1: 40} / 이상 비율 18.2 %
# |
# +------------------------------------------------------------

# [화면 읽기]

# - X에 `label`이 없어요(False). 정답을 안 보여 줬다는 확인이에요.
# - 이상은 40줄, 18.2%예요. 교재 예상과 같아요.

# [한 줄 정리] 정답 없이도 '외톨이'를 찾아 이상이라고 부를 수 있어요.


# =====================================================================
# 4. 정답과 맞춰 보기
# =====================================================================

# 이제 정답을 꺼내 채점해요. 틀린 줄이 어떤 줄인지도 봐요.

# - 헛맞춤: 멀쩡한데 이상이라고 함. 시간과 돈을 낭비해요(교재의 '거짓 경보').
# - 놓침: 이상한데 정상이라고 함. 큰 고장이 날 수 있어요. 더 무서워요.

# [새 낱말] 일치율 = 모델의 답과 정답이 같은 줄의 비율. 정확도와 같은 계산이에요.

# [직접 해 보기 (교재 29_01 실습 A-3)]

# - 목표: `rms`와 `spectral_centroid`로 점을 찍고 판정마다 색을 달리해요.
# - 순서: 점 그림 → 이상 점이 오른쪽 위에 모였나 보기 → 일치율 계산.
# - 예상: 일치율 약 92%.


cross = pd.crosstab(sound["label"], sound["anomaly"])        # 줄 = 정답, 칸 = 판정
hit = int(((sound["anomaly"] == 1) & (sound["label"] == 1)).sum())
miss_rows = sound[(sound["anomaly"] == 0) & (sound["label"] == 1)]     # 놓침
false_rows = sound[(sound["anomaly"] == 1) & (sound["label"] == 0)]    # 헛맞춤
low_10 = sound[FEATURES].quantile(0.10)                     # 세 특징 각각의 아래 10 % 경계값
print("=" * 60)
print("[4] 판정과 정답 비교")
print(cross.to_string())
print("    일치율:", round((sound["anomaly"] == sound["label"]).mean(), 3))
wrong = len(miss_rows) + len(false_rows)
print("    맞춤", hit, "/ 놓침", len(miss_rows), "/ 헛맞춤", len(false_rows), "-> 틀린 줄", wrong, "개,", round(wrong / len(sound) * 100, 1), "%")
print("    헛맞춤 중 한 특징이라도 아래 10 % 안인 줄:", int((false_rows[FEATURES] < low_10).any(axis=1).sum()), "/", len(false_rows))
print("    놓친 줄의 rms:", miss_rows["rms"].min(), "~", miss_rows["rms"].max(), "/ 정상(라벨 0) rms 평균", round(sound[sound["label"] == 0]["rms"].mean(), 4))

normal = sound[sound["anomaly"] == 0]
flagged = sound[sound["anomaly"] == 1]
fig, ax = plt.subplots(figsize=(7, 5))
ax.scatter(normal["rms"], normal["spectral_centroid"], s=18, color="tab:blue", alpha=0.6, label="정상 판정")
ax.scatter(flagged["rms"], flagged["spectral_centroid"], s=18, color="tab:red", alpha=0.8, label="이상 판정")
ax.scatter(miss_rows["rms"], miss_rows["spectral_centroid"], s=60, color="black", marker="x", label="놓침 (실제 이상)")
ax.set_xlabel("rms (소리 세기)")
ax.set_ylabel("spectral_centroid (소리 높이)")
ax.set_title("IsolationForest 판정 - 빨강은 이상, x 는 놓친 이상")
ax.legend()
fig.tight_layout()
fig.savefig(os.path.join(OUT, "그림1_소리_판정.png"), dpi=120)
print("    그림 저장:", OUT_SHOW + "/그림1_소리_판정.png")
plt.show()
plt.close(fig)

# [코드 풀이]

# - `pd.crosstab(정답, 판정)`은 네 칸 표를 만들어요.
# - `miss_rows`는 놓친 줄, `false_rows`는 헛맞춤 줄이에요.
# - `quantile(0.10)`은 작은 쪽 10%의 경계값이에요.
# - `.any(axis=1)`은 "한 줄의 세 칸 중 하나라도 그런가?"예요. `axis=1`은 옆으로
#   본다는 뜻이에요.

# +------------------------------------------------------------
# | [실제 화면] 이렇게 나오면 맞습니다
# |   [4] 판정과 정답 비교
# |   anomaly    0   1
# |   label
# |   0        171   9
# |   1          9  31
# |       일치율: 0.918
# |       맞춤 31 / 놓침 9 / 헛맞춤 9 -> 틀린 줄 18 개, 8.2 %
# |       헛맞춤 중 한 특징이라도 아래 10 % 안인 줄: 9 / 9
# |       놓친 줄의 rms: 0.5056 ~ 0.5983 / 정상(라벨 0) rms 평균 0.3172
# |       그림 저장: outputs/21_정비판단_RUL/그림1_소리_판정.png
# |
# +------------------------------------------------------------

# [화면 읽기]

# - 정상 180 중 171, 이상 40 중 31을 맞혔어요. 일치율 0.918이에요.
# - 틀린 줄은 놓침 9, 헛맞춤 9예요. 모두 18줄, 8.2%예요.
# - 헛맞춤 9줄은 값이 너무 '작아서' 튀었어요. 이 모델은 크든 작든 드문 것을 찾거든요.
# - 놓친 9줄은 소리가 아주 컸어요(rms 0.5056~0.5983). 그런데 이상한 소리끼리 모여 있어서
#   외톨이로 안 보였어요. 그림의 x가 빨간 무리 한가운데 있어요.

# [조심] 교재는 '모델이 약 10% 틀린다'고 해요. 이 데이터에서는 220줄 중 18줄, 8.2%예요.

# [한 줄 정리] 이상한 것끼리 뭉쳐 있으면 이 모델은 놓칠 수 있어요.


# =====================================================================
# 5. 소리 결과로 판단 문장 쓰기
# =====================================================================

# 이제 [1]의 틀에 진짜 숫자를 넣어요. 교재는 두 경우를 봐요.

# - CASE 1: 이상 판정 중 가장 시끄러운 줄. 정상의 몇 배인지가 근거예요.
# - CASE 2: 세 특징이 모두 높은 줄(모두 위 25% 안). 강하게 의심해요.

# 정상 평균은 '모델이 정상이라고 한 180줄'로 구해요. 현장에는 정답이 없으니까요. 그리고 설비별로도 모아
# 봐요.

# [직접 해 보기 (교재 29_01 실습 A-4)]

# - 목표: 숫자를 뽑아 네 요소 문장을 써요.
# - 순서: `anomaly == 1`인 줄의 rms 최댓값 → 정상의 몇 배 → 세 특징이 모두 높은 줄 →
#   문장.
# - 예상: 예를 들어 'rms 1.8배', '세 특징 모두 높음'.


base_rms = normal["rms"].mean()                              # 모델이 정상이라 한 180줄의 rms 평균
loudest = flagged.loc[flagged["rms"].idxmax()]               # CASE 1 - 이상 판정 중 가장 시끄러운 줄
top_25 = sound[FEATURES].quantile(0.75)                      # 세 특징 각각의 위 25 % 경계값
all_high = sound[(sound[FEATURES] > top_25).all(axis=1)]     # CASE 2 - 셋 다 경계 위
per_machine = sound.groupby("machine_id")["anomaly"].agg(["sum", "count"])   # 설비별 이상 판정 수 · 녹음 수
per_machine["비율(%)"] = (per_machine["sum"] / per_machine["count"] * 100).round(1)
worst = per_machine["sum"].idxmax()                          # 이상 판정이 가장 많은 설비
worst_rms = flagged[flagged["machine_id"] == worst]["rms"].mean()
print("=" * 60)
print("[5] 이상탐지 판단 문장")
print("    CASE 1 - rms 가 가장 큰 이상 줄:", loudest["machine_id"], "/ rms", loudest["rms"], "/ 정상 판정 평균의", round(loudest["rms"] / base_rms, 2), "배")
print("    CASE 2 - 세 특징이 모두 위 25 % 인 줄:", len(all_high), "개 / 그중 이상 판정", int(all_high["anomaly"].sum()), "개 / 정답이 이상", int(all_high["label"].sum()), "개")
print("    CASE 2 에서 판정이 0 인 줄 = [4] 의 놓친 줄인가:", set(all_high[all_high["anomaly"] == 0].index) == set(miss_rows.index))
print("    설비별로 모으면")
print(per_machine.sort_values("sum", ascending=False, kind="stable").to_string())
evidence = f"녹음 {per_machine.loc[worst, 'count']}개 중 {per_machine.loc[worst, 'sum']}개 이상 판정, 그 rms 평균이 정상 판정의 {worst_rms / base_rms:.2f}배"
print("    판단 문장:", judgement(worst, evidence, "이상 상태", "다음 정기 점검 때 이 설비부터 소리 원인 확인"))

# [코드 풀이]

# - `idxmax()`는 가장 큰 값이 있는 줄을 찾아요.
# - `.all(axis=1)`은 "세 칸이 모두 그런가?"예요. [4]의 `.any`는 '하나라도'였죠.
# - `groupby("machine_id")["anomaly"].agg(["sum", "count"])`는
#   설비마다 이상 판정 수와 녹음 수를 세요.
# - `kind="stable"`은 값이 같으면 원래 순서를 지키라는 말이에요.

# +------------------------------------------------------------
# | [실제 화면] 이렇게 나오면 맞습니다
# |   [5] 이상탐지 판단 문장
# |       CASE 1 - rms 가 가장 큰 이상 줄: M02 / rms 0.7632 / 정상 판정 평균의 2.32 배
# |       CASE 2 - 세 특징이 모두 위 25 % 인 줄: 35 개 / 그중 이상 판정 26 개 / 정답이 이상 35 개
# |       CASE 2 에서 판정이 0 인 줄 = [4] 의 놓친 줄인가: True
# |       설비별로 모으면
# |               sum  count  비율(%)
# |   machine_id
# |   M03           9     37   24.3
# |   M01           8     37   21.6
# |   M06           7     36   19.4
# |   M04           6     37   16.2
# |   M05           6     36   16.7
# |   M02           4     37   10.8
# |       판단 문장: M03: 녹음 37개 중 9개 이상 판정, 그 rms 평균이 정상 판정의 1.53배 -> 이상 상태. 다음 정기 점검 때 이 설비부터 소리 원인 확인
# |
# +------------------------------------------------------------

# [화면 읽기]

# - CASE 1: 가장 시끄러운 녹음은 M02예요. 정상의 2.32배예요.
# - CASE 2: 35줄이 나왔고 35줄 모두 진짜 이상이에요. 모델은 그중 26줄만 잡았어요. 나머지
#   9줄이 바로 [4]에서 놓친 줄이에요. 사람이 만든 쉬운 규칙이 모델이 놓친 것을 잡았어요.
# - 설비별로 보면 M03이 37개 중 9개(24.3%)로 가장 많아요. M02는 4개(10.8%)로 가장
#   적어요.
# - 시끄러운 녹음 하나로 고르면 M02, 이상이 잦은 설비로 고르면 M03이에요. 답이 뒤집혀요. 정비하는
#   것은 설비니까 M03을 골랐어요.

# [한 줄 정리] 무엇을 기준으로 모으느냐에 따라 점검할 설비가 바뀌어요.


# =====================================================================
# 6. 엔진 표 열기
# =====================================================================

# 이번에는 '곧 고장날까?'를 묻는 엔진 표예요. 정답 열 `failure_soon`이 믿을 만한지 확인해요.

# [직접 해 보기 (교재 29_01 실습 B-1, 앞부분)]

# - 목표: `failure_soon`의 0과 1이 몇 줄씩인지 봐요.
# - 순서: 엔진 표 열기 → `failure_soon.value_counts()`.
# - 예상: 약 1 대 5, 곧 고장이 약 17%.


engines = pd.read_csv(CMAPSS)
life = engines.groupby("unit_id")["cycle"].max()            # 엔진마다 마지막 cycle = 그 엔진의 수명
print("=" * 60)
print("[6] 엔진 표와 failure_soon")
print("    크기:", engines.shape)
print("    열:", list(engines.columns))
print("    엔진 수:", engines["unit_id"].nunique(), "/ 수명:", life.min(), "~", life.max(), "/ 가운데값:", life.median(), "/ 엔진 1:", life.loc[1])
print("    failure_soon:", engines["failure_soon"].value_counts().to_dict(), "/ 1 의 비율", round(engines["failure_soon"].mean() * 100, 1),
      "% / 0 은 1 의", round((engines["failure_soon"] == 0).sum() / (engines["failure_soon"] == 1).sum(), 1), "배")
print("    전부", len(engines), "줄에서 failure_soon == (RUL <= 30) 인가:", bool((engines["failure_soon"] == (engines["RUL"] <= 30).astype(int)).all()))
print("    엔진마다 1 인 줄 수:", engines.groupby("unit_id")["failure_soon"].sum().unique())


# [코드 풀이]

# - `groupby("unit_id")["cycle"].max()`는 엔진마다 마지막 운전 횟수를 찾아요.
#   그게 그 엔진의 수명이에요.
# - `(engines["RUL"] <= 30).astype(int)`는 남은 수명이 30 이하면 1로
#   바꿔요. 정답 열과 같은지 봐요.

# +------------------------------------------------------------
# | [실제 화면] 이렇게 나오면 맞습니다
# |   [6] 엔진 표와 failure_soon
# |       크기: (5419, 10)
# |       열: ['unit_id', 'cycle', 's2', 's3', 's4', 's7', 's11', 's15', 'RUL', 'failure_soon']
# |       엔진 수: 30 / 수명: 130 ~ 219 / 가운데값: 182.5 / 엔진 1: 209
# |       failure_soon: {0: 4489, 1: 930} / 1 의 비율 17.2 % / 0 은 1 의 4.8 배
# |       전부 5419 줄에서 failure_soon == (RUL <= 30) 인가: True
# |       엔진마다 1 인 줄 수: [31]
# |
# +------------------------------------------------------------

# [화면 읽기]

# - 엔진 30대, 5419줄이에요. 수명은 130~219 사이클이고 가운데값은 182.5예요.
# - 엔진 1은 209 사이클이에요. 19단원의 엔진 1은 147이었어요. 다른 표라는 뜻이에요.
# - 정상 4489줄, 곧 고장 930줄(17.2%)이에요. 정상이 4.8배 많아요.
# - 정답 열은 'RUL 30 이하 = 1' 규칙과 전부 같아요(True).
# - 엔진마다 1인 줄이 31줄(RUL 0~30)이에요. 30대 × 31줄 = 930줄이에요.

# [한 줄 정리] 받은 정답도 한 번 검산하고 써요.


# =====================================================================
# 7. 문제지와 정답지 나누기
# =====================================================================

# 센서 여섯 개는 문제지(X), `failure_soon`은 정답지(y)예요. 70%로 배우고 30%로 시험
# 봐요.

# [조심] RUL을 X에 넣지 마세요. 정답이 RUL로 만들어졌거든요. 답을 베끼는 셈이에요.

# [직접 해 보기 (교재 29_01 실습 B-1)]

# - 목표: 학습용과 평가용으로 나누고, 곧 고장 비율을 같게 맞춰요.
# - 순서: 센서 6개를 X, `failure_soon`을 y로 → `test_size=0.3,
#   stratify=y`로 나누기.
# - 예상: 3793줄 / 1626줄.


X = engines[SENSORS]                 # 문제지 - 센서 6개
y = engines["failure_soon"]          # 정답지 - 곧 고장(1) 인가
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42, stratify=y)
print("=" * 60)
print("[7] X 와 y 를 가르고 나누기")
print("    X 의 열:", list(X.columns), "/ RUL 이 들어 있나:", "RUL" in X.columns)
print("    학습용:", X_train.shape, "/ 평가용:", X_test.shape)
print("    1 의 비율 - 학습용", round(y_train.mean(), 4), "/ 평가용", round(y_test.mean(), 4), "/ 평가용의 1:", int(y_test.sum()), "줄")


# [코드 풀이]

# - `stratify=y`는 "0과 1의 비율을 양쪽에 똑같이 나눠"예요. 1이 17%뿐이라 필요해요.

# +------------------------------------------------------------
# | [실제 화면] 이렇게 나오면 맞습니다
# |   [7] X 와 y 를 가르고 나누기
# |       X 의 열: ['s2', 's3', 's4', 's7', 's11', 's15'] / RUL 이 들어 있나: False
# |       학습용: (3793, 6) / 평가용: (1626, 6)
# |       1 의 비율 - 학습용 0.1716 / 평가용 0.1716 / 평가용의 1: 279 줄
# |
# +------------------------------------------------------------

# [화면 읽기]

# - X에 RUL이 없어요(False).
# - 3793줄로 배우고 1626줄로 시험 봐요.
# - 곧 고장 비율은 양쪽 다 0.1716이에요. 평가용에는 279줄이 있어요.

# [한 줄 정리] 정답이 새지 않게 나누고, 비율도 맞췄어요.


# =====================================================================
# 8. 나무 100그루로 예측하기
# =====================================================================

# 랜덤 포레스트를 공부시켜요. 나무 100그루가 다수결로 답해요. 어떤 센서를 많이 썼는지도 봐요.

# [직접 해 보기 (교재 29_01 실습 B-2)]

# - 목표: 랜덤 포레스트로 곧 고장을 예측해요.
# - 순서: `n_estimators=100`으로 만들기 → `fit` → `predict` →
#   `feature_importances_`로 중요한 센서 보기.
# - 예상: 에러가 없고, 예측에 0과 1이 모두 나와요.


model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)
y_pred = model.predict(X_test)
importance = pd.Series(model.feature_importances_, index=SENSORS).sort_values(ascending=False)
print("=" * 60)
print("[8] 숲 학습·예측·중요도")
print("    예측 개수:", pd.Series(y_pred).value_counts().to_dict())
print("    중요도 (큰 순)")
print(importance.round(3).to_string())


# [코드 풀이]

# - `n_estimators=100`은 나무를 100그루 만들라는 말이에요.
# - `feature_importances_`는 판단에 많이 쓰인 센서의 점수예요.

# +------------------------------------------------------------
# | [실제 화면] 이렇게 나오면 맞습니다
# |   [8] 숲 학습·예측·중요도
# |       예측 개수: {0: 1360, 1: 266}
# |       중요도 (큰 순)
# |   s7     0.310
# |   s2     0.279
# |   s15    0.189
# |   s11    0.113
# |   s4     0.065
# |   s3     0.044
# |
# +------------------------------------------------------------

# [화면 읽기]

# - 0이 1360줄, 1이 266줄이에요. 둘 다 나왔으니 성공이에요.
# - 중요한 센서 1위는 s7(0.310), 2위는 s2(0.279)예요. 꼴찌는 s3(0.044)예요.

# [조심] 1·2위는 믿기 어려워요. 무작위 번호를 100개로 바꿔 보니 14번은 s2가 1위였어요. 가운데
# 순위도 흔들려요. 늘 그대로인 것은 꼴찌 s3뿐이었어요(아래 둘로 묶으면 s4·s3).

# [한 줄 정리] 중요도는 맨 아래 순위만 믿으세요.


# =====================================================================
# 9. 정확도에 속지 않기
# =====================================================================

# 정상이 83%인 표예요. '전부 정상'이라고만 찍어도 83점이에요. 그래서 네 칸(혼동행렬)으로 나눠 봐요.

# 20단원에서 배운 세 점수를 다시 떠올려요.

# - 정밀도: "고장!"이라고 한 것 중 진짜의 비율. 경보를 믿을 수 있나.
# - 재현율: 진짜 고장 중 잡은 비율. 얼마나 안 놓치나. 정비가 가장 챙겨요.
# - F1: 둘을 묶은 점수. 둘 다 높아야 높아요.

# [직접 해 보기 (교재 29_01 실습 B-3)]

# - 목표: 혼동행렬과 세 점수를 구하고 한 표로 봐요.
# - 순서: `confusion_matrix`(놓침 칸부터) → 점수 각각 →
#   `classification_report`.
# - 예상: 정확도 약 96%, 곧 고장 재현율 약 0.86.


all_zero = np.zeros(len(y_test), dtype=int)              # '전부 정상(0)' 이라고만 답하는 엉터리 모델
cm = confusion_matrix(y_test, y_pred)                    # [[0을 0으로, 헛맞춤], [놓침, 맞춤]]
tn, fp, fn, tp = cm.ravel()                              # 네 칸을 한 줄로 펴서 이름을 붙입니다
print("=" * 60)
print("[9] 정확도의 함정과 혼동행렬")
print("    정확도 - '전부 정상'", round(accuracy_score(y_test, all_zero) * 100, 1), "% / 숲", round(accuracy_score(y_test, y_pred) * 100, 1), "%")
print(pd.DataFrame(cm, index=["실제 0", "실제 1"], columns=["예측 0", "예측 1"]).to_string())
print("    맞춤", tp, "/ 놓침", fn, "/ 헛맞춤", fp)
print("    정밀도", round(precision_score(y_test, y_pred), 3), "/ 재현율", round(recall_score(y_test, y_pred), 3), "/ F1", round(f1_score(y_test, y_pred), 3))
print(classification_report(y_test, y_pred, digits=3))

# [코드 풀이]

# - `np.zeros(...)`는 "전부 정상(0)"이라는 엉터리 답안지예요.
# - `cm.ravel()`은 네 칸을 한 줄로 펴요. 순서는 tn, fp, fn, tp예요.

# +------------------------------------------------------------
# | [실제 화면] 이렇게 나오면 맞습니다
# |   [9] 정확도의 함정과 혼동행렬
# |       정확도 - '전부 정상' 82.8 % / 숲 96.1 %
# |         예측 0  예측 1
# |   실제 0  1322    25
# |   실제 1    38   241
# |       맞춤 241 / 놓침 38 / 헛맞춤 25
# |       정밀도 0.906 / 재현율 0.864 / F1 0.884
# |                 precision    recall  f1-score   support
# |
# |              0      0.972     0.981     0.977      1347
# |              1      0.906     0.864     0.884       279
# |
# |       accuracy                          0.961      1626
# |      macro avg      0.939     0.923     0.931      1626
# |   weighted avg      0.961     0.961     0.961      1626
# |
# +------------------------------------------------------------

# [화면 읽기]

# - '전부 정상'은 82.8%, 숲은 96.1%예요. 숲이 13.3%p 높아요.
# - 진짜 고장 279줄 중 241줄을 잡고 38줄을 놓쳤어요. 헛맞춤은 25줄이에요.
# - 재현율 0.864: 고장 100건 중 86건쯤 잡아요.
# - 정밀도 0.906: 경보 266번 중 241번이 진짜예요.
# - F1은 0.884예요.

# [한 줄 정리] 정확도 96.1%보다 '38줄을 놓쳤다'가 더 중요한 말이에요.


# =====================================================================
# 10. 경보 기준선 옮기기
# =====================================================================

# 숲은 줄마다 '곧 고장일 확률'을 말해요. 보통 0.5를 넘으면 경보를 울려요. 이 선을
# 0.3·0.5·0.7로 옮겨 봐요.

# [비유] 학교 보건실의 열 기준이에요. 37.5도를 37.0도로 내리면 아픈 아이를 덜 놓쳐요. 대신 멀쩡한
# 아이도 집에 가요. 다만 아이는 나았는지 곧 알지만, 놓친 엔진은 멈춘 뒤에야 알아요.

# - CASE 1, 24시간 도는 공장: 멈추면 손해가 커요. 선을 내려 덜 놓쳐요.
# - CASE 2, 사람이 적은 작은 공장: 헛걸음이 부담돼요. 선을 올려 확실할 때만 가요.

# [조심] `predict`는 0.5를 '초과'해야 1이에요. 그래서 이 표도 '초과(>)'로 세요. 그래야
# 0.5 줄이 [9]와 같아요.

# [직접 해 보기 (교재 29_01 실습 B-4)]

# - 목표: 점수를 정비 눈으로 읽고 두 공장에 맞는 선을 골라요.
# - 순서: 0.3·0.5·0.7에서 세 점수 → 놓침·헛맞춤 수 → 공장마다 고르기.
# - 예상: 내리면 재현율이 오르고 정밀도가 내려요. 0.5가 F1의 균형이에요.


proba = model.predict_proba(X_test)[:, 1]                # 평가용 줄마다 '1 일 확률'
rows = []
for t in (0.3, 0.5, 0.7):
    pred_t = (proba > t).astype(int)                     # 확률이 t 를 넘으면 1
    rows.append({
        "임계값": t,
        "재현율": round(recall_score(y_test, pred_t), 3),
        "정밀도": round(precision_score(y_test, pred_t), 3),
        "F1": round(f1_score(y_test, pred_t), 3),
        "놓침": int(((pred_t == 0) & (y_test == 1)).sum()),
        "헛맞춤": int(((pred_t == 1) & (y_test == 0)).sum()),
    })
print("=" * 60)
print("[10] 임계값 0.3 · 0.5 · 0.7")
print(pd.DataFrame(rows).to_string(index=False))
print("    0.5 초과로 자른 것 = predict 인가:", bool(((proba > 0.5).astype(int) == y_pred).all()), "/ 확률이 딱 0.5 인 줄:", int((proba == 0.5).sum()))


# [코드 풀이]

# - `predict_proba(X_test)[:, 1]`은 줄마다 '1일 확률'을 꺼내요.
# - `(proba > t).astype(int)`는 확률이 t를 넘으면 1이에요.
# - `rows.append({...})`는 결과를 한 줄씩 모아 표로 만들어요.

# +------------------------------------------------------------
# | [실제 화면] 이렇게 나오면 맞습니다
# |   [10] 임계값 0.3 · 0.5 · 0.7
# |    임계값   재현율   정밀도    F1  놓침  헛맞춤
# |    0.3 0.950 0.820 0.880  14   58
# |    0.5 0.864 0.906 0.884  38   25
# |    0.7 0.774 0.943 0.850  63   13
# |       0.5 초과로 자른 것 = predict 인가: True / 확률이 딱 0.5 인 줄: 4
# |
# +------------------------------------------------------------

# [화면 읽기]

# - 0.3으로 내리면 놓침이 38 → 14로 줄고, 헛맞춤은 25 → 58로 늘어요.
# - 0.7로 올리면 헛맞춤은 13으로 줄고, 놓침은 63으로 늘어요.
# - F1은 0.5에서 0.884로 셋 중 가장 높아요.
# - 24시간 공장은 0.3 쪽, 작은 공장은 0.7 쪽이에요.
# - 확률이 딱 0.5인 줄이 4개 있어요. '초과'가 아니라서 모두 0이 됐어요.

# [한 줄 정리] 기준선은 모델이 아니라 공장 사정이 정해요.


# =====================================================================
# 11. 두 모델을 함께 보기
# =====================================================================

# 이상탐지는 "지금 평소와 달라?", 고장분류는 "곧 고장날까?"를 물어요. 둘을 함께 보면 더 든든해요.

# | | 이상탐지 | 고장분류 |
# | 정답이 필요한가 | 필요 없음 | 필요함 |
# | 모델 | IsolationForest | RandomForest |
# | 자료 | 소리 | 엔진 |
# | 좋은 점 | 고장 기록이 없는 새 설비도 시작할 수 있음 | 과거 고장에서 정답을 배움 |

# 교재의 규칙은 세 가지예요. 둘 다 경고면 최우선 점검, 이상탐지만 경고면 관찰 대상, 둘 다 괜찮으면 정상
# 운영이에요. 교재에 없는 '고장분류만 경고'도 관찰 대상으로 넣었어요. '한쪽만 경고해도 무시하지 않기'가
# 교재의 규칙이니까요.

# [직접 해 보기 (교재 29_01 실습 B-5)]

# - 목표: 두 모델 결과를 한 표로 모으고 종합 판단을 써요.
# - 순서: 핵심 숫자 → 모델·데이터·결과·시사점 표 → 두 모델의 근거를 모두 넣은 판단.
# - 예상: 이상 40, F1 0.88, 재현율 0.86.


def combine(anomaly, soon):
    """이상탐지(1 = 이상)와 고장분류(1 = 곧 고장)를 정비 판단 하나로 묶습니다. 교재 표에 빠진 칸(정상+임박)까지 채웠습니다."""
    if anomaly == 1 and soon == 1:
        return "최우선 점검"
    if anomaly == 1 or soon == 1:        # 한쪽만 경고해도 무시하지 않습니다
        return "관찰 대상"
    return "정상 운영"


rule = pd.DataFrame([(a, s, combine(a, s)) for a in (1, 0) for s in (1, 0)], columns=["이상탐지", "고장분류", "정비 판단"])
summary = pd.DataFrame({
    "모델": ["IsolationForest", "RandomForest"],
    "데이터": [f"소리 {len(sound)}줄", f"엔진 평가용 {len(y_test)}줄"],
    "결과": [f"이상 {int(sound['anomaly'].sum())}줄, 정답 일치 {(sound['anomaly'] == sound['label']).mean():.3f}",
           f"재현율 {recall_score(y_test, y_pred):.3f}, F1 {f1_score(y_test, y_pred):.3f}, 놓침 {fn}"],
    "시사점": ["작게 튄 정상도 이상으로 잡는다", "놓친 줄은 따로 관찰한다"],
})
print("=" * 60)
print("[11] 두 모델 함께 보기")
print(rule.to_string(index=False))
print(summary.to_string(index=False))
print("    설비 - 소리 자료:", sorted(sound["machine_id"].unique()), "/ 엔진 자료: 엔진", engines["unit_id"].min(), "~", engines["unit_id"].max())

# [코드 풀이]

# - `if anomaly == 1 and soon == 1`은 "둘 다 경고면"이에요.
# - `if anomaly == 1 or soon == 1`은 "하나라도 경고면"이에요.
# - `for a in (1, 0) for s in (1, 0)`은 두 겹 반복이에요. 네 경우를 모두
#   만들어요.

# +------------------------------------------------------------
# | [실제 화면] 이렇게 나오면 맞습니다
# |   [11] 두 모델 함께 보기
# |    이상탐지  고장분류  정비 판단
# |       1     1 최우선 점검
# |       1     0  관찰 대상
# |       0     1  관찰 대상
# |       0     0  정상 운영
# |                모델          데이터                         결과               시사점
# |   IsolationForest      소리 220줄        이상 40줄, 정답 일치 0.918 작게 튄 정상도 이상으로 잡는다
# |      RandomForest 엔진 평가용 1626줄 재현율 0.864, F1 0.884, 놓침 38     놓친 줄은 따로 관찰한다
# |       설비 - 소리 자료: ['M01', 'M02', 'M03', 'M04', 'M05', 'M06'] / 엔진 자료: 엔진 1 ~ 30
# |
# +------------------------------------------------------------

# [화면 읽기]

# - 규칙 표의 셋째 줄(0, 1)이 새로 채운 칸이에요.
# - 소리 설비는 M01~M06, 엔진은 1~30이에요. 같은 설비가 하나도 없어요.
# - 그래서 아직은 설비마다 두 결과를 붙일 수 없어요. 그 일은 [20]에서 해요.

# [한 줄 정리] 둘 다 경고면 최우선, 하나만 경고해도 지켜봐요.


# =====================================================================
# 12. '고장나나' 말고 '언제 고장나나'
# =====================================================================

# 곧 고장(1)이라는 답은 같아도 급한 정도가 달라요. 3 사이클 남았으면 당장 멈춰야 해요. 29 사이클
# 남았으면 부품을 주문할 시간이 있어요. 그래서 남은 수명을 숫자로 맞혀요.

# [새 낱말] 분류 = 정해진 답 중 하나 고르기(0이냐 1이냐). 회귀 = 숫자를 맞히기(25, 80처럼).
# 객관식과 숫자 주관식 같아요. 다만 회귀는 맞다·틀리다가 아니라 얼마나 빗나갔는지를 재요.

# RUL은 뺄셈 하나예요. '마지막 cycle - 지금 cycle'이죠. 고장날 때까지 다 적힌 과거 자료라서
# 계산할 수 있어요. 배울 때는 과거 자료를 쓰고, 맞힐 때는 아직 고장 안 난 엔진에 써요. 이 차이가
# [19]에서 중요해져요.


soon_rows = engines.loc[X_test.index[y_pred == 1]]       # [8] 의 숲이 1(곧 고장)이라 한 평가용 줄
print("=" * 60)
print("[12] 분류는 '언제' 를 모릅니다")
print(engines[(engines["unit_id"] == 1) & engines["RUL"].isin([3, 29])][["unit_id", "cycle", "RUL", "failure_soon"]].to_string())
print("    숲이 1 이라 한", len(soon_rows), "줄의 실제 RUL:", soon_rows["RUL"].min(), "~", soon_rows["RUL"].max(), "/ 가운데값", soon_rows["RUL"].median())
print("    전부", len(engines), "줄에서 RUL == 마지막 cycle - cycle 인가:", bool((engines["RUL"] == engines["unit_id"].map(life) - engines["cycle"]).all()))

# [코드 풀이]

# - `X_test.index[y_pred == 1]`은 모델이 1이라고 한 줄의 번호예요. 그 번호로 실제
#   RUL을 꺼내요.
# - `engines["unit_id"].map(life)`는 줄마다 그 엔진의 수명을 붙여요.

# +------------------------------------------------------------
# | [실제 화면] 이렇게 나오면 맞습니다
# |   [12] 분류는 '언제' 를 모릅니다
# |        unit_id  cycle  RUL  failure_soon
# |   179        1    180   29             1
# |   205        1    206    3             1
# |       숲이 1 이라 한 266 줄의 실제 RUL: 0 ~ 47 / 가운데값 15.5
# |       전부 5419 줄에서 RUL == 마지막 cycle - cycle 인가: True
# |
# +------------------------------------------------------------

# [화면 읽기]

# - 엔진 1의 RUL 29와 RUL 3이 둘 다 1이에요. 분류는 둘을 구별하지 못해요.
# - 모델이 1이라고 한 266줄의 실제 RUL은 0~47이고 가운데값은 15.5예요. 31 이상은
#   헛맞춤이에요.
# - RUL 뺄셈 규칙은 전부 맞아요(True).

# [한 줄 정리] 분류는 '곧'만 알려 줘요. '언제'를 알려면 회귀가 필요해요.


# =====================================================================
# 13. 빗나간 거리 재기: MAE·RMSE·r2
# =====================================================================

# 숫자 맞히기는 얼마나 빗나갔는지로 채점해요. 정답이 80일 때 78은 거의 맞은 것, 30은 크게 틀린
# 것이죠. 정밀도·재현율은 여기서 안 써요.

# [새 낱말] MAE(평균 절대 오차) = 빗나간 거리의 평균. 단위가 사이클 그대로라 읽기 쉬워요.

# [새 낱말] RMSE = 빗나간 거리를 제곱해서 평균 내고(MSE), 다시 제곱근을 씌운 것. 크게 빗나간
# 것에 벌을 더 줘요.

# [새 낱말] r2(결정계수) = 평균만 찍는 것보다 얼마나 나은가. 1이면 완벽, 0이면 평균 찍기와
# 같아요. 식으로는 1 - (모델의 제곱 오차 합 ÷ 평균만 찍은 제곱 오차 합)이에요.

# [비유] 화살 쏘기예요. MAE는 과녁 가운데서 평균 몇 칸 떨어졌나예요. RMSE는 멀리 날아간 화살에
# 벌점을 더 줘요. 다만 과녁은 어느 쪽으로 빗나가도 같지만, RUL은 길게 빗나가면 사고, 짧게 빗나가면
# 비용이에요.


actual = np.array([80, 50, 100])
guess = np.array([78, 60, 95])
guess_big = np.array([80, 50, 117])      # 둘은 딱 맞히고 하나만 17 빗나감 - 차이의 합은 위와 같은 17
print("=" * 60)
print("[13] 회귀 채점 - MAE · RMSE · r2")
print("    차이(절대값):", np.abs(actual - guess), "-> MAE", round(np.abs(actual - guess).mean(), 2), "/ 함수로", round(mean_absolute_error(actual, guess), 2))
print("    MSE", mean_squared_error(actual, guess), "-> RMSE", round(np.sqrt(mean_squared_error(actual, guess)), 2))
print("    하나만 크게 빗나가면 - 차이", np.abs(actual - guess_big), "-> MAE", round(mean_absolute_error(actual, guess_big), 2),
      "/ RMSE", round(np.sqrt(mean_squared_error(actual, guess_big)), 2))
print("    r2 - 이 예측", round(r2_score(actual, guess), 3), "/ 평균만 찍으면", r2_score(actual, np.full(3, actual.mean())))


# [코드 풀이]

# - `np.abs(actual - guess)`는 빗나간 거리예요. 빼기 부호를 떼어 줘요.
# - `np.sqrt(...)`는 제곱근이에요.
# - `guess_big`은 둘은 딱 맞고 하나만 17 빗나간 예예요.
# - `np.full(3, actual.mean())`은 평균만 세 번 찍은 답안지예요.

# +------------------------------------------------------------
# | [실제 화면] 이렇게 나오면 맞습니다
# |   [13] 회귀 채점 - MAE · RMSE · r2
# |       차이(절대값): [ 2 10  5] -> MAE 5.67 / 함수로 5.67
# |       MSE 43.0 -> RMSE 6.56
# |       하나만 크게 빗나가면 - 차이 [ 0  0 17] -> MAE 5.67 / RMSE 9.81
# |       r2 - 이 예측 0.898 / 평균만 찍으면 0.0
# |
# +------------------------------------------------------------

# [화면 읽기]

# - 빗나간 거리 2·10·5의 평균은 5.67이에요. 손과 함수가 같아요.
# - 0·0·17도 MAE는 5.67로 같아요. 그런데 RMSE는 6.56에서 9.81로 커져요. 한 번 크게
#   빗나간 것을 RMSE가 잡아낸 거예요.
# - RMSE는 늘 MAE보다 크거나 같아요. 차이가 크면 '가끔 크게 빗나간다'는 신호예요.
# - r2는 0.898이고, 평균만 찍으면 0.0이에요.

# [한 줄 정리] MAE는 평균 빗나감, RMSE는 큰 실수에 더 엄한 선생님이에요.


# =====================================================================
# 14. 직선으로 남은 수명 맞히기
# =====================================================================

# 엔진이 닳으면 센서값이 한쪽으로 꾸준히 움직여요. 그 흐름을 직선 식 하나로 나타내서 RUL을 맞혀요.

# [새 낱말] 선형회귀 = 가장 잘 맞는 직선을 긋는 모델. 예측 = 절편 + 기울기1 × 센서1 + … +
# 기울기6 × 센서6. 기울기는 센서가 1 오를 때 RUL이 바뀌는 양, 절편은 시작 숫자예요.

# [새 낱말] 스케일링 = 크기가 다른 센서값을 같은 잣대로 맞추기. s3은 천 단위, s15는 한
# 자리거든요.

# [조심] 스케일러의 `fit`은 학습용에서만 해요. 평가용은 `transform`만 해요. 평가용의 평균을
# 미리 보는 것도 답이 새는 거예요.

# [직접 해 보기 (교재 29_02 실습 C-1)]

# - 목표: RUL을 정답으로 선형회귀를 학습시켜요.
# - 순서: 센서 6개를 X, RUL을 y로 → `train_test_split`(stratify 없이) →
#   `LinearRegression` 학습·예측.
# - 예상: 57.7, 60.3 같은 숫자가 나오면 성공이에요.


y_rul = engines["RUL"]                       # 정답이 RUL 로 바뀌었습니다. X 는 [7] 그대로
Xr_train, Xr_test, yr_train, yr_test = train_test_split(X, y_rul, test_size=0.3, random_state=42)
reg = LinearRegression()
reg.fit(Xr_train, yr_train)
rul_pred = reg.predict(Xr_test)
scaler = StandardScaler().fit(Xr_train)                      # 평균 · 표준편차는 학습용에서만 잽니다
scaled_model = LinearRegression().fit(scaler.transform(Xr_train), yr_train)
rul_pred_scaled = scaled_model.predict(scaler.transform(Xr_test))
print("=" * 60)
print("[14] 선형회귀로 RUL 맞히기")
print("    예측 앞 5개:", rul_pred[:5].round(1))
print("    기울기 (다른 센서는 그대로 두고 이 센서만 1 오르면 RUL 이 바뀌는 양)")
print(pd.Series(reg.coef_, index=SENSORS).round(3).to_string())
print("    절편:", round(reg.intercept_, 2))
print("    센서마다 값이 움직이는 폭(가장 큰 값 - 가장 작은 값):", (X.max() - X.min()).round(2).to_dict())
print("    스케일링 한 예측과의 차이가 0.000001 보다 작은가:", bool(np.abs(rul_pred - rul_pred_scaled).max() < 1e-6))

# [코드 풀이]

# - `y_rul = engines["RUL"]`은 정답을 남은 수명으로 바꾼 거예요. 나머지는 분류와 거의
#   같아요.
# - 숫자 맞히기라 비율을 맞출 것이 없어요. 그래서 `stratify`를 안 써요.
# - `reg.coef_`는 기울기 6개, `reg.intercept_`는 절편이에요.
# - `1e-6`은 0.000001이에요. 이보다 작은 차이는 같다고 봐요.

# +------------------------------------------------------------
# | [실제 화면] 이렇게 나오면 맞습니다
# |   [14] 선형회귀로 RUL 맞히기
# |       예측 앞 5개: [ 57.7  60.3 107.4  97.1 130.2]
# |       기울기 (다른 센서는 그대로 두고 이 센서만 1 오르면 RUL 이 바뀌는 양)
# |   s2     -6.388
# |   s3     -0.407
# |   s4     -0.600
# |   s7      7.539
# |   s11   -15.448
# |   s15   -63.253
# |       절편: 2856.99
# |       센서마다 값이 움직이는 폭(가장 큰 값 - 가장 작은 값): {'s2': 8.82, 's3': 44.37, 's4': 35.98, 's7': 11.26, 's11': 2.79, 's15': 0.85}
# |       스케일링 한 예측과의 차이가 0.000001 보다 작은가: True
# |
# +------------------------------------------------------------

# [화면 읽기]

# - 예측이 57.7, 60.3처럼 이어지는 숫자로 나와요.
# - 기울기 여섯과 절편 하나, 숫자 7개가 이 모델의 전부예요.
# - s7만 기울기가 양수예요. s7이 오르면 RUL이 길다고 읽은 거예요. 19단원에서 엔진이 닳을수록
#   sensor_7이 내려갔던 것과 맞아요.
# - 스케일링을 해도 예측이 같아요(True). 선형회귀에서는 해도 되고 안 해도 돼요.

# [조심] s15의 기울기 -63.253이 가장 커 보여도 가장 중요하다는 뜻은 아니에요. s15는 통틀어
# 0.85밖에 안 움직여요. 1 오를 일이 없죠. 움직이는 폭이 달라서 기울기끼리 바로 비교하면 안 돼요.

# [한 줄 정리] 선형회귀는 숫자 7개짜리 간단한 식이에요.


# =====================================================================
# 15. 얼마나 잘 맞혔나 채점하기
# =====================================================================

# 평가용 1626줄로 세 점수를 구해요. 그리고 '학습용 평균만 찍기'와 비교해요. 이게 회귀의
# 베이스라인이에요.

# 하나 더 확인해요. 엔진을 통째로 떼어 놓고 재도 점수가 같을까요? 줄을 섞어 나누면 같은 엔진의 옆
# 사이클을 보고 답을 외울 수도 있으니까요.

# [직접 해 보기 (교재 29_02 실습 C-2)]

# - 목표: 평균 몇 사이클 빗나갔는지 재고 정비 여유로 옮겨요.
# - 순서: MAE·RMSE·r2 계산 → 실제와 예측 나란히 보기 → 과대·과소예측 세기([16]).
# - 예상: MAE 약 12.87, RMSE 약 16.73, r2 약 0.909.


mae = mean_absolute_error(yr_test, rul_pred)
rmse = np.sqrt(mean_squared_error(yr_test, rul_pred))
mean_guess = np.full(len(yr_test), yr_train.mean())          # 학습용 RUL 평균 하나만 계속 찍는 모델
block_pred = pd.Series(0.0, index=engines.index)             # 엔진째로 뺀 예측을 채울 빈 칸
for k in range(5):
    test_units = list(range(6 * k + 1, 6 * k + 7))           # [1~6] -> [7~12] -> ... -> [25~30]
    is_test = engines["unit_id"].isin(test_units)
    block_model = LinearRegression().fit(X[~is_test], y_rul[~is_test])     # 나머지 24대로만 학습
    block_pred[is_test] = block_model.predict(X[is_test])
print("=" * 60)
print("[15] MAE · RMSE · r2 로 채점")
print(pd.DataFrame({"실제 RUL": yr_test.to_numpy()[:8], "예측 RUL": rul_pred[:8].round(1)}).T.to_string())
print("    MAE", round(mae, 2), "/ RMSE", round(rmse, 2), "/ r2", round(r2_score(yr_test, rul_pred), 3))
print("    (가) 평균만 찍으면 - MAE", round(mean_absolute_error(yr_test, mean_guess), 2), "/ RMSE", round(np.sqrt(mean_squared_error(yr_test, mean_guess)), 2))
print("    (나) 엔진째로 나누면 - MAE", round(mean_absolute_error(y_rul, block_pred), 2), "/ RMSE", round(np.sqrt(mean_squared_error(y_rul, block_pred)), 2))


# [코드 풀이]

# - `mean_guess`는 평균 하나만 계속 찍은 답안지예요.
# - `for k in range(5)`는 엔진 30대를 6대씩 다섯 묶음으로 나눠 돌려요. 묶음마다 나머지
#   24대로 배우고 그 6대를 맞혀요.
# - `~is_test`의 `~`는 '반대'예요. 시험용이 아닌 줄, 곧 학습용이에요.

# +------------------------------------------------------------
# | [실제 화면] 이렇게 나오면 맞습니다
# |   [15] MAE · RMSE · r2 로 채점
# |              0     1      2      3      4     5     6      7
# |   실제 RUL  58.0  71.0  109.0  127.0  140.0  67.0  78.0  158.0
# |   예측 RUL  57.7  60.3  107.4   97.1  130.2  58.1  55.8  119.8
# |       MAE 12.87 / RMSE 16.73 / r2 0.909
# |       (가) 평균만 찍으면 - MAE 47.18 / RMSE 55.48
# |       (나) 엔진째로 나누면 - MAE 12.98 / RMSE 16.77
# |
# +------------------------------------------------------------

# [화면 읽기]

# - 58을 57.7로 거의 맞힌 줄도 있고, 127을 97.1로 크게 틀린 줄도 있어요.
# - MAE 12.87, RMSE 16.73, r2 0.909예요. RMSE가 MAE의 약 1.3배라 크게
#   벌어지지는 않았어요.
# - (가) 평균만 찍으면 MAE가 47.18이에요. 모델이 12.87로 확 줄였어요.
# - (나) 엔진째로 떼어 재도 MAE 12.98로 거의 같아요. 숫자 7개짜리 모델은 외울 자리가 없거든요.
#   그래도 원칙은 엔진째로 나누기예요.

# [한 줄 정리] 이 모델은 평균 12.87 사이클쯤 빗나가요.


# =====================================================================
# 16. 길게 빗나가면 위험해요
# =====================================================================

# 같은 크기로 빗나가도 방향에 따라 위험이 달라요.

# [새 낱말] 과대예측 = 남은 수명을 실제보다 길게 본 것. 정비를 미루다 고장나요. 위험해요. 과소예측 =
# 짧게 본 것. 일찍 정비하니 돈은 들지만 사고는 없어요.


# MAE는 방향을 지워 버려요. 그래서 과대예측이 몇 건인지 따로 세요. 고장이 가까운 줄(실제 RUL 30
# 이하)과 한참 남은 줄(100 초과)도 나눠 봐요.


err = rul_pred - yr_test.to_numpy()             # + 면 실제보다 길게 본 것(과대), - 면 짧게 본 것(과소)
near_end = yr_test.to_numpy() <= 30             # 끝 무렵 - 실제로 곧 고장인 줄
far_away = yr_test.to_numpy() > 100             # 아직 한참 남은 줄
print("=" * 60)
print("[16] 과대예측과 과소예측")
print("    과대예측", int((err > 0).sum()), "줄 / 과소예측", int((err < 0).sum()), "줄 / 딱 맞음", int((err == 0).sum()), "줄")
print("    실제 RUL 30 이하", int(near_end.sum()), "줄 중 과대예측", int((err[near_end] > 0).sum()), "줄,", round((err[near_end] > 0).mean() * 100, 1), "%")
print("    실제 RUL 100 초과", int(far_away.sum()), "줄 중 과대예측", int((err[far_away] > 0).sum()), "줄,", round((err[far_away] > 0).mean() * 100, 1), "%")
print("    실제는 30 이하인데 예측은 30 을 넘은 줄:", int((near_end & (rul_pred > 30)).sum()), "/", int(near_end.sum()))
print("    30 넘게 빗나간 줄:", int((np.abs(err) > 30).sum()), "/ 가장 길게 본 것 +", round(err.max(), 1), "/ 가장 짧게 본 것", round(err.min(), 1))

fig, ax = plt.subplots(figsize=(6, 6))
ax.scatter(yr_test, rul_pred, s=6, alpha=0.4, color="tab:blue")
ax.plot([0, 220], [0, 220], color="black", linewidth=1, label="예측 = 실제")
ax.axvline(30, color="tab:red", linestyle="--", linewidth=1, label="RUL 30")
ax.axhline(30, color="tab:red", linestyle="--", linewidth=1)
ax.set_xlabel("실제 RUL")
ax.set_ylabel("예측 RUL")
ax.set_title("대각선 위 = 과대예측(위험), 아래 = 과소예측")
ax.legend()
fig.tight_layout()
fig.savefig(os.path.join(OUT, "그림2_RUL_실제와_예측.png"), dpi=120)
print("    그림 저장:", OUT_SHOW + "/그림2_RUL_실제와_예측.png")
plt.show()
plt.close(fig)

# [코드 풀이]

# - `err = rul_pred - 실제`예요. 양수면 길게 본 것, 음수면 짧게 본 것이에요.
# - `ax.plot([0, 220], [0, 220])`은 대각선이에요. 이 선 위의 점은 예측과 실제가
#   똑같아요.

# +------------------------------------------------------------
# | [실제 화면] 이렇게 나오면 맞습니다
# |   [16] 과대예측과 과소예측
# |       과대예측 781 줄 / 과소예측 845 줄 / 딱 맞음 0 줄
# |       실제 RUL 30 이하 287 줄 중 과대예측 163 줄, 56.8 %
# |       실제 RUL 100 초과 720 줄 중 과대예측 274 줄, 38.1 %
# |       실제는 30 이하인데 예측은 30 을 넘은 줄: 36 / 287
# |       30 넘게 빗나간 줄: 129 / 가장 길게 본 것 + 65.6 / 가장 짧게 본 것 -47.2
# |       그림 저장: outputs/21_정비판단_RUL/그림2_RUL_실제와_예측.png
# |
# +------------------------------------------------------------

# [화면 읽기]

# - 과대예측 781줄, 과소예측 845줄이에요.
# - 고장이 가까운 287줄에서는 과대예측이 56.8%예요. 한참 남은 720줄에서는 38.1%예요. 끝
#   무렵에 "아직 남았네" 하는 위험한 쪽으로 기울어요.
# - 실제는 30 이하인데 30을 넘는다고 본 줄이 36줄이에요. 당장 정비해야 하는데 빠진 거예요.
# - 30 넘게 빗나간 줄도 129개예요. 가장 심한 줄은 65.6 사이클이나 길게 봤어요.
# - 그림에서 대각선 위가 과대예측이에요. 세로 점선 왼쪽, 가로 점선 위가 가장 위험한 자리(36줄)예요.
# - 점들이 오른쪽 위에서 휘어요. 직선 하나로는 이 휨을 못 따라가요.

# [한 줄 정리] 얼마나 빗나갔나보다 '어느 쪽으로' 빗나갔나가 더 중요할 때가 있어요.


# =====================================================================
# 17. 등급 매기기와 안전 여유
# =====================================================================

# 예측 RUL을 세 등급으로 바꿔요. 그리고 'MAE만큼 여유를 두면 안전할까?'를 확인해요.

# | 예측 RUL | 등급 | 할 일 |
# | 30 이하 | 즉시정비 | 당장 점검 |
# | 30 초과 60 이하 | 계획정비 | 다음 일정으로 잡기 |
# | 60 초과 | 정상운영 | 그대로 운영 |

# 선을 높이면 안전하지만 돈이 들어요. 낮추면 싸지만 위험해요. 함께 정하는 약속이에요.

# [새 낱말] 안전 여유 = 예측 앞뒤로 두는 여분. 교재는 MAE만큼 두라고 해요. 예측이 25이고 MAE가
# 13이면 12~38로 봐요.

# [조심] 교재 표는 '30 이하'와 '30~60'이라 30이 두 칸에 걸려요. 이 단원은 30을 즉시정비에
# 넣어요.

# [직접 해 보기 (교재 29_02 실습 C-3)]

# - 목표: 예측 RUL로 등급과 판단 문장을 만들어요.
# - 순서: 음수 예측은 0으로 → 등급 매기기 → MAE 여유를 넣어 문장 쓰기.
# - 예상: 예측 약 25, MAE 13이면 12~38 범위.


rul_clip = np.clip(rul_pred, 0, None)                    # 0 보다 작으면 0 으로. None = 위쪽은 자르지 않음
grade = pd.cut(rul_clip, bins=BINS, labels=GRADES)       # BINS = [-무한대, 30, 60, 무한대]
print("=" * 60)
print("[17] 등급 정책과 MAE 안전 여유")
print("    음수 예측:", int((rul_pred < 0).sum()), "줄 -> 자른 뒤 가장 작은 값", rul_clip.min())
print("    경계 확인 - 30, 30.1, 60, 60.1 ->", list(pd.cut([30, 30.1, 60, 60.1], bins=BINS, labels=GRADES)))
print("    평가용 등급:", pd.Series(grade).value_counts().reindex(GRADES).to_dict())
print("    교재 예 - 예측 25, MAE 13 ->", 25 - 13, "~", 25 + 13)
print("    |오차| 가 MAE", round(mae, 2), "안에 드는 줄:", round((np.abs(err) <= mae).mean() * 100, 1), "%")
print("    과대예측이 MAE 를 넘은 줄:", int((err > mae).sum()), "/ 열에 아홉(90 %)을 덮는 여유:", round(np.quantile(np.abs(err), 0.9), 1))

# [코드 풀이]

# - `np.clip(rul_pred, 0, None)`은 0보다 작은 값을 0으로 올려요. 남은 수명이
#   음수일 수는 없으니까요.
# - `pd.cut(값, bins=경계, labels=이름)`은 숫자를 구간 이름으로 바꿔요. 왼쪽 끝은 빼고
#   오른쪽 끝은 넣어요.
# - `.reindex(GRADES)`는 순서를 즉시·계획·정상으로 고정해요.
# - `np.quantile(값, 0.9)`는 작은 쪽부터 90%째 값이에요.

# +------------------------------------------------------------
# | [실제 화면] 이렇게 나오면 맞습니다
# |   [17] 등급 정책과 MAE 안전 여유
# |       음수 예측: 28 줄 -> 자른 뒤 가장 작은 값 0.0
# |       경계 확인 - 30, 30.1, 60, 60.1 -> ['즉시정비', '계획정비', '계획정비', '정상운영']
# |       평가용 등급: {'즉시정비': 271, '계획정비': 263, '정상운영': 1092}
# |       교재 예 - 예측 25, MAE 13 -> 12 ~ 38
# |       |오차| 가 MAE 12.87 안에 드는 줄: 59.6 %
# |       과대예측이 MAE 를 넘은 줄: 304 / 열에 아홉(90 %)을 덮는 여유: 28.4
# |
# +------------------------------------------------------------

# [화면 읽기]

# - 음수 예측 28줄을 0으로 바꿨어요.
# - 30은 즉시정비, 30.1은 계획정비, 60은 계획정비, 60.1은 정상운영이에요.
# - 1626줄이 즉시정비 271, 계획정비 263, 정상운영 1092로 나뉘어요.
# - MAE 여유 안에 든 줄은 59.6%뿐이에요. 열에 넷은 벗어나요. 위험한 쪽으로 벗어난 줄도
#   304개예요.

# [조심] 교재는 'MAE 13이면 여유 13을 두면 된다'고 해요. 하지만 MAE는 평균이지 보장이
# 아니에요. 열에 아홉을 덮으려면 28.4는 둬야 해요. 얼마나 둘지는 사람이 정해요.

# [한 줄 정리] 평균 오차만큼 여유를 둬도 열에 넷은 빗나가요.


# =====================================================================
# 18. 엔진 30대에 등급 매기기
# =====================================================================

# 이제 모두 합쳐요. 교재의 D 실습 다섯 개는 앞에서 한 것을 엮어요.

# - D-1: 소리 이상탐지([2]~[5])를 리포트로 정리하기
# - D-2: 엔진 고장 분류([7]~[9])를 리포트로 정리하기
# - D-3: 엔진 30대의 '지금'에 등급 매기기(이 섹션)
# - D-4·D-5: 종합 해석과 최종 리포트([20])

# [새 낱말] 스냅샷(snapshot) = 한 순간을 찍은 사진. 여기서는 엔진마다 '지금' 한 줄이에요.

# 이 표에는 정답(RUL, `failure_soon`)도 들어 있어요. 예측에는 센서 여섯 개만 써요. 정답은
# [19]의 확인과 [20]의 채점에만 써요.

# [직접 해 보기 (교재 29_02 실습 D-3)]

# - 목표: 스냅샷으로 RUL을 예측하고 세 등급을 매겨요.
# - 순서: [14]의 모델로 예측 → 음수는 0으로, 등급 매기기 → 등급별 엔진 수와 MAE 적기.
# - 예상: 즉시정비 약 7대, 계획정비 약 13대, 정상운영 약 10대.


snap = pd.read_csv(SNAPSHOT)
print("=" * 60)
print("[18] 스냅샷 30대에 등급 매기기")
print(snap.head(3).to_string())
print("    크기:", snap.shape, "/ float64 인 열:", int((snap.dtypes == "float64").sum()), "개")
snap = snap.astype({"unit_id": int, "cycle": int, "RUL": int, "failure_soon": int})    # 번호 · 횟수 · 정답은 정수로
snap_pred = np.clip(reg.predict(snap[SENSORS]), 0, None)
snap["예측 RUL"] = snap_pred.round(1)
snap["등급"] = pd.cut(snap_pred, bins=BINS, labels=GRADES)
life_pct = snap["cycle"] / snap["unit_id"].map(life) * 100      # 지금 cycle 이 그 엔진 수명의 몇 % 지점인가
print("    엔진마다 한 줄인가:", snap["unit_id"].is_unique, "/ 지금이 수명의", round(life_pct.min(), 1), "~", round(life_pct.max(), 1), "% 지점")
print("    등급별 엔진 수:", snap["등급"].value_counts().reindex(GRADES).to_dict(), "/ 함께 적을 MAE", round(mae, 2))
urgent = snap[snap["등급"] == "즉시정비"].sort_values("예측 RUL", kind="stable")
print("    즉시정비 - 예측 RUL 작은 순 {엔진: 예측 RUL}:", urgent.set_index("unit_id")["예측 RUL"].to_dict())

# [코드 풀이]

# - `snap.astype({...: int})`는 고른 열만 정수로 바꿔요. 엔진 번호가 1.0처럼 소수로
#   저장돼 있어서요.
# - `is_unique`는 겹치는 번호가 없는지 물어봐요.
# - `life_pct`는 지금이 그 엔진 수명의 몇 % 지점인지예요.

# +------------------------------------------------------------
# | [실제 화면] 이렇게 나오면 맞습니다
# |   [18] 스냅샷 30대에 등급 매기기
# |      unit_id  cycle      s2       s3       s4      s7    s11    s15    RUL  failure_soon
# |   0      1.0  105.0  645.14  1590.75  1408.97  551.18  48.47  8.705  104.0           0.0
# |   1      2.0  119.0  645.41  1594.91  1409.45  550.40  48.68  8.682   97.0           0.0
# |   2      3.0   80.0  645.03  1600.04  1418.79  549.96  48.63  8.749   52.0           0.0
# |       크기: (30, 10) / float64 인 열: 10 개
# |       엔진마다 한 줄인가: True / 지금이 수명의 50.2 ~ 95.5 % 지점
# |       등급별 엔진 수: {'즉시정비': 7, '계획정비': 13, '정상운영': 10} / 함께 적을 MAE 12.87
# |       즉시정비 - 예측 RUL 작은 순 {엔진: 예측 RUL}: {10: 5.5, 20: 12.6, 30: 14.1, 19: 18.6, 17: 21.2, 9: 26.7, 29: 28.2}
# |
# +------------------------------------------------------------

# [화면 읽기]

# - 엔진마다 한 줄이에요(True). 수명을 반쯤 쓴 엔진(50.2%)부터 거의 다 쓴 엔진(95.5%)까지
#   있어요.
# - 즉시정비 7, 계획정비 13, 정상운영 10이에요.
# - 가장 급한 것은 엔진 10이에요. 5.5 사이클 남았다고 예측했어요.

# [조심] 이 30줄은 처음 보는 엔진이 아니에요. 모두 학습 표에 이미 있는 줄이에요. 다음 섹션에서
# 확인해요.

# [한 줄 정리] 엔진 30대 중 7대가 즉시정비, 1순위는 엔진 10이에요.


# =====================================================================
# 19. 이미 본 문제로 시험 본 건 아닐까?
# =====================================================================

# 스냅샷은 '새 엔진'을 맞히는 연습이에요. 그러려면 그 엔진이 학습에 없어야 해요. 정말 그런지 확인해요.

# 1. 스냅샷 줄이 학습 표에 똑같이 있나?
# 2. 모델이 배울 때 그 줄을 봤나?
# 3. 그 엔진을 통째로 빼고 다시 배우면 답이 바뀌나?

# [새 낱말] 누수(leakage) = 시험 답이 공부할 때 새어 들어간 것. 점수가 진짜 실력보다 좋게
# 나와요.

# [비유] 풀어 본 문제를 그대로 낸 시험이에요. 공식을 이해한 아이는 새 문제도 잘 풀어요. 답만 외운
# 아이는 본 문제만 잘 풀어요. 다만 모델은 "이거 본 문제예요"라고 말하지 않아요. 그 줄을 빼고 다시
# 재야만 알아요.


def row_key(table):
    """'엔진 번호-사이클' 이름표를 만듭니다. 예) '10-169' = 엔진 10 의 169번째 사이클."""
    return table["unit_id"].astype(str) + "-" + table["cycle"].astype(str)


cols = list(engines.columns)                                         # 엔진 표의 10열
same_rows = snap[cols].merge(engines, on=cols, how="inner")          # 10열이 전부 같은 줄만 남습니다
seen_by_reg = row_key(snap).isin(row_key(engines.loc[Xr_train.index]))       # [14] 선형회귀가 학습에서 본 줄인가
seen_by_forest = row_key(snap).isin(row_key(engines.loc[X_train.index]))     # [8] 숲이 학습에서 본 줄인가
fair_rul = pd.Series(0.0, index=snap.index)          # 엔진째로 뺀 선형회귀의 RUL 예측
fair_proba = pd.Series(0.0, index=snap.index)        # 엔진째로 뺀 숲의 '곧 고장' 확률
for k in range(5):
    test_units = list(range(6 * k + 1, 6 * k + 7))
    train_rows = ~engines["unit_id"].isin(test_units)         # 이 6대는 학습에서 통째로 뺍니다
    pick = snap["unit_id"].isin(test_units)                   # 맞힐 것은 이 6대의 스냅샷 줄
    fair_rul[pick] = LinearRegression().fit(X[train_rows], y_rul[train_rows]).predict(snap.loc[pick, SENSORS])
    forest = RandomForestClassifier(n_estimators=100, random_state=42).fit(X[train_rows], y[train_rows])
    fair_proba[pick] = forest.predict_proba(snap.loc[pick, SENSORS])[:, 1]
fair_rul = fair_rul.clip(lower=0)
fair_grade = pd.cut(fair_rul, bins=BINS, labels=GRADES)
forest_right = model.predict(snap[SENSORS]) == snap["failure_soon"]       # [8] 숲(본 줄 포함)이 맞혔나
fair_right = (fair_proba > 0.5).astype(int) == snap["failure_soon"]       # 엔진째로 뺀 숲이 맞혔나
print("=" * 60)
print("[19] 스냅샷은 새 엔진이 아닙니다")
print("    ① 학습 표에 10열이 똑같은 줄이 있는 스냅샷:", len(same_rows), "/", len(snap))
print("    ② [14] 선형회귀가 학습에서 본 줄:", int(seen_by_reg.sum()), "/ [8] 숲이 학습에서 본 줄:", int(seen_by_forest.sum()))
print("    ③ 선형회귀 등급 - 본 줄 그대로", snap["등급"].value_counts().reindex(GRADES).tolist(),
      "/ 엔진째로 빼고", fair_grade.value_counts().reindex(GRADES).tolist())
print("       등급이 바뀐 엔진:", snap.loc[snap["등급"] != fair_grade, "unit_id"].tolist(), "/ 예측이 가장 많이 바뀐 폭:", round((snap_pred - fair_rul).abs().max(), 1))
print("       숲의 곧 고장 맞힘 - 본 줄 그대로", int(forest_right.sum()), "/", len(snap), "(본 줄", int(seen_by_forest.sum()), "개 중", int(forest_right[seen_by_forest].sum()), "개)")
print("                         엔진째로 빼고", int(fair_right.sum()), "/", len(snap), "- 틀린 엔진", snap.loc[~fair_right, "unit_id"].tolist())

# [코드 풀이]

# - `row_key`는 '10-169'(엔진 10의 169번째 사이클) 같은 이름표를 만들어요. 이름표로 본
#   줄인지 찾아요.
# - `merge(engines, on=cols, how="inner")`는 10열이 모두 같은 줄만 남겨요.
# - `for k in range(5)`는 [15]처럼 6대씩 빼고 다시 배워요.
# - `fair_`가 붙은 것은 그 엔진을 안 보고 맞힌 '공평한' 예측이에요.

# +------------------------------------------------------------
# | [실제 화면] 이렇게 나오면 맞습니다
# |   [19] 스냅샷은 새 엔진이 아닙니다
# |       ① 학습 표에 10열이 똑같은 줄이 있는 스냅샷: 30 / 30
# |       ② [14] 선형회귀가 학습에서 본 줄: 20 / [8] 숲이 학습에서 본 줄: 27
# |       ③ 선형회귀 등급 - 본 줄 그대로 [7, 13, 10] / 엔진째로 빼고 [7, 12, 11]
# |          등급이 바뀐 엔진: [25] / 예측이 가장 많이 바뀐 폭: 2.0
# |          숲의 곧 고장 맞힘 - 본 줄 그대로 29 / 30 (본 줄 27 개 중 27 개)
# |                            엔진째로 빼고 26 / 30 - 틀린 엔진 [8, 17, 27, 28]
# |
# +------------------------------------------------------------

# [화면 읽기]

# - 스냅샷 30줄이 모두 학습 표에 똑같이 있어요. 선형회귀는 그중 20줄, 숲은 27줄을 정답과 함께 이미
#   봤어요.
# - 선형회귀는 엔진을 빼도 거의 같아요. 7·13·10이 7·12·11이 됐어요. 바뀐 것은 엔진 25
#   하나예요. '이해한 아이'예요.
# - 숲은 달라요. 본 27줄은 모두 맞혔어요. 그런데 엔진을 빼니 30대 중 29대에서 26대로 떨어졌어요.
#   틀린 엔진은 8·17·27·28이에요. '외운 아이'예요.
# - 그래서 [20]의 리포트는 엔진을 뺀 예측으로 써요.

# [조심] 예측할 줄이 학습에 있었는지 먼저 확인하세요. 있었다면 그 엔진을 빼고 다시 재요. 숲처럼 외울 수
# 있는 모델일수록 꼭 해야 해요.

# [한 줄 정리] 이미 본 문제의 점수는 진짜 실력이 아니에요.


# =====================================================================
# 20. 최종 리포트 만들기
# =====================================================================

# 엔진 30대에 두 결과를 붙여요. 선형회귀의 남은 수명과 숲의 곧 고장 확률이에요. 리포트는 분석 개요·모델
# 결과·정비 판단 세 부분이에요. 가장 중요한 것은 마지막 정비 판단이에요.

# - 최우선 점검: 즉시정비이고, 숲도 곧 고장이라고 한 엔진(확률 0.5 초과).
# - 추가 관찰: 계획정비지만 MAE만큼 당기면 30 이하인 엔진, 또는 숲만 곧 고장이라고 한 엔진.


# [직접 해 보기 (교재 29_02 실습 D-4·D-5)]

# - 목표: 세 모델 결과를 한 표로 모아 급한 순서를 정하고, 최우선 엔진의 문장을 써요.
# - 순서: 모델·데이터·결과·시사점 표 → 최우선 정렬 → 추가 관찰 → 최우선 문장 → 동료와 바꿔 읽기.
# - 예상: 리포트 세 부분이 다 있고, 문장에 네 요소가 다 들어가요.


summary.loc[len(summary)] = ["LinearRegression", f"엔진 평가용 {len(yr_test)}줄", f"MAE {mae:.2f}, RMSE {rmse:.2f}", "MAE 여유로는 모자란다"]
report = pd.DataFrame({
    "unit_id": snap["unit_id"],
    "예측 RUL": fair_rul.round(1),
    "등급": fair_grade,
    "곧 고장 확률": fair_proba.round(2),
    "실제 RUL": snap["RUL"],                         # 정답 - ⑥ 채점과 그림 ③ 의 점
})
SHOW = ["unit_id", "예측 RUL", "등급", "곧 고장 확률"]  # 리포트에 보이는 열(정답은 숨깁니다)
top = report[(report["등급"] == "즉시정비") & (fair_proba > 0.5)].sort_values("예측 RUL", kind="stable")
watch = report[((report["등급"] == "계획정비") & (fair_rul - mae <= 30)) | ((report["등급"] != "즉시정비") & (fair_proba > 0.5))]
first = top.iloc[0]                                  # 1순위 엔진
evidence = (f"예측 RUL {first['예측 RUL']} 사이클(MAE {mae:.1f} 만큼 앞뒤로 두면 {max(first['예측 RUL'] - mae, 0):.1f} ~ "
            f"{first['예측 RUL'] + mae:.1f}), 곧 고장 확률 {first['곧 고장 확률']}")
truly_soon = report[report["실제 RUL"] <= 30]["unit_id"]          # 정답 - 실제로 30 이하였던 엔진
caught_top = sorted(set(truly_soon) & set(top["unit_id"]))
caught_watch = sorted(set(truly_soon) & set(watch["unit_id"]))
missed = sorted(set(truly_soon) - set(top["unit_id"]) - set(watch["unit_id"]))
wide_margin = np.quantile(np.abs(err), 0.9)                      # [17] 의 '열에 아홉' 여유
wide = report[((report["등급"] == "계획정비") & (fair_rul - wide_margin <= 30)) | ((report["등급"] != "즉시정비") & (fair_proba > 0.5))]
print("=" * 60)
print("[20] 엔진별 종합과 최종 판단 리포트")
print("    ① 분석 개요 - 소리", len(sound), "줄(설비 6대) · 엔진", len(engines), "줄(30대) · 스냅샷", len(snap), "대")
print("    ② 모델 결과")
print(summary.to_string(index=False))
print("    ③ 최우선 점검 - 즉시정비이고 숲도 곧 고장")
print(top[SHOW].to_string(index=False))
print("    ④ 추가 관찰 - 계획정비지만 MAE 만큼 당기면 30 이하, 또는 숲만 곧 고장")
print(watch[SHOW].to_string(index=False))
print("    ⑤ 1순위 판단 문장")
print("     ", judgement(f"엔진 {first['unit_id']}", evidence, "즉시정비", "다음 운전 전에 점검하고 교체 부품 준비"))
print("    ⑥ 정답 대조 - 실제 RUL 30 이하였던 엔진", sorted(truly_soon))
print("       최우선으로 잡음", caught_top, "/ 관찰로 잡음", caught_watch, "/ 놓침", missed)
print(report[report["unit_id"].isin(missed)].to_string(index=False))
print("       여유를", round(wide_margin, 1), "로 넓히면 관찰 대상이", len(watch), "대 ->", len(wide), "대 / 놓친 엔진이 들어가나:", set(missed) <= set(wide["unit_id"]))

order = report.sort_values("예측 RUL", kind="stable")
fig, ax = plt.subplots(figsize=(7, 7))
ax.barh(order["unit_id"].astype(str), order["예측 RUL"], color=[GRADE_COLOR[g] for g in order["등급"]])
ax.scatter(order["실제 RUL"], order["unit_id"].astype(str), color="black", s=14, zorder=3, label="실제 RUL (정답)")
ax.axvline(30, color="gray", linestyle="--", linewidth=1)
ax.axvline(60, color="gray", linestyle="--", linewidth=1)
ax.invert_yaxis()                                    # 예측 RUL 이 가장 작은(급한) 엔진이 맨 위로
ax.set_xlabel("RUL (사이클)  - 점선은 30 · 60")
ax.set_ylabel("엔진 번호")
ax.set_title("엔진 30대 - 막대는 예측 RUL(빨강 즉시 · 주황 계획 · 초록 정상), 점은 실제")
ax.legend()
fig.tight_layout()
fig.savefig(os.path.join(OUT, "그림3_스냅샷_등급.png"), dpi=120)
print("    그림 저장:", OUT_SHOW + "/그림3_스냅샷_등급.png")
plt.show()
plt.close(fig)

# [코드 풀이]

# - `summary.loc[len(summary)] = [...]`는 표 맨 아래에 한 줄을 더해요.
# - `top`은 최우선 점검, `watch`는 추가 관찰 엔진이에요. `&`는 '그리고', `|`는
#   '또는'이에요.
# - `set(a) & set(b)`는 둘 다에 있는 것, `set(a) - set(b)`는 a에만 있는
#   것이에요.
# - `ax.invert_yaxis()`는 가장 급한 엔진을 그림 맨 위로 올려요.

# +------------------------------------------------------------
# | [실제 화면] 이렇게 나오면 맞습니다
# |   [20] 엔진별 종합과 최종 판단 리포트
# |       ① 분석 개요 - 소리 220 줄(설비 6대) · 엔진 5419 줄(30대) · 스냅샷 30 대
# |       ② 모델 결과
# |                 모델          데이터                         결과               시사점
# |    IsolationForest      소리 220줄        이상 40줄, 정답 일치 0.918 작게 튄 정상도 이상으로 잡는다
# |       RandomForest 엔진 평가용 1626줄 재현율 0.864, F1 0.884, 놓침 38     놓친 줄은 따로 관찰한다
# |   LinearRegression 엔진 평가용 1626줄      MAE 12.87, RMSE 16.73     MAE 여유로는 모자란다
# |       ③ 최우선 점검 - 즉시정비이고 숲도 곧 고장
# |    unit_id  예측 RUL   등급  곧 고장 확률
# |         10     5.6 즉시정비     0.99
# |         20    12.3 즉시정비     0.97
# |         30    14.1 즉시정비     0.98
# |         19    18.6 즉시정비     0.90
# |         17    21.8 즉시정비     0.86
# |          9    27.7 즉시정비     0.70
# |         29    28.7 즉시정비     0.81
# |       ④ 추가 관찰 - 계획정비지만 MAE 만큼 당기면 30 이하, 또는 숲만 곧 고장
# |    unit_id  예측 RUL   등급  곧 고장 확률
# |          8    37.0 계획정비     0.28
# |         18    35.6 계획정비     0.33
# |         26    37.8 계획정비     0.19
# |         27    31.3 계획정비     0.54
# |       ⑤ 1순위 판단 문장
# |         엔진 10: 예측 RUL 5.6 사이클(MAE 12.9 만큼 앞뒤로 두면 0.0 ~ 18.5), 곧 고장 확률 0.99 -> 즉시정비. 다음 운전 전에 점검하고 교체 부품 준비
# |       ⑥ 정답 대조 - 실제 RUL 30 이하였던 엔진 [8, 9, 10, 19, 20, 28, 29, 30]
# |          최우선으로 잡음 [9, 10, 19, 20, 29, 30] / 관찰로 잡음 [8] / 놓침 [28]
# |    unit_id  예측 RUL   등급  곧 고장 확률  실제 RUL
# |         28    44.9 계획정비     0.08      29
# |          여유를 28.4 로 넓히면 관찰 대상이 4 대 -> 11 대 / 놓친 엔진이 들어가나: True
# |       그림 저장: outputs/21_정비판단_RUL/그림3_스냅샷_등급.png
# |
# +------------------------------------------------------------

# [화면 읽기]

# - 최우선 점검은 7대예요. 1순위는 엔진 10이에요. 예측이 [18]의 5.5에서 5.6으로 조금 달라요.
#   엔진을 빼고 맞힌 값이라서요.
# - 추가 관찰은 4대(8·18·26·27)예요. 27은 숲이 곧 고장(0.54)이라고 한 엔진이기도 해요.
# - 1순위 문장에 네 요소가 다 있어요. 대상은 엔진 10, 근거는 예측 RUL과 확률, 판단은 즉시정비,
#   조치는 점검과 부품 준비예요.
# - 정답과 맞춰 보면, 실제로 30 이하였던 8대 중 6대는 최우선으로, 엔진 8은 관찰로 잡았어요. 엔진
#   28은 놓쳤어요.
# - 엔진 28은 실제 29인데 44.9로 예측했어요. 숲의 확률도 0.08이에요. 두 모델이 같은 센서를
#   보니 같이 속았어요.
# - 여유를 28.4로 넓히면 28도 잡혀요. 대신 관찰할 엔진이 4대에서 11대로 늘어요.
# - 그림의 막대는 예측, 검은 점은 실제예요. 막대가 점보다 길면 과대예측이에요.

# [조심] 두 모델이 같은 말을 해도 근거가 두 배가 되지는 않아요. 같은 센서를 보기 때문이에요.

# [한 줄 정리] 리포트의 끝은 '어느 엔진을 왜, 어떻게 하라'는 문장이에요.


# =====================================================================
# 정리. 외울 것 다섯
# =====================================================================

# 기억나지 않는 것은 괄호 속 섹션으로 돌아가 다시 보세요.

# 1. 모델 숫자는 판단 문장으로 바꿔요. 대상·근거(숫자)·판단·조치를 다 넣어요.
#    ([1]·[5]·[20])
# 2. 한 줄이 무엇인지부터 봐요. 녹음 한 조각인가, 설비 한 대인가. ([2]·[5])
# 3. 분류는 정확도 말고 놓침부터 세요. 임계값은 공장 사정이 정해요. ([9]·[10])
# 4. 회귀는 MAE·RMSE로 거리를 재고 과대예측을 따로 세요. MAE 여유는 보장이 아니에요.
#    ([15]~[17])
# 5. 예측할 줄이 학습에 있었는지 확인해요. 외우는 모델일수록 엔진째로 빼고 다시 재요. ([19])

# [한 줄 정리] 모델은 도구일 뿐이에요. 무엇을 판단하고 어떤 행동을 이끄느냐가 진짜 실력이에요.


# =====================================================================
# 확인 문제 5개
# =====================================================================

# ── 문제 1. (쉬움) "엔진 10은 즉시정비예요. 다음 운전 전에 점검하세요." 이 정비 판단 문장에서 빠진 것은 무엇일까요? ──

# - ① 대상
# - ② 판단
# - ③ 조치
# - ④ 근거

# ---------- 여기부터 정답 (먼저 혼자 풀어 봐요) ----------

# [정답] ④ 근거

# [왜냐하면] 대상(엔진 10), 판단(즉시정비), 조치(점검)는 있어요. 그런데 왜 그런지 보여 주는 숫자가
# 없어요. "예측 RUL 5.6 사이클"처럼 근거를 넣어야 해요. 다시 볼 곳: 1번·20번 섹션

# ---------- 정답 끝 ----------

# ── 문제 2. (쉬움) '몇 사이클 남았나'를 숫자로 맞히는 회귀 모델이에요. 정답으로 쓸 열 이름을 빈칸에 넣어 보세요. ──

#     X = engines[["s2", "s3", "s4", "s7", "s11", "s15"]]
#     y_rul = engines["____"]

# ---------- 여기부터 정답 (먼저 혼자 풀어 봐요) ----------

# [정답] `RUL`

# [왜냐하면] RUL이 남은 수명, 곧 우리가 맞히려는 숫자예요. `failure_soon`은 0과 1뿐이라
# '곧 고장인가'만 알려 주고 '언제'는 몰라요. 다시 볼 곳: 12번·14번 섹션

# ---------- 정답 끝 ----------

# ── 문제 3. (보통) 실제로는 20 사이클 남은 엔진을 모델이 35 사이클 남았다고 했어요. 맞는 설명은 무엇일까요? ──

# - ① 과소예측이에요. 정비를 일찍 해서 돈만 조금 더 들어요.
# - ② 과대예측이에요. 정비를 미루다 고장날 수 있어 위험해요.
# - ③ 과대예측이에요. 여유 있게 본 것이라 더 안전해요.
# - ④ 15 사이클 빗나간 것만 중요하고 방향은 상관없어요.

# ---------- 여기부터 정답 (먼저 혼자 풀어 봐요) ----------

# [정답] ② 과대예측이에요. 정비를 미루다 고장날 수 있어 위험해요.

# [왜냐하면] 남은 수명을 실제보다 길게 봤으니 과대예측이에요. "아직 35 남았네" 하다가 20에서 멈춰요.
# ④처럼 생각하기 쉬운데, MAE가 방향을 지워서 그래요. 다시 볼 곳: 16번 섹션

# ---------- 정답 끝 ----------

# ── 문제 4. (보통) 아래 말에서 잘못된 생각은 무엇일까요? ──

# "우리 모델의 MAE는 12.87이에요. 그러니 예측 앞뒤로 12.87만큼 여유를 두면, 실제 값이 거의 다
# 그 안에 들어와요."

# ---------- 여기부터 정답 (먼저 혼자 풀어 봐요) ----------

# [정답] MAE를 '보장'으로 생각한 것이 잘못이에요. MAE는 평균일 뿐이에요.

# [왜냐하면] 평균이 12.87이라는 말은, 그보다 더 크게 빗나간 줄도 많다는 뜻이에요. 실제로 세어 보니
# 그 여유 안에 든 줄은 59.6%뿐이었어요. 열에 넷은 벗어나요. 다시 볼 곳: 17번 섹션

# ---------- 정답 끝 ----------

# ── 문제 5. (도전) 랜덤 포레스트가 스냅샷 30대를 맞힌 결과예요. 무슨 뜻일까요? ──

#     학습 때 이미 본 줄: 27개 중 27개 맞힘
#     그 엔진을 학습에서 통째로 빼고 다시 재면: 30개 중 26개 맞힘

# - ① 엔진을 빼면 모델이 고장나니 빼지 말아야 해요.
# - ② 26개는 잘못 잰 점수니 27개 중 27개를 리포트에 써야 해요.
# - ③ 27개를 다 맞혔으니 새 엔진도 거의 다 맞힐 거예요.
# - ④ 본 줄은 외워서 맞힌 거예요. 새 엔진에서의 실력은 26개 쪽에 가까워요.

# ---------- 여기부터 정답 (먼저 혼자 풀어 봐요) ----------

# [정답] ④ 본 줄은 외워서 맞힌 거예요. 새 엔진에서의 실력은 26개 쪽에 가까워요.

# [왜냐하면] 이미 본 문제로 시험을 보면 점수가 부풀어요. 이것이 누수예요. ③은 '본 문제 점수'를 '새
# 문제 실력'으로 착각한 거예요. 새 엔진에 쓸 모델은 그 엔진을 빼고 재야 해요. 다시 볼 곳: 19번 섹션

# ---------- 정답 끝 ----------
