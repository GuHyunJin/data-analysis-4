"""
Matplotlib 기초 - 선 그래프와 그래프 완성

이 파일에서 배우는 것
  1. 왜 숫자표 대신 그래프로 보는가, pyplot(plt)과 그래프 그리는 4단계 흐름
  2. 한글 폰트 설정 (rcParams) - 네모로 깨지는 글자 막기
  3. plt.plot 으로 선 그래프 그리기 - color · linestyle · marker, 여러 선 겹치기
  4. 그래프 완성 - title · xlabel · ylabel · xticks · legend(loc) · figure(figsize) · grid
  5. savefig 로 이미지 저장, 그리고 figure -> plot -> 꾸미기 -> savefig -> show 순서

실행 방법 (레포 최상위에서)
  python 04_Matplotlib_선그래프와_그래프완성.py
  그래프 창이 하나씩 뜹니다. 창을 닫아야 다음 그래프로 넘어갑니다.
  저장된 그림은 outputs/04_선그래프/ 폴더에 쌓입니다.
"""

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))


def dp(name):
    """data 폴더의 파일 경로. 레포 최상위 기준이라 어디서 실행해도 찾음"""
    return os.path.join(HERE, "data", name)


OUT = os.path.join(HERE, "outputs", "04_선그래프")
os.makedirs(OUT, exist_ok=True)

plt.rcParams["font.family"] = "Malgun Gothic"  # 맥은 "AppleGothic"
plt.rcParams["axes.unicode_minus"] = False  # 음수 마이너스 깨짐 방지

# ※ 그래프마다 savefig -> show -> close 순서로 끝냅니다.
#   close 는 "다 본 도화지 치우기". 창 모드에선 창을 닫으면 저절로 치워지지만,
#   창 없이 돌릴 때(MPLBACKEND=Agg)는 안 치우면 다음 그래프가 같은 도화지에 겹쳐 그려집니다.


# ===============================================
# 1. 시각화 시작 - 왜 그래프로 보는가
# ===============================================
# 사람 눈은 숫자 비교에 약하고, 모양 인식에 강합니다.
#   - 숫자표: 수십 줄 쌓이면 개별 값만 보이고 전체 흐름이 안 잡힘
#   - 그래프: 선 30개 중 혼자 치솟는 선은 누구나 0.5초에 발견
# 시각화는 혼자 분석할 때(분석 도구)도, 정비 담당자와 공유할 때(소통 도구)도 씁니다.
# ★ 목적은 예쁜 그림이 아니라 "빠른 판독" 입니다.

print("=" * 60)
print("[1] 같은 7일치 온도 - 숫자표로 보기")
temp7 = [62, 63, 64, 66, 69, 73, 78]
print("    7일 온도:", temp7)
print("    -> 숫자표로는 개별 값만 보입니다. 오르고 있다는 게 바로 안 잡힘")

print()
print("[1-1] 같은 값을 선 그래프로 보기")
plt.plot(temp7)
plt.savefig(os.path.join(OUT, "01_숫자표대신_선그래프.png"), dpi=120, bbox_inches="tight")
plt.show()
plt.close()
# 이 그래프에서 읽을 것
#   오른쪽 위로 올라가는 선 -> "온도가 계속 오르네, 문제 아닐까?" 가 한 장에서 바로 판단됨

# -----------------------------------------------
# 1-2. matplotlib 과 pyplot 의 관계
# -----------------------------------------------
# matplotlib(맷플롯립) = 파이썬 그래프 도구 전체가 든 큰 도구 상자(공구 창고)
# pyplot(파이플롯)     = 그 안에서 자주 쓰는 공구함. 선 그리기·제목·화면 표시가 다 들어 있음
#   import matplotlib.pyplot as plt   <- "matplotlib 안의 pyplot 을 plt 로 부르겠다"
# numpy 는 np, pandas 는 pd, pyplot 은 plt - 전 세계 공통 별명입니다.
# 자주 하는 실수 3가지: 가운데 점(.) 빠뜨리기 · matplotlib 철자 틀리기 · as 빠뜨리기

# -----------------------------------------------
# 1-3. 그래프 그리는 기본 4단계 흐름
# -----------------------------------------------
# STEP 1 준비    : 도구 불러오고(import) 데이터를 변수에 담기
# STEP 2 그리기  : plot 같은 명령으로 데이터를 선으로 바꾸기. ★화면엔 아직 없음
# STEP 3 꾸미기  : 제목·축 이름·범례 (title · xlabel · legend)
# STEP 4 보여주기: show 를 만나야 그제서야 화면에 나타남
# 재료 손질 -> 조리 -> 접시에 담기 -> 손님에게 내놓기. 요리와 같은 순서입니다.
# 선이든 막대든 산점도든 흐름은 같고, 2단계 그리기 명령만 바뀝니다.

