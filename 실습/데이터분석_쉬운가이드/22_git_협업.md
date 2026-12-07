# 22. 짝과 함께 파일 고치기 (git)

> "따로 고치고, 보여 주고, 합쳐요."

## 오늘의 이야기

지아와 민수는 그림책을 같이 만들어요.
둘이 한 책에 막 쓰다가 글씨가 겹쳤어요.
그래서 각자 종이에 따로 쓰고, 다 되면 책에 옮기기로 했어요.
옮기기 전에는 꼭 짝에게 보여 줘요. "이렇게 써도 돼?"
같은 자리에 다르게 썼으면 둘이 골라요.
git(깃)은 이 일을 도와주는 도구예요.

## 오늘 만나는 말

| 어려운 말 | 쉬운 말 | 이렇게 생각해요 |
|---|---|---|
| 저장소 | 파일과 기록을 담은 곳 | 같이 만드는 그림책 |
| 커밋(commit) | 저장 기록 | "여기까지 했음" 도장 |
| push / pull | 올리기 / 받아 합치기 | 책장에 꽂기 / 꺼내 오기 |
| main(메인) | 모두의 원본 | 진짜 그림책 |
| 브랜치(branch) | 따로 작업하는 줄기 | 내 연습 종이 |
| 풀 리퀘스트(PR) | 합쳐 달라는 부탁 | "봐 주세요" 쪽지 |
| 충돌(conflict) | 같은 곳을 다르게 고침 | 글씨가 겹친 자리 |
| 포크(Fork) | 남의 저장소 복사 | 도서관 책 복사하기 |
| origin(오리진) | GitHub 주소의 별명 | "우리 책장" 이라는 이름표 |
| 규칙(Ruleset) | main 을 지키는 약속 | 책 앞에 선 문지기 |

## 하나씩 알아보기

### 1. 짝을 초대하고 책을 받아요

- **이야기:** 주인 지아가 민수를 초대해요(GitHub 의 Settings → Collaborators). 민수가 초대 메일에서 수락(Accept invitation)을 누르면 이제 같이 쓸 수 있어요. 그다음 책을 통째로 받아요.
- **그림:**

```
 GitHub 의 team  --clone-->  내 컴퓨터의 team
```

- **해 보기:**

```bash
git clone https://github.com/partner-a/team.git   # 저장소를 통째로 받아요
cd team                                           # 그 폴더로 들어가요
```

- **무슨 일이 일어났나요?** `team` 폴더가 생겨요. `partner-a` 에는 주인 아이디를 써요. `#` 뒤는 설명이라 안 쳐요.
- **기억해요:** 처음 받을 때는 `clone`.

### 2. 원본은 두고 내 종이에 써요

- **이야기:** 진짜 그림책(main)에 바로 쓰면 망칠 수 있어요. 내 연습 종이(브랜치)에 따로 쓰면 원본은 안전해요.
- **그림:**

```
 main  o-----o---------o
              \       /
 내 종이       o-----o    (다 되면 합쳐요)
```

- **해 보기:**

```bash
git branch        # 지금 어느 줄기에 있는지 봐요
```

- **무슨 일이 일어났나요?** `* main` 이 나와요. 별표가 "지금 여기" 예요. 브랜치는 파일을 다 베끼지 않고 이름표만 붙이는 거라 가벼워요.
- **기억해요:** 브랜치는 원본을 지키며 따로 작업하는 줄기.

### 3. 내 줄기를 만들고 옮겨 가요

- **이야기:** 새 종이를 꺼내고 그 앞에 앉아요. `-b` 하나면 두 가지를 한 번에 해요.
- **그림:**

```
 checkout -b 이름  -> 만들고 + 옮겨 가요
 checkout 이름     -> 있던 곳으로 옮겨만 가요
```

- **해 보기:**

```bash
git checkout -b partner-b     # 만들고 바로 옮겨 가요
```

- **무슨 일이 일어났나요?** `Switched to a new branch 'partner-b'`. 새 줄기로 옮겨 왔다는 말이에요. Git Bash 는 명령 앞에 `(partner-b)` 처럼 지금 줄기를 보여 줘요.
- **기억해요:** `-b` 는 "새로 만들어서".

