"""
07. Seaborn 기초 - 관계 분석과 시각화 리포트

이 파일에서 배우는 것
  - scatterplot 으로 두 변수의 관계(양 / 음 / 관계 없음)를 점으로 읽기
  - alpha 로 겹친 점 풀기, hue 로 정상/이상을 색으로 나눠 "위험 영역" 찾기
  - df.corr() 상관행렬과 heatmap(annot, fmt, cmap, center) 완성형
  - subplots 로 여러 그래프를 한 화면에 모으고 savefig 로 리포트 저장
  - 발견을 "사실 -> 의미 -> 행동" 문장으로 정리하고, 단정하지 않기

실행 방법 (레포 최상위에서)
  python 07_관계분석과_시각화리포트.py
  그림은 outputs/07_관계분석리포트/ 에 png 로도 저장됩니다.
"""

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

HERE = os.path.dirname(os.path.abspath(__file__))


def dp(name):
    """data 폴더의 파일 경로. 레포 최상위 기준이라 어디서 실행해도 찾음"""
    return os.path.join(HERE, "data", name)


OUT = os.path.join(HERE, "outputs", "07_관계분석리포트")
os.makedirs(OUT, exist_ok=True)

plt.rcParams["font.family"] = "Malgun Gothic"  # 맥은 "AppleGothic"
plt.rcParams["axes.unicode_minus"] = False  # 음수 마이너스 깨짐 방지
# sns.set_theme(...) 를 쓰면 폰트가 기본값으로 돌아갑니다.
#   그럴 땐 sns.set_theme(font="Malgun Gothic") 처럼 같이 지정하거나, 그 뒤에 위 두 줄을 다시.


# ====================================================
# 0. 오늘 쓰는 데이터 - 열처리 설비 297건
# ====================================================
# ★ 교재는 equipment_sensor.csv(온도·압력·진동·전류·습도 + 설비라인·판정, 300행 7열)를
#   씁니다. 레포에는 같은 모양(숫자 5개 + 범주 2개)의 18_열처리.csv 가 있어서 이걸로 바꿔 씁니다.
#   교재 열 -> 이 파일 열
#     온도      -> 소입로온도 (℃)
#     압력      -> 제어출력 (%)      교재처럼 온도와 "음의 관계" 인 짝
#     진동·습도 -> 건조출력, 세정기, CP값   온도와 뚜렷한 관계가 없는 열
#     설비라인  -> 라인 (주간/야간/특근)
#     판정      -> 판정 (정상/이상)   교재의 양품/불량
#   그래서 숫자 결과는 교재와 다릅니다. 이 파일 주석의 숫자는 실제로 돌려서 나온 값입니다.
#   (건조출력·세정기의 단위는 파일에 적혀 있지 않아 축 이름에 단위를 안 붙였습니다.)
print("=" * 60)
print("[0] 데이터 불러오기")
df = pd.read_csv(dp("18_열처리.csv"), encoding="utf-8-sig")
print("    shape:", df.shape)
print(df.head())
print("    판정별 개수:", df["판정"].value_counts().to_dict())


# ====================================================
# 1. 산점도로 관계 보기
# ====================================================
# 지금까지는 온도면 온도, 진동이면 진동 - 한 변수씩(단변량) 봤습니다.
# 이제 두 변수가 "함께" 어떻게 움직이는지(이변량) 봅니다.
#   - 추측    : 한 센서로 다른 센서를 짐작 (키-몸무게처럼 같이 움직이는 값)
#   - 이상신호: 평소 같이 움직이던 값이 따로 놀기 시작하면 그 자체가 이상
#   - 고장조건: 어떤 조건이 겹칠 때 불량이 잘 나는지 찾는 출발점
#
# 산점도 원리: 가로축에 한 변수, 세로축에 다른 변수.
#   온도 860, 출력 80 인 측정 하나 -> (860, 80) 위치에 점 하나. 297건이면 점 297개.
#   점 하나가 아니라 점들이 만드는 "전체 모양" 을 읽습니다.
#     오른쪽 위로 ↗  = 양의 관계 (하나가 커지면 다른 것도 커짐)
#     동그랗게 흩어짐 = 관계 없음
#     오른쪽 아래로 ↘ = 음의 관계 (하나가 커지면 다른 것은 작아짐)