print()
print("[1-3] plt.show() 의 역할 - 이 줄을 만나야 그래프가 뜸")
plt.plot([1, 2, 3], [10, 20, 15])
plt.savefig(os.path.join(OUT, "02_show의_역할.png"), dpi=120, bbox_inches="tight")
plt.show()  # show 줄에서 그래프가 뜸
plt.close()
# ★ show 는 그래프 작업의 마침표. 파이썬은 머릿속에 그려 두고 기다리다가
#   show 를 만나는 순간 한꺼번에 띄웁니다.
#   제목 붙이기 전에 show 를 쓰면 제목 없는 그래프가 먼저 나옵니다 -> 항상 맨 마지막 한 곳에만.

# -----------------------------------------------
# 1-4. 한글이 깨지는 이유와 해결
# -----------------------------------------------
# 증상: 한글이 네모 상자나 물음표로 나옴
# 원인: ★코드 오류가 아니라 글꼴 설정 문제. matplotlib 기본 글꼴(영어)에 한글 모양이 없음
# 해결: 파일 맨 위에서 rcParams 로 font.family 를 한글 글꼴로 지정 (위 머리 코드에 이미 있음)
#   plt.rcParams['font.family'] = 'Malgun Gothic'   한글 글꼴 지정
#   plt.rcParams['axes.unicode_minus'] = False      한글 글꼴을 쓰면 음수 마이너스(-)가 깨져서 끔
#                                                   "어제보다 -3도" 같은 설비 데이터에 필수
# 운영체제별 글꼴 이름
#   윈도우 'Malgun Gothic' / 맥 'AppleGothic' / 구글 코랩 'Malgun Gothic'
# 외우지 말고 실습 파일 맨 위에 복사해서 붙여 쓰는 습관을 들이세요.
print()
print("[1-4] 지금 설정된 글꼴:", plt.rcParams["font.family"])
print("      마이너스 기호 유니코드 사용:", plt.rcParams["axes.unicode_minus"])

# -----------------------------------------------
# 실습 1. 환경 준비와 첫 그래프
# -----------------------------------------------
# 목표: 한글 폰트를 설정하고 리스트로 첫 선 그래프 출력
# 단계: · pyplot 을 plt 별칭으로 불러오기
#       · rcParams 로 한글 폰트를 설정해 글자 깨짐 방지
#       · 요일·온도 리스트를 plot 으로 그리고 화면에 표시
# 예상 결과: 오른쪽 위로 상승하는 선 그래프 한 장
# (import 와 폰트 설정은 파일 맨 위에서 이미 했습니다)
print()
print("[실습 1] 환경 준비와 첫 그래프")
요일 = [1, 2, 3, 4, 5]
온도 = [58, 60, 63, 61, 66]
plt.plot(요일, 온도)
plt.savefig(os.path.join(OUT, "03_실습1_첫그래프.png"), dpi=120, bbox_inches="tight")
plt.show()
plt.close()
# 이 그래프에서 읽을 것
#   4일차에 살짝 내려갔다가 다시 오르는, 전체적으로 오른쪽 위로 상승하는 선


# ===============================================
# 2. 선 그래프 그리기 - plot · 옵션 · 여러 선
# ===============================================
# plt.plot(x, y) = x 와 y 를 같은 순서끼리 짝지어 점으로 만들고, 그 점들을 순서대로 선으로 이음
#   x = [1,2,3], y = [10,20,15]  ->  (1,10) (2,20) (3,15) 세 점을 순서대로 연결
# 선 그래프는 시간처럼 "이어지는 변화" 를 볼 때 가장 잘 어울립니다.
# A호기·B호기처럼 순서 없는 항목은 선이 아니라 막대 - 다음 시간에.

print("=" * 60)
print("[2-1] plt.plot() 기본 코드")
x = [1, 2, 3, 4, 5]
y = [62, 63, 65, 68, 72]
plt.plot(x, y)
plt.savefig(os.path.join(OUT, "04_plot_기본.png"), dpi=120, bbox_inches="tight")
plt.show()
plt.close()
# ★ x 와 y 는 개수가 반드시 같아야 합니다. 개수가 다르면 짝이 안 맞아 오류.

print()
print("[2-2] x 를 생략하면 - y 만 넣으면 x 는 0 부터 자동 번호")
plt.plot([62, 63, 65, 68, 72])
plt.savefig(os.path.join(OUT, "05_x생략.png"), dpi=120, bbox_inches="tight")
plt.show()  # x 축은 0,1,2,3,4 자동
plt.close()
# 왜 0부터? 파이썬은 순서를 0부터 셉니다 (리스트 첫 값이 0번이었던 것과 같음).
# 가로축에 의미가 있으면 x 를 직접, 측정 순서만 보면 될 땐 y 만 넣어 빠르게 확인.

