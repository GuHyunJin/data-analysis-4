# 05. 판다스 - 고르기, 정렬, 합치기

> 이 단원을 한 문장으로: "필요한 줄만 골라서, 줄 세우고, 다른 표랑 짝 맞춰 붙여요."

---

## 오늘의 이야기

우리 반에는 공책이 두 권 있어요.
한 권은 "간식 먹은 기록장"이에요. 누가 간식을 먹을 때마다 한 줄씩 늘어나요.
다른 한 권은 "반 친구 명단"이에요. 친구 한 명에 딱 한 줄이에요.
오늘은 기록장에서 "초콜릿 먹은 줄만" 골라 보고, 많이 먹은 순서로 줄 세워 봐요.
마지막엔 출석번호로 짝을 맞춰서, 기록장 옆 칸에 명단의 "모둠 이름"을 옮겨 적어요.
그런데 명단에 없는 친구가 있으면 줄 수가 달라져요. 그래서 붙인 뒤엔 꼭 줄 수를 세어요.

수업에서는 이 이야기가 공장 이야기로 바뀌어요.

```
간식 기록장  ->  shot   (주조 설비가 부품을 한 번 찍을 때마다 한 줄, 200줄)
친구 명단    ->  master (설비 한 대에 한 줄, 5줄. "설비 대장"이라고 불러요)
출석번호     ->  설비ID (두 표를 짝 맞추는 열. "키(key)"라고 불러요)
```

수업의 기억 문장 셋이에요.

1. 이름으로 고를 때는 `loc`, 번호로 고를 때는 `iloc`.
2. 조건 두 개는 `&` 로 엮고, 조건마다 괄호로 감싸요.
3. 합친 다음에는 줄 수를 세어요.

---

## 오늘 배우는 것

- [ ] 이름표로 줄과 열 고르기 (`loc`, `at`)
- [ ] 위에서 몇 번째인지로 고르기 (`iloc`, `iat`)
- [ ] 조건에 맞는 줄만 고르기 (불리언 마스크, `&` `|` `~`)
- [ ] 조건을 짧게 쓰기 (`between`, `isin`, `.str`, `query`)
- [ ] 줄 세우기 (`sort_values`, `nlargest`, `nsmallest`)
- [ ] 두 표를 키로 붙이기 (`pd.merge`, `how`, `indicator`)
- [ ] 같은 모양의 표 이어 붙이기 (`pd.concat`)

---

## 준비 코드 (먼저 한 번 실행해요)

아래 "해 보기" 코드는 모두 이 준비 코드를 먼저 돌렸다고 생각하고 써요.
`data` 폴더가 있는 곳에서 실행해야 해요.

```python
import pandas as pd

shot = pd.read_csv("data/13_diecasting_shot.csv", encoding="utf-8-sig")      # 로그 200줄
master = pd.read_csv("data/13_diecasting_master.csv", encoding="utf-8-sig")  # 설비 대장 5줄
small = pd.read_csv("data/13_diecasting_small.csv", encoding="utf-8-sig")    # 작은 표 30줄
```

세 표는 이렇게 생겼어요.

| 변수 | 크기 | 빈 칸 | 하는 일 |
|---|---|---|---|
| `shot` | 200줄 8열 | 70개 | 주로 쓰는 기록 표 (로그) |
| `master` | 5줄 5열 | 0개 | 설비마다 한 줄인 설비 대장 (기준표) |
| `small` | 30줄 8열 | 0개 | 눈으로 세어 보는 작은 표 |

### 열자마자 확인: 두 표의 키가 맞나

- **비유:** 도서관 대출장은 빌릴 때마다 한 줄씩 늘어요. 책 목록표는 책 한 권에 한 줄이에요. 두 공책은 책 등록번호로 짝을 맞춰요.
- **진짜 이름:** 로그(log) = 일이 생길 때마다 쌓이는 기록 표. 기준표 = 잘 안 바뀌는 고정 정보 표. 키(key) = 두 표를 짝 맞추는 열.
- **해 보기:**