print("=" * 60)
print("[1-1] scatterplot 기본 - 소입로온도와 건조출력")
# ★ histplot 은 x 하나로 충분했지만 scatterplot 은 x, y 둘 다 숫자형 열로 지정합니다.
#   sns.scatterplot(data=df, x=..., y=...)
#     data=df   어떤 표에서
#     x="열"    가로축에 놓을 열 (보통 원인이 될 변수)
#     y="열"    세로축에 놓을 열 (보통 결과가 될 변수)
#   축을 바꿔도 관계는 그대로지만 읽는 관점이 달라집니다.
# plt.figure() 로 새 도화지를 먼저 깝니다. 안 깔면 앞 그림 위에 겹쳐 그려질 수 있어요.
plt.figure(figsize=(7, 5))
sns.scatterplot(data=df, x="소입로온도", y="건조출력")
plt.title("소입로온도와 건조출력의 관계")
plt.xlabel("소입로온도(℃)")
plt.ylabel("건조출력")
plt.savefig(os.path.join(OUT, "01_산점도_기본.png"), dpi=120, bbox_inches="tight")
plt.show()
# 이 그래프에서 읽을 것
#   점이 방향 없이 퍼져 있습니다 = "관계 없음". 온도가 달라져도 건조출력은 따로 움직입니다.

# 점이 겹칠 때 - alpha
#   alpha=0.5  점을 반투명하게. 몰린 곳은 진하게, 흩어진 곳은 연하게 -> 밀도까지 보임
# ★ 자주 하는 실수: 범주형(라인)을 x 나 y 에 넣기 -> 세로줄 몇 개로만 늘어서 관계를 못 읽음.
#   범주형은 hue 자리에 넣습니다.

# ----------------------------------------------------
# 실습 1. 산점도로 두 변수 관계 보기
# ----------------------------------------------------
# 목표: scatterplot 으로 두 센서의 관계를 점으로 확인
# 단계: x·y에 두 센서 지정 -> alpha 로 겹친 점 반투명 -> 제목·축 이름 붙이고 방향 읽기
# 예상 결과: 온도가 오를 때 제어출력이 낮아지는 음의 관계
#   (교재는 온도-압력의 약한 음의 관계. 이 데이터는 온도-제어출력이 훨씬 뚜렷한 음의 관계)
print("[실습 1] 소입로온도와 제어출력")
plt.figure(figsize=(7, 5))
sns.scatterplot(data=df, x="소입로온도", y="제어출력", alpha=0.5)
plt.title("소입로온도와 제어출력의 관계")
plt.xlabel("소입로온도(℃)")
plt.ylabel("제어출력(%)")
plt.savefig(os.path.join(OUT, "02_실습1_온도_제어출력.png"), dpi=120, bbox_inches="tight")
plt.show()
# 이 그래프에서 읽을 것
#   점이 오른쪽 아래로 내려갑니다 = 음의 관계. 노가 뜨거우면 히터 출력을 줄이는 모양.
#   가운데(858~861℃)에 점이 진하게 몰려 있고, 양 끝으로 갈수록 듬성듬성합니다.

print()
print("[1-2] hue 로 판정 구분 - 소입로온도와 건조출력")
#   hue="판정"   점마다 판정(정상/이상)에 따라 색을 다르게
#   불량(이상)이 어느 좌표대에 몰리는지가 드러나면 그게 "위험 영역" - 고장 예측의 첫 단서.
#   센서값이 그 영역에 들어가면 미리 경고할 수 있습니다.
plt.figure(figsize=(7, 5))
sns.scatterplot(data=df, x="소입로온도", y="건조출력", hue="판정")
plt.title("판정별 소입로온도-건조출력 관계")
plt.xlabel("소입로온도(℃)")
plt.ylabel("건조출력")
plt.savefig(os.path.join(OUT, "03_산점도_hue판정.png"), dpi=120, bbox_inches="tight")
plt.show()
# 이 그래프에서 읽을 것
#   이상 점은 건조출력 위아래로는 고르게 섞여 있고, 온도축 양 끝(왼쪽·오른쪽)에 있습니다.
#   -> 건조출력보다는 "온도" 쪽이 이상과 관련 있어 보입니다.