# -----------------------------------------------
# 2-3. 선 색 지정하기 (color)
# -----------------------------------------------
# 색 이름: 'red' · 'blue' · 'green' · 'orange' · 'black' · 'gray'  (★반드시 따옴표로)
# 색에 의미를 담으면 좋습니다 - 빨강은 위험, 파랑은 안정.
# 한 그래프에 색이 너무 많으면 오히려 정신없음 -> 강조할 것만 눈에 띄는 색.
print()
print("[2-3] 선 색 지정 - 데이터 다음에 color 를 쉼표로 이어 붙이기")
plt.plot([1, 2, 3, 4, 5], [62, 63, 65, 68, 72], color="red")
plt.savefig(os.path.join(OUT, "06_선색_red.png"), dpi=120, bbox_inches="tight")
plt.show()  # 빨간색 상승 선 그래프
plt.close()

# -----------------------------------------------
# 2-4. 선 스타일과 마커 (linestyle · marker)
# -----------------------------------------------
# 옵션은 쉼표로 계속 이어 붙이면 한꺼번에 적용됩니다.
#   linestyle='-'   실선 (기본값)
#   linestyle='--'  점선 (대시 두 개) - 흑백 인쇄에서도 선이 구분됨
#   marker='o'      동그라미 - 실제 측정값이 찍힌 위치를 보여 줌
#   marker='s'      네모 (square)
# 동그라미 마커와 실선·점선 정도만 손에 익히고, 나머지는 필요할 때 검색.
print()
print("[2-4] color · linestyle · marker 한꺼번에")
plt.plot([1, 2, 3, 4, 5], [62, 63, 65, 68, 72], color="red", linestyle="--", marker="o")
plt.savefig(os.path.join(OUT, "07_점선_마커.png"), dpi=120, bbox_inches="tight")
plt.show()
plt.close()

# -----------------------------------------------
# 2-5. 여러 선을 겹쳐 그리기 (label + legend)
# -----------------------------------------------
# plot 을 여러 번 쓰면 show 전까지 그린 모든 선이 한 그래프에 겹칩니다.
# 색은 지정 안 하면 자동으로 다르게 골라 줌.
# label 로 각 선에 이름을 붙이고, legend 로 그 이름들을 범례로 표시.
# 주의: 단위가 비슷한 것끼리 묶기. 온도(60~80)와 가동시간(6~9)을 함께 그리면
#       가동시간 선이 바닥에 깔려 안 보입니다.
print()
print("[2-5] 두 설비 비교 - plot 두 번 + 각각 label + legend")
a온도 = [62, 63, 65, 64, 66]
b온도 = [60, 61, 60, 62, 61]
plt.plot(x, a온도, label="A호기")
plt.plot(x, b온도, label="B호기")
plt.legend()
plt.savefig(os.path.join(OUT, "08_두설비_비교.png"), dpi=120, bbox_inches="tight")
plt.show()
plt.close()
# ★ legend 줄을 빠뜨리면 범례가 안 나옵니다 - 가장 흔한 실수.

# -----------------------------------------------
# 2-6. 데이터 준비 - 리스트 · CSV 데이터프레임 열
# -----------------------------------------------
# 그래프 = 데이터 준비 + plot 명령. 데이터 준비가 절반입니다.
# 주의할 점 셋
#   ① 숫자인지 확인   - 문자열이면 선이 이상하게 그려짐 (dtypes 로 확인)
#   ② 결측치 미리 처리 - 앞서 배운 isna · dropna
#   ③ 날짜는 정렬     - sort_values 로 정렬해야 선이 제대로 이어짐
#
# 교재는 df = pd.read_csv('설비센서_샘플.csv') 로 읽습니다.
# ※ 이 파일은 레포 data/ 에 없어서, 교재 코드가 쓰는 열(설비명·일자·온도·진동·소음)
#   그대로 작은 표를 직접 만들어 씁니다. 값은 설명용으로 만든 것 (C호기만 계속 오르게).
#   파일을 받으면 아래 표 만들기 대신 df = pd.read_csv(dp("설비센서_샘플.csv"), encoding="utf-8-sig") 한 줄로 바꾸면 됩니다.
print("=" * 60)
print("[2-6] 실습용 설비센서 표 (교재 '설비센서_샘플.csv' 와 같은 열)")
df = pd.DataFrame(
    {
        "설비명": ["A호기"] * 7 + ["B호기"] * 7 + ["C호기"] * 7,
        "일자": list(range(1, 8)) * 3,
        "온도": [62, 63, 64, 63, 65, 64, 66,
                 60, 61, 61, 62, 61, 63, 62,
                 70, 72, 75, 76, 78, 80, 83],
        "진동": [2.1, 2.2, 2.1, 2.3, 2.2, 2.3, 2.2,
                 1.9, 2.0, 2.0, 1.9, 2.1, 2.0, 2.1,
                 2.5, 2.8, 3.0, 3.3, 3.5, 3.8, 4.1],
        "소음": [65, 66, 65, 66, 67, 66, 67,
                 63, 63, 64, 64, 63, 64, 65,
                 68, 70, 72, 73, 75, 77, 80],
    }
)
print(df.head())
print("    shape:", df.shape)
print("    ① 숫자인가 (dtypes):")
print(df.dtypes)
print("    ② 결측치 개수:", df.isna().sum().sum(), "개")
df = df.sort_values(["설비명", "일자"])  # ③ 설비별로 일자 순 정렬
print("    ③ 정렬 후 C호기 일자:", df[df["설비명"] == "C호기"]["일자"].tolist())