```python
print(shot.shape, master.shape)
print(sorted(set(shot["설비ID"]) - set(master["설비ID"])))   # 로그에만 있는 것
print(sorted(set(master["설비ID"]) - set(shot["설비ID"])))   # 대장에만 있는 것
```

- **결과는?** `(200, 8) (5, 5)`, 그다음 `['DIE-C-01']`, `['DIE-D-01']` 이 나와요.
- **조심!** 키는 믿지 말고 먼저 확인해요. 이 어긋남 하나가 뒤에서 줄 수를 바꿔요.

---

## 하나씩 알아보기

### 1. 이름표로 고르기(loc), 자리로 고르기(iloc)

- **비유:** 신발장을 "김하나 칸"처럼 이름표로 찾으면 `loc`, "왼쪽에서 세 번째 칸"처럼 자리로 찾으면 `iloc` 이에요.
- **진짜 이름:**
  - `loc[줄, 열]` = 이름표(인덱스, 열 이름)로 골라요.
  - `iloc[줄, 열]` = 0부터 센 위치 번호로 골라요. `-1` 은 맨 뒤예요.
  - `at`, `iat` = 칸 하나만 꺼내는 전용 도구예요.
- **해 보기:**

```python
print(small.loc[0:2, ["설비ID", "형체력", "품질등급"]])  # 이름표 0~2, 열 셋
print(small.iloc[0:2, 1:4])                              # 위치 0~1, 열 번호 1~3
print(small.at[0, "형체력"], small.iat[0, 6])            # 칸 하나
print(small.iloc[-1]["샷"])                              # 맨 뒤 줄의 샷
```

- **결과는?** `at` 과 `iat` 둘 다 `258.0` 이에요(6번 열이 형체력이라서요). 맨 뒤 줄의 샷은 `30` 이에요.
- **조심!** 쉼표 앞이 줄, 쉼표 뒤가 열이에요. 엑셀의 "3행 B열" 순서와 같아요.

이름 하나를 주면 Series(한 줄짜리), 목록을 주면 표(DataFrame)가 나와요.

```
small.loc[0]       -> Series (줄 하나가 세로로 서요)
small.loc[[0]]     -> 1줄짜리 표 (대괄호 두 겹)
small.loc[[0,2,4]] -> 3줄짜리 표
```

---

### 2. 똑같이 0:5 라고 썼는데 줄 수가 달라요 (함정 1)

- **비유:** "12쪽부터 15쪽까지 풀어요"는 15쪽도 풀어요(`loc`). "12쪽부터 15쪽 앞까지"는 14쪽까지만 풀어요(`iloc`). 그런데 코드는 둘 다 `0:5` 라서 눈으로는 구별이 안 돼요.
- **진짜 이름:** `loc` 구간은 끝을 포함해요. `iloc` 구간은 파이썬 목록처럼 끝을 빼요.
- **해 보기:**

```python
print(len(small.loc[0:5]))    # 끝 포함
print(len(small.iloc[0:5]))   # 끝 빠짐
print([10, 11, 12, 13, 14, 15][0:5])   # 파이썬 목록도 끝을 빼요
```

- **결과는?** `6`, `5`, 그리고 `[10, 11, 12, 13, 14]` 예요.
- **조심!** 오류 없이 숫자만 달라져요. 고른 뒤엔 `len()` 으로 줄 수를 세어 봐요.

둘을 섞어 쓰면 오류가 나요. 오류 이름으로 원인을 알 수 있어요.

| 이렇게 쓰면 | 나오는 오류 |
|---|---|
| `small.iloc[0, "형체력"]` (iloc 에 열 이름) | `ValueError` |
| `small.loc[0, 2]` (loc 에 열 번호) | `KeyError: 2` |
| `small.loc[100]` (없는 이름표) | `KeyError: 100` |
| `small.iloc[100]` (범위 밖 위치) | `IndexError` |

---

### 3. 골라내면 이름표가 그대로 따라와요 (함정 2)