### 4. 담고, 도장 찍고, 올려요

- **이야기:** 상자에 담고(add), 도장을 찍고(commit), 책장에 올려요(push). 순서가 중요해요.
- **그림:**

```
 파일 -add-> 상자 -commit-> 도장 쾅 -push-> GitHub
```

- **해 보기:**

```bash
git add partner-b.txt                # 파일을 담아요
git commit -m "자기소개"              # 메모를 붙여 저장해요
git push -u origin partner-b         # 내 줄기를 올려요
```

- **무슨 일이 일어났나요?** `[new branch] partner-b -> partner-b`. 내 줄기가 GitHub 에 생겼어요. main 은 그대로예요. `origin` 은 GitHub 주소의 별명이고, `-u` 는 올린 곳을 기억하라는 말이에요. 다음부터는 `git push` 만 쳐도 돼요.
- **기억해요:** add → commit → push.

### 5. 거절되면 먼저 받아요

- **이야기:** 짝이 먼저 올렸는데 내가 안 받았어요. 그러면 내 것은 거절돼요. 받아서 합친 다음 다시 올려요.
- **그림:**

```
 push -> ! [rejected] (fetch first)
 pull -> 짝의 것을 받아 합쳐요
 push -> 성공!
```

- **해 보기:**

```bash
git config --global pull.rebase false   # 합치는 방법을 정해요 (한 번만)
git pull --no-edit origin main          # 짝의 것을 받아 합쳐요
git push origin main                    # 다시 올려요
```

- **무슨 일이 일어났나요?** `rejected` 는 "안 받은 것이 있어요" 예요. 첫 줄은 짝의 것과 내 것을 어떻게 합칠지 미리 정해 두는 말이에요. 안 정하면 git 이 묻고 멈출 수 있어요. 받기 전에는 또 쳐도 또 거절돼요.
- **기억해요:** 거절되면 pull, 그리고 다시 push.

### 6. 합치기 전에 보여 줘요 (PR)

- **이야기:** 조장에게 "이렇게 썼어요, 봐 주세요" 쪽지를 내요. 짝이 좋다고 하면 GitHub 에서 합쳐요. 그다음 내 컴퓨터로 꼭 받아요.
- **그림:**

```
 base: main  <-  compare: partner-b
 쪽지(PR) -> 짝이 Approve -> Merge -> 내 컴퓨터 pull
```

- **해 보기:**

```bash
git checkout main        # main 으로 가요
git pull origin main     # 합쳐진 것을 받아요
```

- **무슨 일이 일어났나요?** 그림의 화살표는 partner-b 가 main 으로 들어간다는 뜻이에요. 내 쪽지는 내가 승인(Approve)할 수 없어서 짝이 꼭 봐 줘야 해요. 합치기는 GitHub 에서 했어요. 그래서 pull 을 해야 내 컴퓨터에도 들어와요.
- **기억해요:** PR 이 끝나면 main 에서 pull!

### 7. 글씨가 겹치면 골라요 (충돌)

- **이야기:** 같은 자리에 지아는 "강아지", 민수는 "고양이" 라고 썼어요. git 이 "뭘 남길까요?" 하고 물어요. 둘 다 남겨도 돼요.
- **그림:**

```
<<<<<<< HEAD              <- 지워요
저는 강아지를 좋아합니다.    (지금 내 줄기)
=======                   <- 지워요
저는 고양이를 좋아합니다.    (들어오는 줄기)
>>>>>>> cat               <- 지워요
```

- **해 보기:**

```bash
git status                     # 어느 파일이 겹쳤는지 봐요
# 편집기로 my.txt 를 고치고, 표시 세 줄을 지워요
git add my.txt                 # 다 고쳤다고 알려요
git commit -m "충돌 해결"       # 도장을 찍어요
```

- **무슨 일이 일어났나요?** `both modified` 는 "둘 다 고쳤어요" 예요. `=======` 줄까지 세 줄을 다 지워야 끝나요.
- **기억해요:** 고르고, 표시 세 줄 지우고, add, commit.

### 8. 남의 책을 복사해요 (Fork)