print()
print("[2-6-1] 데이터 출처 두 가지 - 둘 다 plot 에 그대로")
# 1. 직접 만든 리스트
plt.plot([1, 2, 3], [62, 63, 65])
# 2. CSV 에서 불러온 데이터프레임 열 (여기선 위에서 만든 df)
#    교재 원문은 df['일자'] 전체를 그리지만, A·B·C호기가 한 줄로 이어져 지그재그가 되므로
#    C호기만 골라 그립니다.
c_only = df[df["설비명"] == "C호기"]
plt.plot(c_only["일자"], c_only["온도"])
plt.savefig(os.path.join(OUT, "09_리스트와_데이터프레임열.png"), dpi=120, bbox_inches="tight")
plt.show()
plt.close()

# -----------------------------------------------
# 2-7. 선 그래프에서 자주 하는 실수
# -----------------------------------------------
# 그래프가 안 보일 때 점검 순서
#   증상        원인            점검
#   안 보임     show 누락       마지막 줄에 show 가 있나
#   길이 오류   x·y 개수 다름   두 리스트 길이 비교
#   한글 깨짐   글꼴 누락       파일 맨 위 글꼴 설정
# 추가 - 그래프가 여러 장으로 쪼개지면 show 를 중간에 여러 번 쓴 것.
# 오류는 혼내는 게 아니라 어디가 문제인지 알려 주는 안내문. 마지막 줄만 읽어도 충분합니다.
print()
print("[2-7] 길이 오류 직접 보기 - x 5개, y 4개")
try:
    plt.plot([1, 2, 3, 4, 5], [62, 63, 65, 68])
except ValueError as e:
    print("    ValueError:", e)
plt.close()

# -----------------------------------------------
# 실습 2. 선 그래프 직접 그리기
# -----------------------------------------------
# 목표: 색·선 스타일·마커를 바꿔 가며 선 그래프 그리기
# 단계: · 설비 데이터를 불러와 A호기 행만 고르기
#       · 일자와 온도로 기본 선 그래프 그리기
#       · color·linestyle·marker 로 선을 꾸며 다시 그리기
# 예상 결과: 기본 -> 색 -> 점선·마커 순으로 바뀌는 선 그래프
# ※ 교재 정답은 세 줄을 show 한 번에 그려 같은 자리에 선이 겹칩니다.
#   "바뀌는 모습" 을 보려고 한 장씩 따로 그립니다.
print("=" * 60)
print("[실습 2] 선 그래프 직접 그리기")
a = df[df["설비명"] == "A호기"]  # 조건에 맞는 행만 고르기
print("    A호기 행 수:", len(a))

plt.plot(a["일자"], a["온도"])  # 기본
plt.savefig(os.path.join(OUT, "10_실습2_기본.png"), dpi=120, bbox_inches="tight")
plt.show()
plt.close()

plt.plot(a["일자"], a["온도"], color="green")  # 색
plt.savefig(os.path.join(OUT, "11_실습2_색.png"), dpi=120, bbox_inches="tight")
plt.show()
plt.close()

plt.plot(a["일자"], a["온도"], color="red", linestyle="--", marker="o")  # 점선·마커
plt.savefig(os.path.join(OUT, "12_실습2_점선마커.png"), dpi=120, bbox_inches="tight")
plt.show()
plt.close()
# 이 그래프에서 읽을 것
#   같은 데이터인데 선만 바뀝니다. 마커가 붙으면 7일 중 어느 날이 실제 측정점인지 보임
#   A호기는 62~66도 사이에서 오르내리는 비교적 안정된 흐름

# -----------------------------------------------
# 실습 3. 센서값 추세 선 그래프
# -----------------------------------------------
# 목표: 실데이터로 한 설비 추세와 두 설비 비교 그리기
# 단계: · C호기 행을 골라 마커를 붙인 온도 추세 그리기
#       · A호기와 C호기를 겹쳐 그리고 각 선에 이름표(label) 달기
#       · legend 로 범례를 표시해 어느 선이 어느 설비인지 구분
# 예상 결과: C호기 추세와 A·C호기 비교 그래프(범례 포함)
# ※ 교재 정답은 show 한 번이지만, 예상 결과가 "그래프 두 장" 이라 나눠 그립니다.
print()
print("[실습 3] 센서값 추세 선 그래프")
c = df[df["설비명"] == "C호기"]
plt.plot(c["일자"], c["온도"], marker="o")  # C호기 추세
plt.savefig(os.path.join(OUT, "13_실습3_C호기추세.png"), dpi=120, bbox_inches="tight")
plt.show()
plt.close()