- **비유:** 몇 명이 전학 가도 남은 신발장 이름표는 그대로라 번호가 띄엄띄엄해져요. 그러면 "첫 번째 칸"과 "0번 이름표 칸"이 다른 칸이 돼요.
- **진짜 이름:**
  - `reset_index(drop=True)` = 이름표를 0, 1, 2... 로 다시 매겨요.
  - `set_index("열")` = 그 열을 이름표로 올려요.
- **해 보기:**

```python
bad = small[small["품질등급"] == "불량"]
print(bad.index.tolist())                          # 이름표가 띄엄띄엄
print(bad.iloc[0]["샷"], bad.loc[4]["샷"])          # 같은 줄이에요
print(bad.reset_index(drop=True).index.tolist())   # 다시 0부터
byid = small.set_index("설비ID")
print(byid.loc["DIE-A-01", "형체력"].mean())
```

- **결과는?** 이름표가 `[4, 9, 14, 19, 24, 29]` 예요. `iloc[0]` 과 `loc[4]` 는 둘 다 샷 `5` 예요. 다시 매기면 `[0, 1, 2, 3, 4, 5]`. DIE-A-01 평균 형체력은 `255.2` 예요.
- **조심!** `bad.loc[0]` 은 `KeyError` 가 나서 차라리 나아요. 이름표 0 이 우연히 살아 있으면 오류 없이 엉뚱한 줄을 줘요.
- **조심!** `drop=True` 를 빼면 옛 이름표가 `index` 라는 새 열로 남아요.

---

### 4. 조건은 O, X 목록을 만들어요 (불리언 마스크)

- **비유:** 출석부에 "도서관 갈 사람?" 답을 이름마다 O, X 로 적어요. 아직 아무도 안 움직였어요. 결석한 친구(빈 칸)는 어떤 질문에도 X 가 적혀요.
- **진짜 이름:**
  - 불리언(boolean) = 참(True)과 거짓(False) 두 가지만 있는 값.
  - 마스크(mask) = 그 참·거짓 목록. True 자리만 통과시키는 가림판이에요.
  - `~` = 참과 거짓을 뒤집어요.
- **해 보기:**

```python
mask = shot["형체력"] > 300
print(len(mask), int(mask.sum()))                    # 목록 길이, True 개수
print(int((shot["형체력"] <= 300).sum()))            # 반대 조건
print(int(shot["형체력"].isna().sum()))              # 빈 칸 수
heavy = shot.loc[mask, ["샷", "설비ID", "형체력"]]   # 줄과 열을 한 번에
print(heavy.shape, len(shot.loc[~mask]))
```

- **결과는?** 길이 `200`, True `80`. 반대 조건은 `106`. 둘을 더하면 186이라 200이 안 돼요. 빈 칸 `14` 개가 양쪽 다 False 라서요. `~mask` 는 빈 칸까지 넣어서 `120` 줄이에요.
- **조심!** "300 넘는 줄 + 300 이하인 줄 = 전체"가 아니에요. 빈 칸 줄은 따로 `isna()` 로 세요.

거른 결과는 새 표예요.

```python
part = shot.loc[mask].copy()
part["판정"] = "점검대상"
print("판정" in shot.columns)   # 원본에는 안 생겨요
```

- **결과는?** `False` 예요. 복사본에만 열이 생겨요.
- **조심!** 거른 표를 고쳐 놓고 "원본을 고쳤다"고 믿으면 안 돼요. 경고도 없이 원본은 그대로예요. `.copy()` 를 붙여 "따로 쓰는 표"라고 드러내요.

---

### 5. 조건 두 개는 `&` 와 괄호로 (함정 3)

- **비유:** "키 큰 사람" O, X 표와 "안경 쓴 사람" O, X 표를 나란히 놓고, 줄마다 "둘 다 O 인가" 보는 게 `&` 예요. `and` 는 "이 표 한 장이 통째로 참이냐"를 물어서 대답을 못 해요.
- **진짜 이름:** `&` = 둘 다(and), `|` = 하나라도(or), `~` = 반대(not).
- **해 보기:**