- **이야기:** 도서관 책은 못 고쳐요. 통째로 복사해 내 책장에 꽂고 고쳐요. 원본에 넣고 싶으면 PR 을 보내요.
- **그림:**

```
 원본(upstream) --Fork--> 내 복사본(origin) --clone--> 내 컴퓨터
 원본(upstream) <---PR--- 내 복사본(origin) <--push--- 내 컴퓨터
```

- **해 보기:**

```bash
git remote add upstream https://github.com/partner-a/team.git   # 원본에 별명을 붙여요
git fetch upstream                                              # 원본의 새 내용을 받아요
git checkout main                                               # 내 main 으로 가요
git merge upstream/main                                         # 내 것에 합쳐요
git push origin main                                            # 내 복사본에 올려요
```

- **무슨 일이 일어났나요?** 원본의 새 내용이 내 복사본에도 생겼어요. 저절로는 안 따라와요. `git remote -v` 를 치면 origin 과 upstream 주소가 같이 보여요.
- **기억해요:** origin 은 내 복사본, upstream 은 원본.

### 9. 새 그림책을 만들어 올려요

- **이야기:** 이번에는 지아가 새 책을 처음 만들어요. GitHub 에 빈 저장소 `team` 을 만들고, 내 폴더에 첫 파일 `README.md` 를 써요. 그다음 둘을 이어서 올려요.
- **그림:**

```
 내 폴더 -init-> 저장소 -commit-> 첫 도장
 첫 도장 -branch -M main-> 이름 맞추기 -push-> GitHub
```

- **해 보기:**

```bash
git init                         # 이 폴더를 저장소로 만들어요
git add README.md                # 첫 파일을 담아요
git commit -m "first commit"     # 도장을 찍어요
git branch -M main               # 줄기 이름을 main 으로 맞춰요
git remote add origin https://github.com/partner-a/team.git   # GitHub 주소에 별명을 붙여요
git push -u origin main          # 올려요
```

- **무슨 일이 일어났나요?** `[new branch] main -> main`. 첫 책이 올라갔어요. 컴퓨터에 따라 첫 줄기 이름이 `master` 일 수 있어요. GitHub 은 `main` 이라서 이름을 맞춘 거예요.
- **기억해요:** 첫 도장을 찍은 뒤 `git branch -M main`.

### 10. 다 쓴 종이는 치워요

- **이야기:** 다 옮겨 적은 연습 종이가 쌓이면 헷갈려요. 그래서 치워요. 종이는 세 군데에 남아 있어요.
- **그림:**

```
 내 컴퓨터       git branch -d
 GitHub          git push origin -d  (Delete branch 버튼과 같아요)
 옛 기록(메모)   git fetch -p
```

- **해 보기:**

```bash
git checkout main                # 먼저 main 으로 가요
git branch -d partner-b          # 내 컴퓨터에서 치워요
git push origin -d partner-b     # GitHub 에서 치워요
git fetch -p origin              # 옛 기록을 치워요
git branch -a                    # 남은 줄기를 다 봐요
```

- **무슨 일이 일어났나요?** `Deleted branch partner-b` 가 나오면 내 컴퓨터에서 치운 거예요. 셋째 줄에서 `remote ref does not exist` 가 나와도 괜찮아요. GitHub 에서 이미 지웠다는 말이에요.
- **기억해요:** PR 이 합쳐지고 main 에서 pull 한 다음에 치워요.

### 11. 책 앞에 문지기를 세워요 (규칙)

- **이야기:** 누가 실수로 진짜 책에 바로 쓰면 큰일이에요. 그래서 주인이 문지기를 세워요. 문지기는 "짝에게 보여 줬나요?" 하고 물어요. GitHub 의 Settings → Rulesets 에서 만들어요.
- **그림:**

```
 main 에 바로 push   -> 문지기: 안 돼요!
 내 줄기 -> PR -> 짝이 승인 -> 문지기: 들어가세요
```

- **해 보기:**

```bash
git checkout -b my-fix        # 문지기가 있으니 내 줄기에서 고쳐요
git push -u origin my-fix     # 내 줄기를 올리고, 웹에서 PR 을 내요
```