plt.plot(a["일자"], a["온도"], label="A호기")
plt.plot(c["일자"], c["온도"], label="C호기")  # 겹쳐 비교
plt.legend()
plt.savefig(os.path.join(OUT, "14_실습3_AC비교.png"), dpi=120, bbox_inches="tight")
plt.show()
plt.close()
# 이 그래프에서 읽을 것
#   C호기는 70도에서 83도까지 쉬지 않고 오름 - 혼자 튀는 설비
#   A호기는 거의 평평. 겹쳐 그리면 "누가 이상한지" 가 바로 보입니다 (비교 = 이상 찾기)


# ===============================================
# 3. 그래프 완성 - 제목 · 축 · 범례 · 저장
# ===============================================
# 제목·축·범례가 없는 그래프는 미완성입니다.
#   제목 없음  -> 며칠 지나면 그린 본인도 무슨 그래프인지 모름 (제목은 그래프의 얼굴)
#   축 이름 없음 -> 가로축 숫자가 날짜인지 순서인지 불명
#   범례 없음  -> 선이 여럿이면 어느 선이 어떤 설비인지 구분 불가 (여러 선 = 무조건 범례)
# 이 세 가지를 다는 것이 이 단원의 학습 목표입니다.

# -----------------------------------------------
# 3-1. plt.title() 로 제목 달기
# -----------------------------------------------
# 그래프 위쪽 가운데에 제목 표시. 좋은 제목은 설비명·값·기준이 드러나게.
#   나쁜 제목: '온도'                 -> 어떤 설비? 어떤 기준?
#   좋은 제목: 'C호기 일자별 온도 변화' -> 설비명 + 값 + 기준 모두 명확
# 제목은 한 장에 하나. 한글이 깨지면 맨 위 글꼴 설정부터 확인.
print("=" * 60)
print("[3-1] 제목 달기 - 선을 그린 뒤 title 한 줄, show 앞에")
plt.plot([1, 2, 3, 4, 5], [75, 76, 78, 80, 83])
plt.title("C호기 일자별 온도 변화")
plt.savefig(os.path.join(OUT, "15_제목.png"), dpi=120, bbox_inches="tight")
plt.show()
plt.close()

# -----------------------------------------------
# 3-2. 축 이름 달기 (xlabel · ylabel)
# -----------------------------------------------
#   xlabel = 가로축 이름 (x 는 가로, label 은 이름표)
#   ylabel = 세로축 이름 (y 는 세로)
# ★ 축 이름에는 단위까지. 단위가 없으면 70 이 70도인지 70% 인지 모릅니다.
#   온도 -> 온도(℃) · 진동 -> 진동(mm/s) · 가동시간 -> 가동시간(시간)
# 제목·가로축 이름·세로축 이름은 항상 한 세트로.
print()
print("[3-2] 제목 + 두 축 이름 - 기본 설명 세트")
plt.plot([1, 2, 3, 4, 5], [75, 76, 78, 80, 83])
plt.title("C호기 일자별 온도 변화")
plt.xlabel("일자")
plt.ylabel("온도(℃)")
plt.savefig(os.path.join(OUT, "16_축이름.png"), dpi=120, bbox_inches="tight")
plt.show()
plt.close()

# -----------------------------------------------
# 3-3. 축 눈금 바꾸기 (xticks)
# -----------------------------------------------
# plt.xticks(위치, 글자) - 데이터는 그대로 두고, 가로축에 "보여 주는 글자" 만 교체
#   위치 리스트와 글자 리스트는 순서대로 짝 -> ★길이가 같아야 함 (plot 의 x·y 규칙과 같음)
#   요일이 1·2·3 숫자로 저장돼 있어도 그래프엔 월·화·수 글자가 직관적
#   긴 글자는 rotation 옵션으로 기울여 표시 (예: plt.xticks(위치, 글자, rotation=45))
print()
print("[3-3] 가로축 1~5 자리에 월·화·수·목·금 표시")
plt.plot([1, 2, 3, 4, 5], [62, 63, 65, 68, 72])
plt.xticks([1, 2, 3, 4, 5], ["월", "화", "수", "목", "금"])
plt.savefig(os.path.join(OUT, "17_xticks_요일.png"), dpi=120, bbox_inches="tight")
plt.show()
plt.close()