```python
both = (shot["형체력"] > 350) & (shot["사이클타임"] > 30)
either = (shot["형체력"] > 350) | (shot["사이클타임"] > 30)
print(int(both.sum()), int(either.sum()))
slow_light = (shot["사이클타임"] > 30) & ~(shot["형체력"] > 350)
print(int(slow_light.sum()))
```

- **결과는?** `77`, `84`, 그리고 느린데 안 무거운 줄은 `7` 이에요.
- **조심!** 여덟 함정 중 오류가 꼭 나는 건 이것 하나예요.

```
(조건) and (조건)        -> ValueError  ("The truth value of a Series is ambiguous")
조건 & 조건 (괄호 없음)  -> TypeError   (& 가 먼저 계산돼서 엉뚱하게 묶여요)
(조건) & (조건)          -> 정답
```

---

### 6. 조건을 짧게 쓰는 도구들

- **비유:** "3학년부터 5학년까지 와요"는 3학년도 5학년도 와요(`between`). "1반, 3반, 5반 모여요"는 한 번에 부르기예요(`isin`).
- **진짜 이름:**
  - `between(a, b)` = a 이상 b 이하. 양쪽 끝을 포함해요. 끝을 빼려면 `inclusive="neither"`.
  - `isin([...])` = 목록 안에 있나.
  - `.str.startswith`, `.str.contains`, `.str.replace` = 글자 열 전용 도구.
  - `query("조건 글자")` = 조건을 따옴표 안에 글자로 적어요.
- **해 보기:**

```python
print(int(shot["사이클타임"].between(20, 21).sum()))
print(int(shot["품질등급"].isin(["불량", "주의"]).sum()))
print(int((~shot["설비ID"].isin(master["설비ID"])).sum()))   # 대장에 없는 설비 줄
print(int(shot["설비ID"].str.startswith("DIE-A").sum()))
limit = 370
print(shot.query("형체력 > 350 and 사이클타임 > 30").shape, shot.query("형체력 > @limit").shape)
```

- **결과는?** `70`, `38`, `15`, `111`, 그리고 `(77, 8) (38, 8)` 이에요.
- **조심!** 따옴표 안(`query`)에서는 `and`, 따옴표 밖에서는 `&` 예요. 반대라서 헷갈려요.
- **조심!** 열 이름에 공백이 있으면 `query` 가 `SyntaxError` 를 내요. 백틱으로 감싸요: `` `사이클 타임` < 21 ``.
- **조심!** 숫자 열에 `.str` 을 붙이면 `AttributeError` 예요. 글자 열에만 써요.

---

### 7. 줄 세우기와 빈 칸의 자리 (함정 4)

- **비유:** 운동회에서 번호표를 단 채 키 순서로 서면, 번호표도 몸이랑 같이 움직여요. 키를 안 잰 친구는 맨 끝에 세우는데, 맨 끝은 "제일 큰 친구" 자리예요.
- **진짜 이름:**
  - `sort_values("열", ascending=False)` = 큰 것부터. 기본(True)은 작은 것부터.
  - `na_position="first"` = 빈 칸을 맨 앞으로.
  - `kind="stable"` = 값이 같으면 원래 순서를 지켜요.
- **해 보기:**

```python
up = shot.sort_values("형체력")
print(up["형체력"].tail(3).tolist())      # 맨 뒤 = 빈 칸!
print(shot["형체력"].max())               # 진짜 최댓값
two = shot.sort_values(["품질등급", "형체력"], ascending=[True, False], kind="stable")
print(two[["샷", "형체력", "품질등급"]].head(3))
```

- **결과는?** 맨 뒤 세 개가 `[nan, nan, nan]` 이에요. 진짜 최댓값은 `384.0` 이에요. 두 번째 표는 품질등급 가나다순(불량, 양품, 주의), 그 안에서 형체력 큰 순이에요.
- **조심!** 작게 세운 표의 `tail()` 로 "제일 큰 값"을 찾으면 빈 칸이 나와요. 제일 큰 값은 `max()` 나 `nlargest()` 로 물어요.
- **조심!** 같은 값끼리 순서는 기본 정렬에서 보장되지 않아요. 등급처럼 같은 값이 많은 열은 `kind="stable"` 을 붙여요.
- **조심!** 정렬은 새 표를 돌려줘요. 원본 `shot` 순서는 그대로예요.