- **무슨 일이 일어났나요?** 내 줄기는 문지기가 막지 않아요. 규칙을 만들 때는 스위치(Enforcement status)를 `Active` 로 켜고, 지킬 곳에 main 을 넣어요. 무료 계정은 공개(public) 저장소에서만 돼요.
- **기억해요:** 문지기를 켜면 main 에는 PR 로만 들어가요.

### 12. 하루 일을 순서대로 해 봐요

- **이야기:** 이제 배운 것을 이어서 해 봐요. 아침에 새 책을 받고, 내 종이에 쓰고, 짝에게 보여 줘요. 인사 파일 `hello.txt` 는 편집기로 미리 만들어 둬요.
- **그림:**

```
 받기(pull) -> 내 줄기 -> 고치기 -> 담고 도장 -> 올리기
                                                  |
 받기(pull) <- GitHub 에서 합치기 <- 짝이 승인 <- PR
```

- **해 보기:**

```bash
git checkout main              # 1. main 으로 가요
git pull origin main           # 2. 새 내용을 받아요
git checkout -b hello          # 3. 내 줄기를 만들어요
git add hello.txt              # 4. 파일을 담아요
git commit -m "인사 파일"       # 5. 도장을 찍어요
git push -u origin hello       # 6. 올리고, 웹에서 PR 을 내요
```

- **무슨 일이 일어났나요?** 1번에서 `Your branch is up to date` 가 나와도 2번을 꼭 해요. 그 말은 "GitHub 과 같다" 가 아니라 "마지막으로 받아 온 것과 같다" 예요. 짝이 그 뒤에 올린 것은 아직 몰라요.
- **기억해요:** 시작할 때 pull, 합친 뒤에도 pull.

## 조심해요

| 이러면 | 이렇게 돼요 | 이렇게 해요 |
|---|---|---|
| 교재 명령을 복사해 붙여요 | 이상한 브랜치가 생겨요 | 직접 쳐요 |
| `>` 로 파일에 써요 | 있던 글이 지워져요 | 덧붙일 땐 `>>` |
| 브랜치 이름을 안 보고 지워요 | 다른 것이 지워질 수 있어요 | 이름을 두 번 봐요 |
| 충돌을 풀다 엉켰어요 | 되돌리고 싶어요 | commit 전에 `git merge --abort` |
| 계정 비밀번호를 넣어요 | GitHub 이 안 받아요 | 브라우저 로그인이나 토큰 |

## 한 장 요약

| 하고 싶은 일 | 이렇게 써요 |
|---|---|
| 저장소 받기 | `git clone 주소` |
| 줄기 만들고 옮기기 | `git checkout -b 이름` |
| 담고 저장하기 | `git add 파일` → `git commit -m "메모"` |
| 내 줄기 올리기 | `git push -u origin 이름` |
| 새 내용 받기 | `git pull origin main` |
| 내 컴퓨터 줄기 지우기 | `git branch -d 이름` |
| GitHub 줄기 지우기 | `git push origin -d 이름` |
| 지운 줄기의 옛 기록 정리 | `git fetch -p origin` |
| 새 저장소 시작하기 | `git init` |
| 이어진 주소 보기 | `git remote -v` |

## 스스로 확인

**1.** O / X : 브랜치에서 고치면 main 이 바로 바뀌어요.

<details><summary>정답</summary>

X. 합치기 전까지 main 은 그대로예요.
</details>

**2.** 새 줄기를 만들고 옮겨 가는 것은? (가) `git checkout 이름` (나) `git checkout -b 이름`

<details><summary>정답</summary>

(나). `-b` 가 "새로 만들어서" 예요.
</details>

**3.** push 가 거절됐어요. 먼저 할 일은? (가) pull (나) 저장소 지우기

<details><summary>정답</summary>

(가). 짝의 것을 받아 합치고 다시 올려요.
</details>

**4.** Fork 에서 origin 은? (가) 원본 (나) 내 복사본

<details><summary>정답</summary>

(나). 원본은 upstream 이에요.
</details>

**5.** O / X : 충돌을 풀 때 `=======` 줄은 남겨도 돼요.

<details><summary>정답</summary>

X. 표시 세 줄을 다 지워요.
</details>