# -----------------------------------------------
# 3-4. legend 와 label 의 연결, 범례 위치(loc)
# -----------------------------------------------
# label  = 이름 적어 두기 (plot 안에). 이것만으론 범례가 안 나옴
# legend = 적어 둔 이름 보여 주기 (맨 마지막에 한 번). ★반드시 짝으로
#
# plt.legend(loc='위치') - 범례를 원하는 모서리로 이동 (loc = location)
#   'upper left' 왼쪽 위 / 'upper right' 오른쪽 위
#   'lower left' 왼쪽 아래 / 'lower right' 오른쪽 아래
#   loc 를 안 쓰면 'best' - matplotlib 이 알아서 덜 가리는 곳을 고름
# 요령: 데이터가 비어 있는 쪽으로. 상승하는 데이터는 보통 왼쪽 위가 비어 있음.
#       외울 필요 없이 빈 공간을 보고 그때그때, 자동 배치가 마음에 안 들 때만 옮기기.
print()
print("[3-4] 범례 - 각 plot 에 label, 맨 마지막에 legend 한 번")
b = [60, 61, 60, 62, 61]
plt.plot(x, a온도, label="A호기")
plt.plot(x, b, label="B호기")
plt.legend()
plt.savefig(os.path.join(OUT, "18_범례.png"), dpi=120, bbox_inches="tight")
plt.show()
plt.close()

print("[3-4-1] 범례 위치 옮기기 - 상승 데이터라 왼쪽 위(upper left)가 빔")
plt.plot([1, 2, 3, 4, 5], [62, 63, 65, 68, 72], label="C호기")
plt.plot([1, 2, 3, 4, 5], [60, 61, 62, 64, 66], label="D호기")
plt.legend(loc="upper left")
plt.savefig(os.path.join(OUT, "19_범례위치_upperleft.png"), dpi=120, bbox_inches="tight")
plt.show()
plt.close()

# -----------------------------------------------
# 3-5. figsize 로 그래프 크기 조절
# -----------------------------------------------
# plt.figure(figsize=(가로, 세로)) - 그래프 전체 크기를 인치로 지정 (도화지 크기 잡기)
# ★ figure 는 반드시 plot 보다 먼저. plot 다음에 쓰면 적용 안 됨
#   ("크기가 안 먹혀요" 질문은 대부분 순서가 뒤바뀐 경우)
# 시간에 따라 길게 이어지는 데이터는 가로를 길게 (예: 10, 4). 빽빽하면 가로를 늘리기.
print()
print("[3-5] figure 를 plot 보다 먼저 - 가로로 긴 그래프")
plt.figure(figsize=(10, 4))
plt.plot([1, 2, 3, 4, 5, 6, 7], [62, 63, 65, 68, 72, 75, 78])
plt.savefig(os.path.join(OUT, "20_figsize_10x4.png"), dpi=120, bbox_inches="tight")
plt.show()
plt.close()

# -----------------------------------------------
# 3-6. 격자 표시 (grid)
# -----------------------------------------------
#   plt.grid(True)            배경에 가로세로 격자선 -> 70과 75 사이면 72쯤이라고 빨리 읽힘
#   plt.grid(True, alpha=0.3) alpha = 진하기(0 투명 ~ 1 진함). 격자는 보조선이니 흐리게
# 점검 기준이 75도라면, 75 격자선을 따라 눈을 옮겨 언제 넘었는지 빠르게 확인.
print()
print("[3-6] 흐린 격자 - grid(True, alpha=0.3)")
plt.plot([1, 2, 3, 4, 5, 6, 7], [62, 63, 65, 68, 72, 75, 78])
plt.grid(True, alpha=0.3)
plt.savefig(os.path.join(OUT, "21_grid.png"), dpi=120, bbox_inches="tight")
plt.show()
plt.close()

# -----------------------------------------------
# 3-7. 그래프를 이미지 파일로 저장 (savefig)
# -----------------------------------------------
# plt.savefig('파일명.png') - 그래프를 이미지 파일로 저장
# ★ savefig 는 반드시 show 보다 먼저. 그리기 -> 꾸미기 -> savefig -> show 순서가 안전
#   show 로 화면에 띄우면 matplotlib 이 그래프를 비워 버려서, 그다음 savefig 하면 빈 그림이 저장됨
# 더 선명하게: dpi=150 또는 dpi=200 (dpi = 1인치에 점 몇 개)
# 교재처럼 파일명만 쓰면 "지금 작업 폴더" 에 생깁니다. 여기선 OUT 폴더 경로를 붙여 저장합니다.
#   bbox_inches="tight" 는 그림 둘레 빈 여백을 잘라 주는 옵션 (이 파일의 모든 저장에 씀)
print()
print("[3-7] 저장 - savefig 를 show 보다 먼저")
plt.plot([1, 2, 3], [62, 65, 72])
plt.title("C호기 온도 변화")
save_path = os.path.join(OUT, "22_C호기_온도.png")
plt.savefig(save_path, dpi=120, bbox_inches="tight")
plt.show()
plt.close()
print("    저장됐나 (os.path.exists):", os.path.exists(save_path))