# 방향과 함께 "강도" 도 읽기
#   점들이 한 줄로 빽빽하게 모임 = 강한 관계 (이 데이터: 온도-제어출력)
#   점들이 넓게 퍼짐            = 약한 관계 / 관계 없음 (온도-건조출력, 온도-CP값)
#   (이 데이터에는 교재의 온도-전류 같은 뚜렷한 양의 관계 짝이 없습니다.)

# ----------------------------------------------------
# 실습 2. 판정별 산점도 패턴
# ----------------------------------------------------
# 목표: hue 로 정상·이상을 색으로 구분해 위험 영역 찾기
# 단계: x·y에 두 센서, hue 에 판정 -> 이상 점이 몰린 영역 확인 -> 어디가 위험 영역인지 해석
# 예상 결과: 이상 점이 관계선의 양 끝(저온+출력 최대, 고온+출력 최소)에 모임
#   (교재는 온도·전류가 함께 높은 오른쪽 위 한 곳)
print("[실습 2] 판정별 소입로온도-제어출력")
plt.figure(figsize=(7, 5))
sns.scatterplot(data=df, x="소입로온도", y="제어출력", hue="판정")
plt.title("판정별 소입로온도-제어출력 관계")
plt.xlabel("소입로온도(℃)")
plt.ylabel("제어출력(%)")
plt.savefig(os.path.join(OUT, "04_실습2_판정별_산점도.png"), dpi=120, bbox_inches="tight")
plt.show()
# 이 그래프에서 읽을 것
#   위험 영역이 두 곳입니다. ① 온도가 낮은데(855℃ 아래) 출력이 100% 가까이 - 올리려 해도 안 올라감
#   ② 온도가 높은데(865℃ 위) 출력이 0% 가까이 - 꺼도 안 내려감. 둘 다 제어가 한계에 붙은 상태.
print("    이상 점의 온도·출력:")
print(df.loc[df["판정"] == "이상", ["소입로온도", "제어출력"]].to_string())


# ====================================================
# 2. 상관관계와 heatmap
# ====================================================
# 상관계수 = 두 변수의 관계를 -1 ~ +1 숫자 하나로
#   부호 = 방향 : + 같이 오름 / - 반대로 움직임
#   크기 = 강도 : 1 에 가까울수록 강함, 0 에 가까울수록 약함
#   기준(절댓값): 0.7 이상 강함 / 0.4~0.7 중간 / 0.2~0.4 약함
# ★ 주의: 상관이 높다고 한쪽이 다른 쪽의 "원인" 이라는 뜻은 아닙니다. 상관 ≠ 원인.

print("=" * 60)
print("[2-1] df.corr() 로 상관행렬")
#   numeric_only=True   글자형 열(라인, 판정)은 자동으로 빼고 숫자 열끼리만 계산
#   숫자 열 5개 -> 쌍 10개를 한 번에. 결과 표가 "상관행렬".
corr = df.corr(numeric_only=True)
print(corr.round(2))
# 상관행렬의 두 규칙
#   대각선 = 1.00   자기 자신과는 완벽하게 같이 움직임
#   위아래 대칭     온도-출력과 출력-온도는 같은 값 -> 절반만 봐도 모든 정보

# 숫자 표는 변수가 10개만 돼도 100칸 - 사람은 숫자 비교에 약합니다.
# 칸마다 값에 따라 색칠하면 한눈에 보입니다. 이게 heatmap(열 지도).
#   진한 빨강 = 강한 양 / 흰색에 가까움 = 약함 / 진한 파랑 = 강한 음