---

### 8. 위에서 N개 바로 뽑기와 이름표 순서로 되돌리기

- **비유:** "키 큰 친구 5명 나와요"를 한 번에 부르는 말이에요. 5등이 동점이면 누구를 부를지도 정해야 해요.
- **진짜 이름:**
  - `nlargest(n, "열")`, `nsmallest(n, "열")` = 큰 것, 작은 것 n개. 빈 칸은 알아서 빼요.
  - `keep="all"` = 경계에 걸린 동점을 다 넣어요(n개보다 많아질 수 있어요).
  - `sort_index()` = 값 말고 이름표 순서로 다시 세워요.
- **해 보기:**

```python
print(shot.nlargest(5, "형체력")["형체력"].tolist())
print(len(shot.nlargest(5, "형체력", keep="all")))
top = shot.sort_values("형체력", ascending=False).head(5)
print(top.sort_index().index.tolist())
```

- **결과는?** 형체력은 `[384.0, 382.0, 382.0, 382.0, 382.0]` 예요. 382가 여러 개라 `keep="all"` 은 `6` 줄이에요.
- **조심!** 동점이 있으면 `nlargest` 와 `sort_values + head` 가 서로 다른 샷을 고를 수 있어요. 비교할 땐 "누가 들어갔나"로 봐요. 찍힌 순서로 비교하면 헛걸음해요.

---

### 9. 두 표를 키로 붙이기, 그리고 how 네 가지 (함정 5)

- **비유:** 사서가 대출 기록마다 등록번호로 목록표를 찾아 옆 칸에 옮겨 적는 일이 `merge` 예요. 목록표에 없는 책이면 어떻게 할지 정하는 게 `how` 예요.
- **진짜 이름:**
  - `pd.merge(왼쪽, 오른쪽, on="키", how=...)` = 키로 짝지어 옆으로 붙여요. 엑셀의 VLOOKUP 과 비슷해요.
  - `indicator=True` = `_merge` 열을 만들어 어디서 온 줄인지 적어요(`both`, `left_only`, `right_only`).
- **해 보기:**

```python
for how in ["inner", "left", "right", "outer"]:
    print(how, pd.merge(shot, master, on="설비ID", how=how).shape)
checked = pd.merge(shot, master, on="설비ID", how="outer", indicator=True)
print(checked["_merge"].value_counts().to_dict())
```

- **결과는?**

```
inner (185, 12)   양쪽에 다 있는 키만
left  (200, 12)   왼쪽(로그) 줄은 다 남김
right (186, 12)   오른쪽(대장) 줄은 다 남김
outer (201, 12)   한쪽에만 있어도 다 남김
_merge: both 185 / left_only 15 / right_only 1
```

- **조심!** `how` 를 안 적으면 기본값 `inner` 예요. 짝 없는 15줄이 경고도 없이 사라져요. `inner` 를 쓸 때도 `how` 를 적어 둬요.

검산 그림이에요.

```
inner 185 + left_only 15             = 200 = left
inner 185 + right_only 1             = 186 = right
inner 185 + left_only 15 + right_only 1 = 201 = outer
```

어떤 how 를 고를지는 질문이 정해요.

| 질문 | how |
|---|---|
| 모든 샷에 설비 정보를 붙여라 | `left` |
| 대장에 등록된 설비의 샷만 보자 | `inner` |
| 등록됐지만 샷이 없는 설비도 보자 | `outer` |

붙이고 나면 드디어 계산이 돼요.

```python
joined = pd.merge(shot, master, on="설비ID", how="inner")
joined["형체력비율"] = (joined["형체력"] / joined["정격형체력"] * 100).round(1)
print(int((joined["형체력비율"] > 100).sum()))
```

- **결과는?** 정격을 넘은 줄이 `74` 줄이에요.

---