# -----------------------------------------------
# 3-8. 색 이름과 16진수 색상 코드
# -----------------------------------------------
#   색 이름  'red', 'blue'  쉽지만 종류가 한정
#   16진수   '#FF5733'      #RRGGBB 형식 - 앞 두 자리 빨강, 가운데 초록, 뒤 파랑의 세기. 자유 지정
# 코드는 외우지 말고 color picker 에서 골라 복사. 노베이스 단계에선 색 이름으로 충분.
# 보고서 그래프마다 같은 16진수를 재사용하면 색이 통일돼 전문적으로 보입니다.
print()
print("[3-8] 색 이름 vs 16진수 코드")
plt.plot([1, 2, 3, 4, 5], [62, 63, 65, 68, 72], color="red", label="'red'")
plt.plot([1, 2, 3, 4, 5], [58, 59, 61, 64, 68], color="#FF5733", label="'#FF5733'")
plt.legend()
plt.savefig(os.path.join(OUT, "23_색이름_16진수.png"), dpi=120, bbox_inches="tight")
plt.show()
plt.close()

# -----------------------------------------------
# 3-9. 코드 작성 순서와 읽을 수 있는 그래프의 조건
# -----------------------------------------------
# ★ 올바른 순서: figure -> plot -> 꾸미기 -> savefig -> show
#   STEP 1 크기     plt.figure      도화지를 먼저 펴기
#   STEP 2 그리기   plt.plot        옵션은 쉼표로 이어 붙임
#   STEP 3 제목·축  title · xlabel · ylabel · legend   이 안에서는 순서 무관 (각자 다른 부분을 건드림)
#   STEP 4 저장     plt.savefig     반드시 show 바로 앞
#   STEP 5 보여주기 plt.show        마침표
#   펴고 -> 그리고 -> 달고 -> 찍고 -> 보여준다. 세 위치(figure 맨 앞·savefig·show 맨 뒤)만 지키면 됨
#
# 그래프를 그린 뒤 네 가지 점검
#   제목     무슨 그래프인지 한눈에 알 수 있는가
#   축 이름  두 축의 의미와 단위가 적혀 있는가
#   범례     선이 여럿일 때 어느 선이 어떤 설비인지 구분되는가
#   크기     빽빽하거나 너무 작아 안 보이는 곳이 없는가
# 화려함보다 기본. 제목·두 축·범례가 빠지면 분석이 아무리 좋아도 의심받습니다.
# 단위가 명확한가, 색이 의미 있게 쓰였는가, 데이터가 정렬됐는가까지 보면 충분합니다.

# -----------------------------------------------
# 실습 4. 제목·축·범례 갖춘 완성형 그래프
# -----------------------------------------------
# 목표: 제목·축 이름·범례를 모두 갖춘 읽히는 그래프 완성
# 단계: · figsize 로 가로로 긴 그래프 틀 만들기 (plot 보다 먼저)
#       · 두 설비를 색·마커를 달리해 겹쳐 그리기
#       · 제목·가로축·세로축 이름과 범례 위치를 지정
# 예상 결과: 제목·축 이름·범례를 갖춘 두 설비 비교 그래프
print("=" * 60)
print("[실습 4] 제목·축·범례 갖춘 완성형 그래프")
plt.figure(figsize=(10, 4))
plt.plot(a["일자"], a["온도"], label="A호기", color="blue", marker="o")
plt.plot(c["일자"], c["온도"], label="C호기", color="red", marker="s")
plt.title("A호기 vs C호기 온도 변화")
plt.xlabel("일자"); plt.ylabel("온도(℃)")  # 세미콜론(;)으로 두 명령을 한 줄에
plt.legend(loc="upper left")
plt.savefig(os.path.join(OUT, "24_실습4_완성형.png"), dpi=120, bbox_inches="tight")
plt.show()
plt.close()
# 이 그래프에서 읽을 것
#   파랑(안정)은 62~66도에서 평평, 빨강(위험)은 70 -> 83도로 계속 상승
#   상승 데이터라 왼쪽 위가 비어 범례가 선을 가리지 않음

# -----------------------------------------------
# 실습 5. 다중 센서 비교 그래프와 저장
# -----------------------------------------------
# 목표: 반복문으로 세 설비를 겹쳐 비교하고 이미지로 저장
# 단계: · 설비 이름과 색 목록을 반복하며 각 설비 온도 선 그리기
#       · 제목·축 이름·범례로 그래프를 완성
#       · savefig 로 그래프를 이미지 파일로 저장 (show 보다 먼저)
# 예상 결과: 세 설비 온도 비교 그래프가 파일로 저장
print()
print("[실습 5] 다중 센서 비교 그래프와 저장")
plt.figure(figsize=(10, 4))
for name, color in [("A호기", "blue"), ("B호기", "green"), ("C호기", "red")]:
    sub = df[df["설비명"] == name]  # 이번 차례 설비의 행만
    plt.plot(sub["일자"], sub["온도"], label=name, color=color, marker="o")