print()
print("[2-2] heatmap 기본")
# ★ 입문자가 가장 헷갈리는 부분: heatmap 에는 원본 df 가 아니라 corr 결과를 통째로 넣습니다.
#   figsize   변수가 많으면 칸이 작아지니 (8,6), (10,8) 등으로 넉넉히
#   한글 열 이름이 행·열에 붙으니 한글 폰트 설정 필수
plt.figure(figsize=(8, 6))
sns.heatmap(corr)
plt.title("센서 상관관계 (기본)")
plt.savefig(os.path.join(OUT, "05_heatmap_기본.png"), dpi=120, bbox_inches="tight")
plt.show()
# 이 그래프에서 읽을 것
#   대각선은 모두 1. 그 밖에서 색이 튀는 칸은 소입로온도-제어출력 한 쌍뿐입니다.
#   기본 색은 0 이 가운데가 아니라서, 색만으로는 양/음이 헷갈립니다 -> 아래에서 고칩니다.

print("[2-3] annot · fmt 로 숫자 표시")
#   annot=True   칸마다 숫자 쓰기
#   fmt=".2f"    소수점 두 자리. fmt 없이 annot 만 쓰면 길게 나와 지저분할 수 있음
#   ★ annot=True + fmt=".2f" 는 거의 항상 같이 쓰는 한 세트
#   색으로 전체를 훑고, 관심 칸은 숫자로 정확히 - 한 그래프에서 둘 다
plt.figure(figsize=(8, 6))
sns.heatmap(corr, annot=True, fmt=".2f")
plt.title("센서 상관관계 (숫자 표시)")
plt.savefig(os.path.join(OUT, "06_heatmap_annot.png"), dpi=120, bbox_inches="tight")
plt.show()

print("[2-4] cmap · center 로 색에 의미 주기")
#   cmap="coolwarm"   빨강 = 양, 파랑 = 음
#   center=0          0 을 색의 한가운데(흰색)로
#   ★ center 가 빠지면 약한 음도 진하게 보여 오해를 부릅니다.
#   annot · fmt · cmap · center 넷이 상관 heatmap 의 표준 완성형.
plt.figure(figsize=(8, 6))
sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", center=0)
plt.title("센서 상관관계 (coolwarm, center=0)")
plt.savefig(os.path.join(OUT, "07_heatmap_coolwarm.png"), dpi=120, bbox_inches="tight")
plt.show()
# 이 그래프에서 읽을 것
#   거의 모든 칸이 흰색(관계 없음)이고, 소입로온도-제어출력 -0.74 만 진한 파랑(강한 음)입니다.

# ----------------------------------------------------
# 실습 3. 센서 상관관계 heatmap
# ----------------------------------------------------
# 목표: 상관행렬을 heatmap 으로 그리고 강한 관계 쌍 정리
# 단계: corr 로 상관행렬 -> heatmap 에 annot·cmap·center -> 대각선 빼고 절댓값 큰 쌍 확인
# 예상 결과: 소입로온도-제어출력 -0.74(강한 음), 나머지는 0 근처
#   (교재: 온도-전류 0.51, 온도-진동 0.31, 온도-압력 -0.24)
print("[실습 3] 센서 상관관계 heatmap")
corr = df.corr(numeric_only=True)
plt.figure(figsize=(8, 6))
sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", center=0)
plt.title("센서 상관관계")
plt.savefig(os.path.join(OUT, "08_실습3_상관heatmap.png"), dpi=120, bbox_inches="tight")
plt.show()
# df[a].corr(df[b])  열 두 개만 골라 상관계수 하나를 바로 구하기
for a, b in [("소입로온도", "제어출력"), ("소입로온도", "건조출력"), ("소입로온도", "CP값")]:
    print(f"    {a}-{b}: {df[a].corr(df[b]):.2f}")  # -0.74 / -0.01 / -0.03
# 이 결과에서 읽을 것
#   절댓값 0.7 이상은 온도-제어출력 하나 = 강한 음의 관계. 나머지는 0.2 미만이라 관계 없음.

# 그래프 선택 치트시트 - "무엇을 볼지" -> "데이터 종류" -> 그래프
#   보려는 것        데이터       그래프
#   분포 모양        숫자 1개     histplot
#   요약 · 이상치    숫자 1개     boxplot
#   범주별 개수      범주         countplot
#   범주별 평균      범주+숫자    barplot
#   두 변수 관계     숫자 2개     scatterplot
#   여러 변수 관계   숫자 여럿    heatmap
# 기준 두 개: ① 무엇을 보려는가(분포·비교·관계) ② 숫자형인가 범주형인가