### 10. 붙였더니 2024 가 2024.0 이 되고, 줄이 불어나요 (함정 6, 7)

- **비유:** 정수만 들어가는 칸에는 "비었음" 표시를 넣을 자리가 없어요. 그래서 빈 칸이 하나라도 생기면 칸 전체가 소수 칸으로 바뀌어요. 그리고 목록표에 같은 책이 두 줄 있으면, 대출 한 번이 두 번처럼 적혀요.
- **진짜 이름:**
  - float64 = 소수점 있는 수의 열. 빈 칸(NaN)은 소수로만 나타낼 수 있어요.
  - `astype("Int64")` (대문자 I) = 빈 칸이 있어도 정수로 남겨요. 빈 칸은 `<NA>` 로 찍혀요.
  - `validate="many_to_one"` = "오른쪽 키는 한 줄씩이어야 해"를 검사해요. 어기면 `MergeError`.
- **해 보기:**

```python
left = pd.merge(shot, master, on="설비ID", how="left")
print(master["도입연도"].dtype, "->", left["도입연도"].dtype)
print(sorted(left["도입연도"].astype("Int64").dropna().unique().tolist()))
dup = pd.concat([master, master.iloc[[0]]], ignore_index=True)   # 일부러 중복 한 줄
print(pd.merge(shot, dup, on="설비ID", how="inner").shape)
print(len(dup) == dup["설비ID"].nunique())                       # 붙이기 전 검사
```

- **결과는?** `int64 -> float64` 예요. `Int64` 로 바꾸면 `[2018, 2019, 2020, 2021]` 처럼 정수로 돌아와요(left 라서 대장에만 있는 2024 는 없어요). 중복 대장으로 붙이면 185줄이 `(248, 12)` 가 돼요. DIE-A-01 이 63줄이라 63줄이 더 생긴 거예요. 마지막 검사는 `False` 예요.
- **조심!** `2024 == 2024.0` 은 `True` 라 값은 같아요. 보기만 달라져요. 빈 칸 수(15개)는 꼭 세요.
- **조심!** 기준표를 붙일 때는 `validate="many_to_one"` 을 붙여 두면, 중복이 있을 때 그 자리에서 멈춰요.

---

### 11. 키 이름이 다를 때, 눈에 안 보이는 공백 하나 (함정 8)

- **비유:** 한 명단엔 "번호", 다른 명단엔 "출석번호"라고 적혀 있으면 따로 말해 줘야 해요. 그리고 "김하나"와 "김하나 "(끝에 한 칸)는 사람 눈엔 같지만 컴퓨터는 다른 사람으로 봐요.
- **진짜 이름:**
  - `left_on="설비ID", right_on="장비코드"` = 양쪽 키 이름이 다를 때.
  - `suffixes=("_측정", "_기준")` = 겹치는 열 이름에 붙일 꼬리표. 기본은 뜻 없는 `_x`, `_y` 예요.
  - `.str.strip()` = 앞뒤 공백 떼기. `.str.upper()` = 대문자로. `repr()` = 있는 그대로 보기.
- **해 보기:**

```python
dirty = pd.DataFrame({"설비ID": ["DIE-A-01 ", "DIE-A-02", "die-b-01"], "샷수": [12, 9, 7]})
print([repr(v) for v in dirty["설비ID"]])
r1 = pd.merge(dirty, master, on="설비ID", how="left", indicator=True)
print((r1["_merge"] == "both").sum())
dirty["설비ID"] = dirty["설비ID"].str.strip().str.upper()
r2 = pd.merge(dirty, master, on="설비ID", how="left", indicator=True)
print((r2["_merge"] == "both").sum())
```

- **결과는?** `repr` 로 보면 `'DIE-A-01 '` 처럼 끝 공백이 보여요. 고치기 전엔 3줄 중 `1` 줄만 붙어요. `strip` 과 `upper` 뒤엔 `3` 줄 다 붙어요.
- **조심!** 실제 로그와 대장에는 이런 공백이 없어요. 수업에서 설명용으로 만든 표예요.
- **조심!** `left_on`, `right_on` 으로 붙이면 키 열이 두 개 다 남아요. `drop(columns=["장비코드"])` 로 하나를 지워요.

