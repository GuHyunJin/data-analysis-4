# data-analysis-4

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-150458?style=flat-square&logo=pandas&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557c?style=flat-square)

> **퀴즈 바로 풀기: https://guhyunjin.github.io/data-analysis-4/**
>
> **가이드 웹으로 보기: https://guhyunjin.github.io/data-analysis-4/실습/데이터분석_가이드웹/**

K-뉴딜 데이터분석 4기 과정 중 데이터 분석 파트 수업 코드와 파이썬 문제 풀이를 모아둔 저장소입니다.
파이썬 기초 파트는 [KNA_smart_maintenance_4th](https://github.com/GuHyunJin/KNA_smart_maintenance_4th)에 있습니다.

<br>

## 📚 수업 코드

| 단원 | 주제 | 주요 내용 | 파일 |
|:---:|---|---|---|
| 01 | 데이터 분석이란 | 분석하는 이유, 회귀와 분류 구분, 데이터 세 종류(센서 시계열 · 공정 조건 · 품질 측정) | `01_데이터분석이란.py` |
| 02 | NumPy 배열과 묶음 계산 | 리스트와 배열 비교, `zeros` · `ones` · `full`, `dtype` · `astype`, `shape` · `reshape`, `axis` | `02_Numpy_배열과_묶음계산.py`, `실습/문제들/02_실습.py` |
| 03 | NumPy 센서 데이터와 이상 탐지 | `column_stack` · `vstack` · `hstack`, 결측치(`nan`)와 `genfromtxt`, `nanmean`, 센서별 스케일 맞추기 | `03_Numpy_센서데이터와_이상탐지.py` |
| 04 | Matplotlib 선 그래프와 그래프 완성 | 한글 폰트, `plot` 옵션(색·선·마커), 여러 선, 제목·축·범례, `savefig` | `04_Matplotlib_선그래프와_그래프완성.py` |
| 05 | 분포 · 범주 · 관계 시각화 | `bar` · `barh`, `hist`와 bins, `scatter`와 기준선, `subplot` 리포트 | `05_Matplotlib_분포범주관계_시각화.py` |
| 06 | Seaborn 분포와 범주 시각화 | `histplot`(kde · hue), `boxplot`과 이상치, `countplot` vs `barplot` | `06_Seaborn_분포와_범주_시각화.py` |
| 07 | 관계 분석과 시각화 리포트 | `scatterplot` + hue, 상관계수와 `heatmap`, `subplots` 2x2 리포트 | `07_관계분석과_시각화리포트.py` |
| 08 | 제조 데이터 분석 종합 실습 | 구조 진단 → 결측 · IQR 이상치 정제 → 그룹 통계 · 상관 → 시각화 리포트, AI4I에 반복 적용 | `08_제조데이터분석_종합실습.py` |

> 04~08은 교재가 쓰는 원본 데이터(`설비센서_샘플.csv`, `equipment_sensor.csv`, `secom_샘플.csv`)가 없어서 `data/` 의 열처리 데이터로 대신했습니다. 그래서 출력 숫자가 교재와 다르고, 열 대응표는 각 파일 위쪽 주석에 있습니다. 04는 작은 표를 코드 안에서 만들어 씁니다.

<br>

## ✍️ 파이썬 문제 풀이

단계마다 20문제씩, 문제 · 정답 · 해설 세 파일로 되어 있습니다. 파일은 `실습/문제들/` 폴더에 있습니다.

| 단계 | 내용 | 문제 | 정답 | 해설 |
|---|---|---|---|---|
| 초급 | 기본 문법을 하나씩 써 보기 | `01_초급_문제.py` | `01_초급_정답.py` | `01_초급_해설.md` |
| 중급 | 여러 문법을 엮어 함수로 묶기 | `02_중급_문제.py` | `02_중급_정답.py` | `02_중급_해설.md` |
| 고급 | 신입 개발자가 받을 법한 작은 일 | `03_고급_문제.py` | `03_고급_정답.py` | `03_고급_해설.md` |

> 문제 파일은 원래 `python-problems` 폴더를 기준으로 만들어져서, 일부 문제가 쓰는 데이터(`members.csv`, `posts.txt` 등)는 이 저장소에 없습니다.

<br>

## 📝 데이터분석 복습

| 폴더 | 내용 |
|---|---|
| `실습/데이터분석_쉬운가이드/` | 데이터분석 실습코드 01~22 단원을 쉽게 풀어 쓴 가이드 (12~22는 단원마다 확인 문제 5개) |
| `실습/데이터분석_점검문제/` | 가이드 01~12 단원으로 만든 처음 배우는 사람용 점검 문제 60개 (단원마다 5문제, 문제 · 정답 · 해설) |
| `실습/데이터분석_점검문제2/` | 가이드 13~22 단원으로 만든 처음 배우는 사람용 점검 문제 50개 (단원마다 5문제, 문제 · 정답 · 해설) |
| `실습/데이터분석_가이드웹/` | 쉬운 가이드 11단원을 한 페이지로 모은 웹사이트 (단원별 핵심 · 한 장 요약 강조) |
| `실습/데이터분석_퀴즈/` | 점검 문제를 4지선다로 바꾼 웹 퀴즈 (`index.html` 을 브라우저로 열기) |

<br>

## 🏭 실습 데이터

`data/` 폴더에 제조 설비 데이터가 들어 있습니다.

| 설비 / 공정 | 파일 |
|---|---|
| 프레스 · ICT 검사 | `08_summary.csv`, `09_ict_inspection*.csv` |
| MCT 공구 | `10_mct_tool.csv` |
| 다이캐스팅 | `11_diecasting_series.csv`, `13_diecasting_*.csv`, `16_diecasting.csv` |
| 유압 장비 | `11_hydraulic_cooler.csv`, `14_hydraulic*.csv` |
| 지하철 공기압축기 | `12_metro_*.csv` |
| 사출성형 · 용접 | `15_사출성형_*.csv`, `16_welding.csv` |
| 열처리 | `17_열처리*.csv`, `18_열처리.csv`, `19_열처리_공정.csv`, `22_열처리.csv` |
| 전기 패널 | `23_전기Panel.csv` |
| 예지보전 공개 데이터 | `19_ai4i_샘플.csv` (AI4I 2020), `20~29_cmapss_*.csv` · `20~24_*timestamp*.csv` (NASA C-MAPSS), `25~29_mimii_*.csv` (MIMII 설비 소리) |

<br>

## ▶️ 실행 방법

```bash
pip install numpy pandas matplotlib seaborn
python 02_Numpy_배열과_묶음계산.py
```

> 데이터를 `data/...` 경로로 읽기 때문에 저장소 최상위 폴더에서 실행해야 합니다. (04~08은 어디서 실행해도 됩니다. 그래프는 `outputs/` 에 저장되고, 창을 닫아야 다음 그래프로 넘어갑니다.)