# ====================================================
# 3. 시각화 리포트
# ====================================================
# EDA(Exploratory Data Analysis) = 그래프로 분포·이상치·관계를 보며 패턴 찾는 과정
# 시각화 리포트 = 그 발견을 그래프와 함께 정리한 보고서. 그래프는 수단, 발견과 전달이 목적.
# 좋은 리포트 = 그래프가 많은 게 아니라 핵심 발견이 명확한 것.
#
# 리포트 구성 순서 (큰 그림 -> 점점 자세히)
#   STEP 1 전체 파악   데이터 규모, 범주별 개수        countplot
#   STEP 2 한 변수씩   정상 범위와 이상치              histplot · boxplot
#   STEP 3 범주별 비교 라인 · 판정별 차이              boxplot(hue) · barplot
#   STEP 4 변수 관계   함께 움직이는 센서              scatterplot · heatmap
#
# 라벨은 보는 사람을 위한 배려
#   제목 plt.title / 축 이름 plt.xlabel·ylabel / 단위까지 - 온도(℃)
#   "온도 분포" 보다 "온도 분포 - 정상 범위 확인" 처럼 목적까지 담으면 긴 설명이 필요 없음

print("=" * 60)
print("[3-1] subplots - 여러 그래프 한 화면에")
#   fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
#     1 = 행 수, 2 = 열 수  -> 가로 2칸 격자
#     fig = 도화지 전체, ax1·ax2 = 각 칸
#   sns.그래프(..., ax=ax1)   ★ ax= 로 "어느 칸에 그릴지" 지정이 핵심
#   ax1.set_title(...)         칸별 제목
#   fig.suptitle(...)          전체 제목
#     (교재는 전체 제목에 plt.title 을 적었는데, plt.title 은 마지막 칸에만 붙어서
#      칸 제목을 덮어씁니다. 도화지 전체 제목은 fig.suptitle 로 답니다.)
#   plt.tight_layout()         칸 간격 자동 조정. 빼면 제목이 겹침 - 습관처럼 마지막에
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
sns.histplot(data=df, x="소입로온도", ax=ax1)
sns.boxplot(data=df, x="라인", y="제어출력", ax=ax2)
ax1.set_title("소입로온도 분포 - 정상 범위 확인")
ax1.set_xlabel("소입로온도(℃)")
ax2.set_title("라인별 제어출력")
ax2.set_ylabel("제어출력(%)")
fig.suptitle("열처리 설비 요약")
plt.tight_layout()
plt.savefig(os.path.join(OUT, "09_subplots_1x2.png"), dpi=120, bbox_inches="tight")
plt.show()
# 이 그래프에서 읽을 것
#   온도는 859~860℃ 근처에 몰려 있고 양쪽에 꼬리가 조금 있습니다.
#   주간·야간 라인은 제어출력 0% 근처까지 내려간 점이 있고, 특근은 아래 꼬리가 짧습니다.

print("[3-2] savefig - 그래프를 파일로 저장")
# ★ savefig 는 show 보다 먼저! show 를 먼저 하면 그림이 비워져 빈 파일이 저장됩니다.
#   순서: 그래프 그리기 -> savefig 저장 -> show 확인
#   plt.savefig("이름.png", dpi=150, bbox_inches="tight")
#     dpi=150             선명도 (인쇄용은 300)
#     bbox_inches="tight" 바깥 여백 잘라내기
#   확장자로 형식이 정해짐: .png 리포트용(글자 또렷) / .jpg 용량 작음 / .pdf 인쇄용(벡터)
plt.figure(figsize=(8, 6))
sns.heatmap(df.corr(numeric_only=True), annot=True)
plt.title("리포트용 상관 heatmap")
plt.savefig(os.path.join(OUT, "리포트.png"), dpi=150, bbox_inches="tight")
plt.show()
print("    저장:", os.path.join(OUT, "리포트.png"))