---

### 12. 같은 모양의 표 이어 붙이기 (concat)

- **비유:** `merge` 가 번호 보고 짝 찾아 옆 칸에 적는 일이라면, `concat` 은 1반 명단 아래에 2반 명단을 그냥 이어 붙이는 일이에요.
- **진짜 이름:**
  - `pd.concat([표1, 표2])` = 위아래로 쌓아요. 키를 안 봐요.
  - `ignore_index=True` = 이름표를 0부터 다시 매겨요.
  - `axis=1` = 좌우로 붙여요. 이때는 같은 이름표끼리 짝지어요.
- **해 보기:**

```python
stacked = pd.concat([small.iloc[:3], small.iloc[-2:]])
print(stacked.index.tolist())
print(pd.concat([small.iloc[:3], small.iloc[-2:]], ignore_index=True).index.tolist())
short = small.iloc[:2].drop(columns=["형체력", "품질등급"])
mixed = pd.concat([small.iloc[:2], short], ignore_index=True)
print(mixed.shape, int(mixed.isna().sum().sum()))
```

- **결과는?** 이름표가 `[0, 1, 2, 28, 29]` 예요. 다시 매기면 `[0, 1, 2, 3, 4]`. 열이 다른 표를 쌓으면 `(4, 8)` 에 빈 칸 `4` 개가 조용히 생겨요.
- **조심!** `concat(axis=1)` 은 순서가 아니라 이름표로 짝지어요. 이름표가 안 겹치면 3줄 + 3줄이 6줄이 되고 빈 칸이 생겨요.

```
merge  -> 정보를 더해요. 열이 늘고 줄은 그대로여야 정상. 끝나면 줄 수를 세요.
concat -> 같은 모양을 모아요. 줄이 늘고 열은 그대로. 끝나면 열 수와 빈 칸 수를 세요.
```

---

## 함정 모음

| 함정 | 무슨 일이 생기나 | 이렇게 피해요 |
|---|---|---|
| 1. 같은 `0:5` | `loc` 은 6줄, `iloc` 은 5줄. 오류 없음 | 고른 뒤 `len()` 으로 줄 수 세기 |
| 2. 골라낸 표의 이름표 | 이름표가 띄엄띄엄. `loc[0]` 이 오류 나거나 엉뚱한 줄 | 위치는 `iloc`, 필요하면 `reset_index(drop=True)` |
| 3. `and` 와 괄호 | `and` 는 `ValueError`, 괄호 빠지면 `TypeError` | `(조건) & (조건)` |
| 4. 정렬과 빈 칸 | 빈 칸이 맨 뒤(제일 큰 자리)로. 같은 값 순서가 흔들림 | 최댓값은 `max`, `nlargest`. 정렬엔 `kind="stable"` |
| 5. merge 의 how | 기본 `inner` 라 짝 없는 줄이 조용히 사라짐(200 -> 185) | `how` 를 적고 `indicator=True` 로 확인 |
| 6. 2024 -> 2024.0 | 빈 칸이 생겨 정수 열이 소수 열로 | 빈 칸 수 세기, 필요하면 `astype("Int64")` |
| 7. 키 중복 | 줄이 곱해짐(185 -> 248) | 붙이기 전 `nunique` 비교, `validate="many_to_one"` |
| 8. 키의 공백, 대소문자 | 화면엔 같은데 안 붙음 | `repr` 로 보기, `.str.strip()`, `.str.upper()` |

여덟 개 중 오류가 꼭 나는 건 3번 하나뿐이에요. 나머지는 조용히 숫자만 바뀌어요.

---

## 한 장 요약

