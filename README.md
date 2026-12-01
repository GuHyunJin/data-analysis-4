# data-analysis-4

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white)

K-뉴딜 데이터분석 4기 과정 중 데이터 분석 파트 수업 코드와 파이썬 문제 풀이를 모아둔 저장소입니다.
파이썬 기초 파트는 [KNA_smart_maintenance_4th](https://github.com/GuHyunJin/KNA_smart_maintenance_4th)에 있습니다.

<br>

## 📚 수업 코드

| 단원 | 주제 | 주요 내용 | 파일 |
|:---:|---|---|---|
| 01 | 데이터 분석이란 | 분석하는 이유, 회귀와 분류 구분, 데이터 세 종류(센서 시계열 · 공정 조건 · 품질 측정) | `01_데이터분석이란.py` |
| 02 | NumPy 배열과 묶음 계산 | 리스트와 배열 비교, `zeros` · `ones` · `full`, `dtype` · `astype`, `shape` · `reshape`, `axis` | `02_Numpy_배열과_묶음계산.py`, `02_실습.py` |
| 03 | NumPy 센서 데이터와 이상 탐지 | `column_stack` · `vstack` · `hstack`, 결측치(`nan`)와 `genfromtxt`, `nanmean`, 센서별 스케일 맞추기 | `03_Numpy_센서데이터와_이상탐지.py` |

<br>

## ✍️ 파이썬 문제 풀이

단계마다 20문제씩, 문제 · 정답 · 해설 세 파일로 되어 있습니다.

| 단계 | 내용 | 문제 | 정답 | 해설 |
|---|---|---|---|---|
| 초급 | 기본 문법을 하나씩 써 보기 | `01_초급_문제.py` | `01_초급_정답.py` | `01_초급_해설.md` |
| 중급 | 여러 문법을 엮어 함수로 묶기 | `02_중급_문제.py` | `02_중급_정답.py` | `02_중급_해설.md` |
| 고급 | 신입 개발자가 받을 법한 작은 일 | `03_고급_문제.py` | `03_고급_정답.py` | `03_고급_해설.md` |

> 문제 파일은 원래 `python-problems` 폴더를 기준으로 만들어져서, 일부 문제가 쓰는 데이터(`members.csv`, `posts.txt` 등)는 이 저장소에 없습니다.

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
| 열처리 | `17_열처리*.csv`, `18_열처리.csv`, `19_열처리_공정.csv` |
| 예지보전 공개 데이터 | `19_ai4i_샘플.csv` (AI4I 2020), `20_cmapss_fd001_sample.csv` (NASA C-MAPSS) |

<br>

## ▶️ 실행 방법

```bash
pip install numpy
python 02_Numpy_배열과_묶음계산.py
```

> 데이터를 `data/...` 경로로 읽기 때문에 저장소 최상위 폴더에서 실행해야 합니다.