# 리포트용 그래프 고르기
#   EDA 에서 그린 수십 개를 다 넣지 말고, 분명한 발견을 담은 그래프만.
#   보는 사람에 따라 다르게: 설비 담당자 -> 이상치(boxplot)·위험 구간(산점도)
#                           경영진      -> 라인별 비교(barplot)·비율(countplot)

print()
print("[3-3] 발견을 문장으로 - 사실 -> 의미 -> 행동")
# 그래프만 있는 리포트는 반쪽입니다. 각 그래프에서 알아낸 것을 글로 적어야 리포트.
#   사실: 그래프에서 직접 보이는 것 / 의미: 그 사실의 해석 / 행동: 다음에 할 일
n_bad = (df["판정"] == "이상").sum()
r = df["소입로온도"].corr(df["제어출력"])
print(f"    사실: 297건 중 이상 {n_bad}건, 소입로온도-제어출력 상관 {r:.2f}")
print("    의미: 이상은 온도가 낮은데 출력이 100% 가깝거나, 높은데 0% 가까운 영역에 몰림")
print("    행동: 제어출력이 0%·100% 끝에 붙는 설비를 우선 점검")
# ★ 단정하지 않기 - 그래프가 실제로 보여준 것만 적습니다.
#   ✗ "온도가 출력의 원인이다"        -> ✓ "온도가 높을수록 출력이 낮은 경향"
#   ✗ "이 설비는 고장이다"            -> ✓ "이 설비의 값이 정상 범위 밖"
#   ✗ "고온은 반드시 불량을 만든다"   -> ✓ "고온 영역에 불량이 몰림"
#   heatmap 이 보여준 건 "함께 움직임" 뿐, 원인은 알려주지 않습니다.

# ----------------------------------------------------
# 실습 4. 종합 리포트 - 분포·박스플롯
# ----------------------------------------------------
# 목표: subplots 로 개수·분포·박스플롯을 한 화면에 배치
# 단계: 가로 3칸 -> 각 칸에 라인별 개수·온도 분포·박스플롯 -> 칸마다 제목, tight_layout
# 예상 결과: 개수·분포·박스플롯이 나란한 3칸 리포트
#   axes 하나로 받으면 axes[0], axes[1], axes[2] 처럼 번호로 칸을 고릅니다.
#   countplot 의 hue='라인', legend=False 는 막대마다 색을 주되 범례는 끄는 최신 seaborn 방식
#   (진동 대신 제어출력. 교재처럼 y 만 주면 전체 한 상자)
print("[실습 4] 개수·분포·박스플롯 3칸")
fig, axes = plt.subplots(1, 3, figsize=(15, 4))
sns.countplot(data=df, x="라인", hue="라인", palette="Set2", legend=False, ax=axes[0])
sns.histplot(data=df, x="소입로온도", bins=20, kde=True, ax=axes[1])
sns.boxplot(data=df, y="제어출력", ax=axes[2])
axes[0].set_title("라인별 측정 개수")
axes[1].set_title("소입로온도 분포")
axes[1].set_xlabel("소입로온도(℃)")
axes[2].set_title("제어출력 박스플롯")
axes[2].set_ylabel("제어출력(%)")
plt.tight_layout()
plt.savefig(os.path.join(OUT, "10_실습4_종합_분포.png"), dpi=120, bbox_inches="tight")
plt.show()
# 이 그래프에서 읽을 것
#   라인별 개수는 98~100 으로 고르니 라인끼리 비교해도 공정합니다.
#   제어출력 박스 아래로 점(이상치)이 여럿 - 출력이 유난히 낮았던 측정들입니다.

# ----------------------------------------------------
# 실습 5. 종합 리포트 - 산점도·heatmap
# ----------------------------------------------------
# 목표: subplots 로 산점도와 상관 heatmap 을 한 화면에 배치
# 단계: 가로 2칸 -> 왼쪽 판정별 산점도, 오른쪽 상관 heatmap -> 칸마다 제목, tight_layout
# 예상 결과: 판정별 산점도와 상관 heatmap 이 나란한 리포트
print("[실습 5] 산점도·heatmap 2칸")
fig, axes = plt.subplots(1, 2, figsize=(14, 5))
sns.scatterplot(data=df, x="소입로온도", y="제어출력", hue="판정", ax=axes[0])
sns.heatmap(df.corr(numeric_only=True), annot=True, fmt=".2f",
            cmap="coolwarm", center=0, ax=axes[1])