| 하고 싶은 일 | 이렇게 써요 | 기억 주문 |
|---|---|---|
| 이름표로 줄, 열 고르기 | `df.loc[0:2, ["A", "B"]]` | loc 은 이름, 끝 포함 |
| 위치로 고르기 | `df.iloc[0:2, 1:4]`, `df.iloc[-1]` | iloc 은 번호, 끝 빠짐 |
| 칸 하나 꺼내기 | `df.at[0, "A"]`, `df.iat[0, 6]` | 칸 하나는 at |
| 이름표 다시 매기기 | `df.reset_index(drop=True)` | 거르면 번호가 따라와요 |
| 조건에 맞는 줄 | `df.loc[df["A"] > 300]` | 조건은 O, X 목록 |
| 조건 두 개 | `df.loc[(조건1) & (조건2)]` | and 말고 &, 괄호 꼭 |
| 범위, 목록 조건 | `between(20, 21)`, `isin([...])` | between 은 양끝 포함 |
| 글자로 조건 쓰기 | `df.query("A > 350 and B > 30")` | 따옴표 안은 and |
| 큰 순서로 세우기 | `sort_values("A", ascending=False, kind="stable")` | 빈 칸은 맨 뒤 |
| 위에서 N개 | `df.nlargest(5, "A")` | 제일 큰 건 tail 말고 nlargest |
| 키로 옆에 붙이기 | `pd.merge(a, b, on="키", how="left")` | 합친 뒤 줄 수 세기 |
| 어디서 온 줄인지 | `indicator=True` -> `_merge` 열 | 줄 수 다르면 켜 보기 |
| 키 중복 막기 | `validate="many_to_one"` | 기준표는 키당 한 줄 |
| 아래로 쌓기 | `pd.concat([a, b], ignore_index=True)` | 쌓은 뒤 빈 칸 세기 |

---

## 스스로 확인 퀴즈

**1.** `small.loc[10:14]` 와 똑같은 줄을 `iloc` 으로 고르려면 숫자를 어떻게 써야 할까요?

<details><summary>정답</summary>

`small.iloc[10:15]` 예요. `iloc` 은 끝을 빼니까 하나 더 줘야 해요. `small` 은 이름표가 0부터 차례라서 두 결과가 같아요.

</details>

**2.** `shot["형체력"] > 300` 은 80줄, `shot["형체력"] <= 300` 은 106줄이에요. 더하면 186인데 표는 200줄이에요. 14줄은 어디 갔을까요?

<details><summary>정답</summary>

형체력이 빈 칸인 14줄이에요. 빈 칸은 어떤 비교를 해도 False 라서 양쪽 다 안 들어가요. `shot["형체력"].isna().sum()` 으로 세면 14가 나와요.

</details>

**3.** 아래 코드는 왜 오류가 날까요? 어떻게 고칠까요?

```
shot[(shot["형체력"] > 350) and (shot["사이클타임"] > 30)]
```

<details><summary>정답</summary>

`and` 는 "목록 전체가 참이냐"를 물어서 `ValueError` 가 나요. `&` 로 바꿔요: `shot[(shot["형체력"] > 350) & (shot["사이클타임"] > 30)]`. 괄호도 꼭 있어야 해요.

</details>

**4.** 로그 200줄에 대장을 `pd.merge(shot, master, on="설비ID")` 로 붙였더니 185줄이 됐어요. 왜 그럴까요? 200줄을 다 지키려면 어떻게 할까요?

<details><summary>정답</summary>

`how` 를 안 적어서 기본값 `inner` 가 됐어요. 대장에 없는 DIE-C-01 의 15줄이 빠졌어요. `how="left"` 를 주면 200줄이 남아요. `indicator=True` 를 켜면 `left_only` 15줄이 보여요.

</details>

**5.** 작은 것부터 정렬한 표에서 `tail(1)` 로 "제일 큰 형체력"을 찾았더니 `nan` 이 나왔어요. 왜 그럴까요?

<details><summary>정답</summary>

정렬하면 빈 칸이 기본으로 맨 뒤에 가요. 작은 것부터 세우면 맨 뒤가 제일 큰 값 자리라서 빈 칸이 거기 서요. 제일 큰 값은 `shot["형체력"].max()` 나 `shot.nlargest(1, "형체력")` 으로 물어요.

</details>