plt.title("설비별 온도 비교")
plt.xlabel("일자"); plt.ylabel("온도(℃)")
plt.legend()
save5 = os.path.join(OUT, "25_실습5_설비별_온도.png")
plt.savefig(save5, dpi=120, bbox_inches="tight")
plt.show()  # 교재 정답엔 없지만 화면으로도 보려면 savefig 다음에
plt.close()
print("    저장됐나:", os.path.exists(save5))
# 이 그래프에서 읽을 것
#   for 한 번이면 설비가 몇 대든 plot 줄을 복사할 필요가 없음
#   A·B호기는 60도대에 붙어 있고 C호기만 위로 떨어져 올라감

# -----------------------------------------------
# 실습 6. 선 그래프 자유 변형
# -----------------------------------------------
# 목표: 한 설비의 여러 센서를 한 그래프에 종합해 그리기
# 단계: · C호기의 온도·진동·소음을 한 그래프에 겹쳐 그리기
#       · 단위가 다른 진동은 배수를 곱해 눈에 보이게 보정
#       · 제목·축 이름·범례로 완성하고 함께 움직이는지 관찰
# 예상 결과: C호기 온도·진동·소음이 함께 상승하는 종합 그래프
# 진동은 2~4 mm/s 라 온도(70~80)와 같이 그리면 바닥에 깔림 -> 20배 해서 50~80 근처로 올림
# (그래서 범례에 "20배" 라고 꼭 적어 둡니다. 안 적으면 진동이 70 이라고 오해함)
print()
print("[실습 6] 선 그래프 자유 변형 - C호기 센서 종합")
plt.figure(figsize=(10, 4))
plt.plot(c["일자"], c["온도"], label="온도", marker="o")
plt.plot(c["일자"], c["진동"] * 20, label="진동(20배)", marker="s")
plt.plot(c["일자"], c["소음"], label="소음", marker="^")  # '^' = 세모 마커
plt.title("C호기 센서 종합")
plt.xlabel("일자"); plt.ylabel("측정값")
plt.legend()
plt.savefig(os.path.join(OUT, "26_실습6_C호기_센서종합.png"), dpi=120, bbox_inches="tight")
plt.show()
plt.close()
# 이 그래프에서 읽을 것
#   온도·진동·소음 세 선이 함께 오른쪽 위로 - 한 센서만 튀는 게 아니라 설비 전체가 나빠지는 신호
#   세로축이 "측정값" 인 건 단위가 섞였기 때문. 정확한 값은 원래 표에서 확인

print()
print("저장 폴더:", OUT)
print("저장된 그림:", len([f for f in os.listdir(OUT) if f.endswith(".png")]), "장")


# =====================================================================
# 오늘 정리
# =====================================================================
# 준비
#   import matplotlib.pyplot as plt               pyplot 을 plt 로
#   plt.rcParams['font.family'] = 'Malgun Gothic' 한글 글꼴 (맥 'AppleGothic')
#   plt.rcParams['axes.unicode_minus'] = False    마이너스 깨짐 방지
#
# 그리기
#   plt.plot(x, y)                    x·y 짝지어 점 -> 선. x·y 길이 같아야 함
#   plt.plot(y)                       x 생략 -> 0,1,2,... 자동
#   plt.plot(x, y, color='red')       선 색 (이름 또는 '#FF5733')
#   plt.plot(x, y, linestyle='--')    '-' 실선(기본) / '--' 점선
#   plt.plot(x, y, marker='o')        'o' 동그라미 / 's' 네모 / '^' 세모
#   plt.plot(x, y, label='A호기')     선 이름 적어 두기 (legend 와 짝)
#   plot 여러 번                       show 전까지 한 그래프에 겹침
#
# 꾸미기 (이 안에서는 순서 무관)
#   plt.title('C호기 일자별 온도 변화')  제목 - 설비명·값·기준
#   plt.xlabel('일자') / plt.ylabel('온도(℃)')  축 이름 - 단위까지
#   plt.xticks([1,2,3], ['월','화','수'])        눈금 글자 교체 (길이 같게, rotation= 기울이기)
#   plt.legend() / plt.legend(loc='upper left')  범례 표시 / 위치 (기본 best)
#   plt.grid(True, alpha=0.3)                    흐린 격자
#
# 크기·저장·표시 (★위치가 정해져 있음)
#   plt.figure(figsize=(10, 4))       맨 앞, plot 보다 먼저
#   plt.savefig('이름.png', dpi=150)  show 바로 앞 (뒤에 하면 빈 그림)
#   plt.show()                        맨 마지막 한 번
#
# 순서: figure -> plot -> 꾸미기 -> savefig -> show  (펴고·그리고·달고·찍고·보여준다)
# 점검: 제목 · 축 이름(단위) · 범례 · 크기