axes[0].set_title("판정별 소입로온도-제어출력")
axes[0].set_xlabel("소입로온도(℃)")
axes[0].set_ylabel("제어출력(%)")
axes[1].set_title("센서 상관관계")
plt.tight_layout()
plt.savefig(os.path.join(OUT, "11_실습5_종합_관계.png"), dpi=120, bbox_inches="tight")
plt.show()
# 이 그래프에서 읽을 것
#   오른쪽에서 진한 칸(-0.74)을 찾고, 왼쪽에서 그 관계의 실제 모양과 이상 점 위치를 같이 확인.

# ----------------------------------------------------
# 실습 6. 시각화 리포트 통합·저장
# ----------------------------------------------------
# 목표: 핵심 그래프 4개를 2x2 로 모아 리포트 파일로 저장
# 단계: 2x2 격자 -> 분포·박스플롯·산점도·heatmap 배치 -> savefig 로 저장(show 보다 먼저)
# 예상 결과: 분포·박스·관계·상관을 담은 2x2 리포트 저장
#   2x2 면 axes 가 2차원 -> axes[행][열]. axes[0][0] 왼쪽 위, axes[1][1] 오른쪽 아래
print("[실습 6] 2x2 리포트 저장")
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
sns.histplot(data=df, x="소입로온도", bins=20, kde=True, ax=axes[0][0])
sns.boxplot(data=df, x="라인", y="제어출력", ax=axes[0][1])
sns.scatterplot(data=df, x="소입로온도", y="제어출력", hue="판정", ax=axes[1][0])
sns.heatmap(df.corr(numeric_only=True), annot=True, fmt=".2f", cmap="coolwarm", center=0, ax=axes[1][1])
axes[0][0].set_title("① 소입로온도 분포 - 정상 범위 확인")
axes[0][1].set_title("② 라인별 제어출력 - 이상치 확인")
axes[1][0].set_title("③ 온도-출력 관계 - 이상 위험 영역")
axes[1][1].set_title("④ 센서 상관관계")
plt.tight_layout()
plt.savefig(os.path.join(OUT, "시각화_리포트.png"), dpi=150, bbox_inches="tight")
plt.show()
print("    저장:", os.path.join(OUT, "시각화_리포트.png"))
# 이 그래프에서 읽을 것
#   전체(분포) -> 비교(라인) -> 관계(산점도) -> 상관(heatmap) 순서로 한 장에 이야기가 이어집니다.


# ====================================================
# 오늘 정리
# ====================================================
# sns.scatterplot(data=df, x="A", y="B")          두 숫자 열의 관계를 점으로
#   alpha=0.5                                      겹친 점 반투명 -> 밀도가 보임
#   hue="판정"                                     범주별 색 구분 -> 위험 영역 찾기
# df.corr(numeric_only=True)                      숫자 열끼리 상관행렬 (-1 ~ +1)
# df["A"].corr(df["B"])                           두 열의 상관계수 하나
# sns.heatmap(corr)                               ★ 원본 df 가 아니라 corr 를 넣음
#   annot=True, fmt=".2f"                          칸에 숫자, 소수점 두 자리 (한 세트)
#   cmap="coolwarm", center=0                      빨강 양 / 파랑 음 / 흰색 0
# fig, axes = plt.subplots(행, 열, figsize=(w,h)) 격자 만들기
#   sns.그래프(..., ax=axes[i])                    어느 칸에 그릴지
#   ax.set_title() / fig.suptitle()               칸 제목 / 전체 제목
#   plt.tight_layout()                             간격 자동 조정 (마지막에)
# plt.savefig("x.png", dpi=150, bbox_inches="tight")  ★ show 보다 먼저
# 상관 ≠ 원인, 리포트 순서 = 전체 -> 분포 -> 비교 -> 관계, 문장 = 사실 -> 의미 -> 행동
