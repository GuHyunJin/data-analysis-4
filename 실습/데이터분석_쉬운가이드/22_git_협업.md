# 22단원. git 협업 - 짝과 함께 파일 고치기

혼자 쓰던 저장소를 짝과 둘이 써요. 서로 덮어쓰지 않고 고치는 법, 겹쳤을 때 푸는 법을 배워요.

## 시작하기 전에

**이 단원에서 배우는 것**

- [1]~[2] 여럿이 일하는 방법 (명령 없이 읽기만 해요)
- [3]~[8] 짝을 저장소에 초대하고, 같이 올리기
- [9]~[13] Fork 와 브랜치 규칙, 검토 받고 합치기(Pull Request)
- [14]~[16] 둘이 같은 곳을 고쳤을 때(충돌) 풀기, 짝 내보내기
- [17]~[19] 남의 저장소를 복사해서 돕기(Fork), 정리

**먼저 알아 둘 말**

> **새 낱말** 저장소 = 파일과 고친 기록을 함께 담은 폴더예요. GitHub 에 있으면 원격 저장소, 내 컴퓨터에 있으면 로컬 저장소예요.

> **새 낱말** 커밋(commit) = "여기까지 했음" 하고 남기는 저장 기록이에요.

> **새 낱말** push = 내 커밋을 GitHub 에 올리기예요. pull = GitHub 의 새 내용을 받아 합치기예요.

> **새 낱말** main = 저장소의 기본 줄기예요. 모두가 함께 쓰는 원본이에요.

**공부하는 법**

- 윈도우는 **Git Bash**, 맥은 **터미널**에서 명령을 한 줄씩 쳐요. 그리고 아래 화면과 비교해요.
- **웹 화면 단계**는 터미널이 아니라 GitHub 웹에서 누르는 단계예요.
- 줄 끝의 `# ...` 은 설명이라 치지 않아요.
- 커밋 번호(예: `a1b2c3d`), 폴더 경로, 아이디(`partner-a`)는 사람마다 달라요.
- 화면은 git 2.56.1 로 [4] 의 연습 무대에서 받았어요. 진행 상황 줄이 더 나오거나 `hint:` 글이 조금 다를 수 있어요. 아무것도 안 찍는 명령은 화면에 없어요.

> **조심** 맥 터미널(zsh)은 줄 끝의 `#` 설명까지 명령으로 읽어요. 에러가 나거나 이상한 이름의 폴더가 생겨요. 한 줄씩, `#` 앞까지만 붙여 넣으세요.

## 1. 일하는 방법 두 가지: Waterfall 과 Agile

여럿이 물건을 만드는 두 방법이에요. 읽기만 하면 돼요.

> **새 낱말** Waterfall(폭포수) = 순서대로 한 번에 만드는 방법이에요. 타당성 조사 → 요구 분석 → 설계 → 코딩 → 테스트 → 인도 → 유지보수 순서예요. 앞 단계가 끝나야 다음으로 가요. 바로 앞 단계로 돌아가 고치는 일은 있어요.

> **새 낱말** Agile(애자일) = "민첩한"이라는 뜻이에요. 작게 만들어 빨리 보여 주고, 의견을 듣고 고치기를 짧게 반복해요.

Waterfall 은 단순하고, 문서를 남기기 좋고, 진행 상황이 한눈에 보여요. 대신 중간에 바꾸기 어렵고, 끝에야 돌려 보고, 클수록 일정이 밀리기 쉬워요.

> **비유** 자동차를 만든다고 해 봐요. Waterfall 은 바퀴 → 차대 → 차 순서라 마지막 날에야 탈 수 있어요. Agile 은 스케이트보드 → 킥보드 → 자전거 → 오토바이 → 차 순서라 매번 탈 것이 있어요. 그래서 "이게 아닌데"를 일찍 들어요.

> **한 줄 정리** Waterfall 은 순서대로 한 번에, Agile 은 작게 나눠 자주 만들어요.

## 2. Agile 을 하는 법: Scrum 과 Kanban

Agile 을 실제로 하는 대표 방법이에요. 쓰는 말만 익혀 둬요.

**Scrum(스크럼)** 은 짧은 기간을 정해 놓고 반복해서 일해요.

| 말 | 쉬운 뜻 |
|---|---|
| 스프린트(Sprint) | 보통 2~4주짜리 한 바퀴. 시작하면 기간을 안 바꾸고 목표 하나를 끝내요 |
| 제품 백로그 | 해야 할 일 전체 목록 |
| 스프린트 백로그 | 그중 이번 바퀴에 할 일 |
| 스프린트 계획 회의(Sprint Planning) | 이번에 뭘 할지 정하기 |
| 데일리 스크럼(Daily Scrum) | 매일 15분 안팎. 진행 상황과 막힌 곳 나누기 |
| 스프린트 리뷰 | 결과물을 보여 주고 의견 듣기 |
| 회고(Retrospective) | 일한 과정에서 고칠 점 이야기하기 |

**Kanban(칸반)** 은 판을 세 칸으로 나누고 카드를 옮겨요. To Do(할 일) → In Progress(하는 중) → Done(끝)이에요.

흐름이 눈에 보이고, 하는 중인 일의 수를 제한해요. 규칙도 판에 적고, 흐름을 재서 관리해요.

> **한 줄 정리** 둘 다 "작게 나눠 자주 합치기"예요. 그러려면 git 의 브랜치와 Pull Request 가 필요해요.

## 3. 브랜치와 함께 일하는 두 방식

여럿이 동시에 고쳐도 원본이 안 망가지게 하는 것이 브랜치예요.

> **새 낱말** 협업 = 두 명 이상이 한 프로젝트에서 서로 다른 일을 하는 것이에요.

> **새 낱말** 브랜치(branch) = main 에서 갈라져 나온 나만의 작업 줄기예요. 다 하면 main 에 합쳐요. 합치기를 merge 라고 해요.


> **비유** 조별 보고서를 각자 복사본에 고쳐 쓰는 것과 같아요. 원본은 그대로 두고, 다 고치면 옮겨 적어요. 다만 git 은 파일을 통째로 베끼지 않아요. 지금 커밋을 가리키는 이름표만 하나 붙여요.

합칠 때 git 은 양쪽이 바꾼 줄을 보고 알아서 합쳐요. 둘이 **같은 줄이나 바로 붙은 줄**을 다르게 고치면 사람에게 물어봐요. 이게 **충돌(conflict)** 이에요([14]).

| | Collaborator(협력자) | Fork(복제) |
|---|---|---|
| 방법 | 저장소 하나를 같이 써요. 주인이 짝에게 올릴 권한을 줘요 | 남의 저장소를 내 계정에 통째로 복사해 고친 뒤 "합쳐 주세요" 해요 |
| 맞는 규모 | 작은 팀 | 큰 모임(100명이 넘어 브랜치를 감당하기 어려울 때) |

> **한 줄 정리** 브랜치는 원본을 지키면서 따로 작업하는 줄기예요.

## 4. 연습 준비하기

짝과 GitHub 으로 할지, 혼자 할지 먼저 정해요. 등장인물은 둘이에요.

- **A** = 저장소 주인(`partner-a`). `cd ~/pc-a` 로 시작하는 명령을 쳐요.
- **B** = 협력자(`partner-b`). `cd ~/pc-b` 로 시작하는 명령을 쳐요.
- `cd` 가 없으면 바로 앞 명령을 친 사람이 이어서 쳐요.

### 짝과 GitHub 으로 할 때

1. 이 섹션의 명령 상자는 치지 않아요.
2. A 는 자기 컴퓨터에서 `mkdir -p ~/pc-a`, B 는 `mkdir -p ~/pc-b` 를 한 번 쳐요.
3. 주소의 `partner-a`·`partner-b` 자리에는 자기 GitHub 아이디를 넣어요.
4. `# [연습 무대]` 로 시작하는 상자는 모두 건너뛰고, 웹 화면 단계를 해요.

> **조심** 짝과 할 때 `# [연습 무대]` 상자는 치지 마세요. 아래 상자는 git 이 인터넷에 못 나가게 막아요. 뒤의 상자는 검토 없이 main 에 합쳐 올려 버려요.

### 혼자 연습할 때

내 컴퓨터 폴더로 흉내 내요. `github` 폴더가 GitHub, `pc-a`·`pc-b` 폴더가 두 사람의 컴퓨터예요. 인터넷으로는 아무것도 안 나가요.

1. 터미널 창을 **새로** 열어요. 맥은 먼저 `bash` 를 치고 return 을 눌러요.
2. 아래 상자부터 `bash` 명령을 **하나도 빼지 말고 순서대로** 쳐요. `# [연습 무대]` 상자도 쳐요. 그 상자가 웹 화면 단계를 대신해요.
3. 화면은 거의 같아요. 커밋 번호와 경로만 달라요.

> **조심** 첫 명령 `export HOME=...` 은 **이 창에서만** 집 폴더를 빈 임시 폴더로 바꿔요. 진짜 git 설정은 안 바뀌어요. 이 창에서 다른 일은 하지 말고, 끝나면 꼭 닫으세요.

> **조심** 이 방법은 맥의 bash 에서만 끝까지 확인했어요. 윈도우 Git Bash 에서는 확인하지 않았어요. 막히면 짝과 GitHub 으로 하세요. 혼자 하려고 GitHub 계정을 두 개 만들지도 마세요. 약관상 무료 계정은 한 사람에 하나예요.

상자 첫 줄에 "수업에서는 치지 않습니다"라고 적혀 있지만, **혼자 연습할 때는 쳐요.**

```bash
# [연습 무대] 강사 리허설 전용입니다. 수업에서는 치지 않습니다
export HOME="$(mktemp -d)" && cd ~                    # 빈 집에서 시작합니다
export GIT_CONFIG_NOSYSTEM=1 GIT_ALLOW_PROTOCOL=file   # 이 컴퓨터의 시스템 설정을 끄고, 인터넷으로는 못 나가게 막습니다
git config --global user.name "partner-a"
git config --global user.email "partner-a@example.com"
git config --file ~/b.gitconfig user.name "partner-b"
git config --file ~/b.gitconfig user.email "partner-b@example.com"
git config --global includeIf."gitdir:~/pc-b/".path ~/b.gitconfig       # pc-b 폴더 안에서는 B 이름으로 커밋합니다
git config --global url."$HOME/github/".insteadOf "https://github.com/"   # GitHub 주소를 이 컴퓨터의 github 폴더로 돌립니다
mkdir -p github/partner-a pc-a pc-b                    # github = GitHub 대역, pc-a·pc-b = 두 사람의 컴퓨터
git init -q --bare -b main github/partner-a/team.git   # A 가 GitHub 에서 빈 저장소 team 을 만든 것 대신입니다
```

## 5. 같이 쓸 저장소 만들기

A 가 빈 저장소를 만들고 첫 파일을 올려요. 이미 쓰던 저장소가 있으면 건너뛰어요.

**웹 화면 단계 (A)** : GitHub 에서 새 저장소 `team` 을 만들어요. README 없이 **비워 두세요.**

```bash
cd ~/pc-a
mkdir team
cd team
git init
```

**명령 풀이**

- `cd 폴더` 는 "그 폴더로 들어가", `mkdir 이름` 은 "폴더를 만들어"라는 말이에요.
- `git init` 은 "이 폴더를 git 저장소로 만들어"라는 말이에요.

```text
$ git init
hint: Using 'master' as the name for the initial branch. This default branch name
hint: will change to "main" in Git 3.0. To configure the initial branch name
hint: to use in all of your new repositories, which will suppress this warning,
hint: call:
hint:
hint: 	git config --global init.defaultBranch <name>
hint:
hint: Names commonly chosen instead of 'master' are 'main', 'trunk' and
hint: 'development'. The just-created branch can be renamed via this command:
hint:
hint: 	git branch -m <name>
hint:
hint: Disable this message with "git config set advice.defaultBranchName false"
Initialized empty Git repository in ~/pc-a/team/.git/
```

**화면 읽는 법**

- `hint:` 는 에러가 아니라 안내예요.
- "첫 브랜치 이름으로 `master` 를 쓸게"라는 뜻이에요. GitHub 은 `main` 을 쓰니 이름이 달라요. 그래서 곧 `main` 으로 바꿔요.

> **조심** 이 화면은 컴퓨터마다 달라요. 윈도우 기본 설치면 hint 없이 `master` 로 시작해요. 맥(Xcode 도구)은 hint 없이 `main` 으로 시작해요. 혼자 연습할 때는 위와 같아요. 무엇이 나오든 첫 커밋 뒤 `git branch -M main` 을 치면 돼요.

이제 첫 파일을 만들어 올려요.

> **조심** 둘째 줄 `git -c core.autocrlf=true add README.md` 는 혼자 연습용이에요. 짝과 할 때는 `git add README.md` 로 치세요.

```bash
echo "# team" > README.md
git -c core.autocrlf=true add README.md       # [연습 무대] 윈도우 설치 기본값을 흉내 낸 줄. 학생은 git add README.md
git commit -m "first commit"
git branch -M main
git branch
git remote add origin https://github.com/partner-a/team.git
git push -u origin main
```

**명령 풀이**

- `echo "글" > 파일` 은 "이 글을 파일에 써"라는 말이에요.
- `git add` 는 "이 파일을 커밋에 담아", `git commit -m "메모"` 는 "메모를 붙여 저장해"라는 말이에요.
- `git branch -M main` 은 "지금 브랜치 이름을 main 으로 바꿔"라는 말이에요. 이미 main 이면 그대로예요.
- `git remote add origin 주소` 는 "GitHub 주소에 `origin` 이라는 별명을 붙여"라는 말이에요.
- `git push -u origin main` 은 "main 을 올리고, 올린 곳을 기억해"라는 말이에요. 다음부터는 `git push` 만 쳐도 돼요.

```text
$ git -c core.autocrlf=true add README.md
warning: in the working copy of 'README.md', LF will be replaced by CRLF the next time Git touches it
$ git commit -m "first commit"
[master (root-commit) 465dc5b] first commit
 1 file changed, 1 insertion(+)
 create mode 100644 README.md
$ git branch
* main
$ git push -u origin main
To https://github.com/partner-a/team.git
 * [new branch]      main -> main
branch 'main' set up to track 'origin/main'.
```

**화면 읽는 법**

- `warning:` 은 에러가 아니에요. 그대로 진행해요. 윈도우(CRLF)와 맥·리눅스(LF)의 줄 끝 표시가 달라서 바꿔 준다는 말이에요. 윈도우에서는 뒤에서도 또 나올 수 있어요.
- `[master (root-commit) ...]` 를 보면 이때는 아직 master 였어요.
- `* main` 의 `*` 는 "지금 여기 있어요" 표시예요.

> **조심** GitHub 은 git 명령에서 계정 **비밀번호를 받지 않아요.** 윈도우는 브라우저 로그인 창이 떠요. 로그인하면 다음부터 안 물어요. 터미널이 `Password` 를 물으면(맥에서 흔해요) 비밀번호 대신 GitHub 에서 만든 **토큰**(personal access token)을 넣으세요. 혼자 연습할 때는 안 물어봐요.

> **한 줄 정리** 만들고(init), 담고(add), 저장하고(commit), main 으로 이름을 맞춰 올려요(push).

## 6. 짝을 초대하고 저장소 받기 (실습 1)

저장소에 올릴 수 있는 사람은 주인과 주인이 등록한 협력자뿐이에요.

**웹 화면 단계 (A)**

1. Settings → 왼쪽 Access 아래 Collaborators → Add people 을 눌러요.
2. 짝의 GitHub 아이디를 검색해 "Add (아이디) to (저장소)"를 눌러요. 짝에게 초대 메일이 가요.

**웹 화면 단계 (B)** : 초대 메일을 열고 Accept invitation 을 눌러요. 이제 B 도 올릴 수 있어요.

**실습 1** : 옆 사람과 아이디를 나눠 서로 2명씩 협력자로 등록하세요. 초대받은 저장소마다 **다른 이름의 폴더**에 받으세요.

> **새 낱말** clone = GitHub 의 저장소를 내 컴퓨터로 통째로 받는 것이에요.

아래는 B 가 쳐요.

```bash
cd ~/pc-b
git clone https://github.com/partner-a/team.git
cd team
```

```text
$ git clone https://github.com/partner-a/team.git
Cloning into 'team'...
done.
```

`team` 폴더가 생겼어요. 받아 온 곳은 저절로 `origin` 이라는 별명이 돼요.

> **한 줄 정리** 주인이 초대하고, 짝이 수락하고, clone 으로 받아요.

## 7. 둘이 같은 main 에 올리면 거절돼요

짝이 먼저 올렸는데 내가 안 받았다면, 내 push 는 거절돼요. 일부러 겪어 봐요.

먼저 A 가 한 줄을 더해 올려요.

> **조심** `>>` 는 파일 끝에 **덧붙여요.** `>` 하나는 파일을 **새로 써서 있던 내용이 지워져요.**

```bash
cd ~/pc-a/team
echo "회의는 매주 월요일" >> README.md
git add README.md
git commit -m "회의 요일 적기"
git push origin main
```

```text
$ git commit -m "회의 요일 적기"
[main a17b273] 회의 요일 적기
 1 file changed, 1 insertion(+)
$ git push origin main
To https://github.com/partner-a/team.git
   465dc5b..a17b273  main -> main
```

이제 B 가 A 의 것을 안 받은 채 올려 봐요. 거절되는 게 맞아요.

```bash
cd ~/pc-b/team
echo "할 일: 센서 데이터 모으기" > todo.txt
git add todo.txt
git commit -m "할 일 파일 추가"
git push origin main            # 거절됩니다 (실패 예시)
```

```text
$ git commit -m "할 일 파일 추가"
[main 34ee2e1] 할 일 파일 추가
 1 file changed, 1 insertion(+)
 create mode 100644 todo.txt
$ git push origin main
To https://github.com/partner-a/team.git
 ! [rejected]        main -> main (fetch first)
error: failed to push some refs to 'https://github.com/partner-a/team.git'
hint: Updates were rejected because the remote contains work that you do not
hint: have locally. This is usually caused by another repository pushing to
hint: the same ref. If you want to integrate the remote changes, use
hint: 'git pull' before pushing again.
hint: See the 'Note about fast-forwards' in 'git push --help' for details.
```

**화면 읽는 법**

- `! [rejected] ... (fetch first)` 는 "네가 아직 안 받은 커밋이 있어. 먼저 받아 와"라는 말이에요.

시키는 대로 pull 하고 다시 올려요.

```bash
git pull origin main            # 합치는 방식을 안 정했으면 여기서 멈춥니다 (실패 예시)
git config --global pull.rebase false     # 받아 온 것과 내 것을 merge 로 합치라고 한 번 정해 둡니다
git pull --no-edit origin main
git push origin main
```

```text
$ git pull origin main
From https://github.com/partner-a/team
 * branch            main       -> FETCH_HEAD
   465dc5b..a17b273  main       -> origin/main
hint: You have divergent branches and need to specify how to reconcile them.
hint: You can do so by running one of the following commands sometime before
hint: your next pull:
hint:
hint:   git config pull.rebase false  # merge
hint:   git config pull.rebase true   # rebase
hint:   git config pull.ff only       # fast-forward only
hint:
hint: You can replace "git config" with "git config --global" to set a default
hint: preference for all repositories. You can also pass --rebase, --no-rebase,
hint: or --ff-only on the command line to override the configured default per
hint: invocation.
fatal: Need to specify how to reconcile divergent branches.
$ git pull --no-edit origin main
From https://github.com/partner-a/team
 * branch            main       -> FETCH_HEAD
Merge made by the 'ort' strategy.
 README.md | 1 +
 1 file changed, 1 insertion(+)
$ git push origin main
To https://github.com/partner-a/team.git
   a17b273..e314a22  main -> main
```

**화면 읽는 법**

- 첫 pull 의 `fatal` 은 "두 갈래를 어떻게 합칠까?" 하고 묻느라 멈춘 거예요. 내 커밋은 그대로 있어요.
- `git config --global pull.rebase false` 는 "merge 로 합쳐"라고 정해 두는 말이에요. 한 번만 하면 돼요.
- `Merge made by the 'ort' strategy.` 는 잘 합쳤다는 뜻이에요. `ort` 는 합치는 방법 이름이에요.
- `--no-edit` 는 합친 커밋의 메시지를 기본 글로 쓰라는 말이에요.

> **조심** 윈도우 Git 은 이 설정이 이미 들어 있어요. 그래서 짝과 할 때는 `fatal` 없이 바로 합치고 낯선 편집 창(Vim)이 열려요. `Esc` 를 누르고 `:wq` 를 친 뒤 Enter 를 누르면 닫혀요. 그다음 pull 은 `Already up to date.` 라고 나와요.

> **한 줄 정리** commit 전에 pull 하는 습관을 들여요. 그래도 거절되면 pull 하고 다시 push 해요.

## 8. 내 이름 브랜치로 올리기 (실습 1)

이번에는 main 이 아니라 내 브랜치에 올려요. B 가 이어서 쳐요.

**실습 1 (이어서)** : 본인 이름으로 브랜치를 만들고, 자기소개 파일을 써서 그 브랜치를 올리세요.

```bash
git checkout -b partner-b
echo "안녕하세요. 저는 partner-b 입니다." > partner-b.txt
git add partner-b.txt
git commit -m "partner-b 자기소개"
git push -u origin partner-b
```

**명령 풀이**

- `git checkout -b 이름` 은 "브랜치를 만들고 바로 옮겨 가"라는 말이에요. `git switch -c 이름` 도 같아요.
- `git push -u origin partner-b` 는 main 이 아니라 **내 브랜치**를 올려요.

```text
$ git checkout -b partner-b
Switched to a new branch 'partner-b'
$ git commit -m "partner-b 자기소개"
[partner-b de765c5] partner-b 자기소개
 1 file changed, 1 insertion(+)
 create mode 100644 partner-b.txt
$ git push -u origin partner-b
To https://github.com/partner-a/team.git
 * [new branch]      partner-b -> partner-b
branch 'partner-b' set up to track 'origin/partner-b'.
```

Git Bash 는 명령줄 앞에 `(partner-b)` 처럼 지금 브랜치를 보여 줘요. 맥 터미널은 안 보여 주니 `git branch` 로 확인해요.

> **조심** 브랜치와 파일 이름은 **영어**로 지으면 덜 막혀요. 한글 파일 이름은 화면에 숫자로 나오기도 해요([17]).

> **조심** VS Code 터미널이 윈도우 PowerShell(5.1)이면 `>`·`>>` 로 쓴 한글이 깨질 수 있어요. 파일은 VS Code 편집기에서 만들면 안전해요.

> **한 줄 정리** 내 브랜치에 올리고, main 에는 Pull Request 로 합쳐요([11]).

## 9. Fork 가 뭐예요

협력자가 아니어도 남의 저장소를 돕는 방법이에요.

> **새 낱말** Fork(포크) = 남의 원격 저장소를 **내 계정에 통째로 복사**하는 것이에요. 커밋 기록까지 복사돼요. 공개(public) 저장소는 누구나 할 수 있어요.

> **비유** 도서관 책을 통째로 복사해 내 책장에 꽂는 거예요. 복사본에 밑줄을 그어도 도서관 책은 그대로예요. 다만 Fork 는 원본의 새 내용을 받아 올 수 있어요. 저절로는 안 되고 동기화(Sync)를 해야 해요([18]).


| 이름 | 무엇 | 어디 |
|---|---|---|
| upstream | 원본 저장소 | 남의 GitHub (예: partner-a/team) |
| origin | 내 복사본 | 내 GitHub (예: partner-b/team) |
| 로컬 | 복사본을 clone 한 것 | 내 컴퓨터 |

고친 것을 원본에 넣고 싶으면 Pull Request 를 보내요. 원본 주인이 받아 주면 들어가요.

> **조심** 교재 몇 곳은 원본을 "origin"이라고 불러요. git 에서 origin 은 "내가 clone 해 온 곳"이에요. Fork 에서는 **내 복사본이 origin** 이에요.

> **한 줄 정리** upstream 은 원본, origin 은 내 복사본이에요.

## 10. main 을 지키는 규칙 만들기 (Ruleset)

아무나 main 에 바로 합치면 코드가 깨질 수 있어요. 검토를 거쳐야 합쳐지게 규칙을 만들어요.

**웹 화면 단계 (A)** : Settings → 왼쪽 Rulesets(화면에 따라 Rules) → Rulesets → New ruleset → New branch ruleset

| 칸 | 쉬운 뜻 |
|---|---|
| Ruleset Name | 규칙 이름 |
| Enforcement status | 규칙 스위치. **Active** 로 켜요 |
| Bypass list | 규칙에서 빼 줄 팀·권한·앱 |
| Target branches | 규칙을 걸 브랜치. main(기본 브랜치)을 넣어요. 비우면 아무 데도 안 걸려요 |
| Require a pull request before merging | 합치기 전에 Pull Request 를 꼭 거쳐요 |
| Required approvals | 몇 명이 승인해야 하나 (교재는 1) |
| Dismiss stale pull request approvals when new commits are pushed | 승인 뒤 코드가 바뀌면 다시 승인받아요 |
| Require review from Code Owners | 코드 소유자의 승인이 있어야 해요 |
| Require approval of the most recent reviewable push | 마지막으로 올린 사람 말고 다른 사람이 승인해야 해요 |
| Require conversation resolution before merging | 리뷰 대화가 모두 해결돼야 해요 |

> **조심** Enforcement status 가 Disabled 면 규칙이 안 걸려요. 무료 계정은 **공개(public) 저장소에서만** 규칙이 걸려요.

> **조심** 규칙을 켜면 [7] 처럼 main 에 바로 push 하는 것이 막혀요. 그래서 [7] 을 먼저 해야 해요.

> **한 줄 정리** 규칙은 main 의 문지기예요. Active 로 켜고 main 을 대상으로 정해요.

## 11. 합치기 전에 검토 받기 (Pull Request)

내 브랜치를 main 에 합쳐 달라고 부탁해요. 짝이 살펴보고 합쳐요.

> **새 낱말** Pull Request(PR) = "이렇게 고쳤어요. 합쳐도 될까요?" 하는 요청이에요. 내 브랜치를 main 에 합칠 때도, Fork 에서 원본에 합칠 때도 써요.

> **비유** 조장에게 내미는 "봐 주세요" 쪽지예요. 다만 PR 은 낸 뒤에도 그 브랜치에 push 하면 내용이 바뀌어요. 그래서 "승인 뒤 바뀌면 승인 취소" 규칙이 있어요([10]).

**웹 화면 단계 (B, 부탁하는 사람)**

1. 저장소 위쪽의 **Compare & pull request** 를 눌러요. 안 보이면 Pull requests 탭 → New pull request 예요.
2. **base: main ← compare: partner-b** 인지 봐요. 오른쪽이 왼쪽으로 들어간다는 뜻이에요.
3. `Able to merge` 면 좋아요. `Can't automatically merge` 면 충돌부터 풀어요([15]).
4. 제목과 설명을 쓰고, 오른쪽 Reviewers 에 짝을 넣어요. Assignees(담당자)·Labels(분류 딱지)는 안 넣어도 돼요.
5. **Create pull request** 를 눌러요. 옆 화살표의 **Draft pull request** 는 "아직 작업 중"이라 그 상태로는 합칠 수 없어요.

**웹 화면 단계 (A, 검토하는 사람)**

1. PR 의 Files changed 탭 → Review changes 를 눌러요.
2. Comment(의견만), Approve(승인), Request changes(고쳐 달라) 중 하나를 고르고 Submit review 를 눌러요.
3. 승인되면 **Merge pull request → Confirm merge** 를 눌러요. 다 쓴 브랜치는 **Delete branch** 로 지워요.

> **조심** 자기 PR 은 자기가 승인할 수 없어요. 승인 1명 규칙이면 짝이 꼭 승인해 줘야 해요.

> **조심** 아래 상자는 **혼자 연습할 때만** 쳐요. 검토 없이 합치고 올리고 브랜치까지 지우는 명령이에요. 위 웹 화면 단계를 대신해요.

```bash
# [연습 무대] A 가 웹에서 Merge pull request → Confirm merge → Delete branch 를 누른 것 대신입니다
cd ~/pc-a/team
git pull -q --no-edit origin main
git fetch -q origin
git merge -q --no-ff origin/partner-b -m "Merge pull request #1 from partner-a/partner-b"
git push -q origin main
git push -q origin -d partner-b
```

> **한 줄 정리** PR 을 내고, 짝이 승인하고, 합쳐요. 화살표 방향(base ← compare)을 꼭 봐요.

## 12. 합친 뒤 내 컴퓨터 정리하기

PR 은 GitHub 에서 합쳤어요. **내 컴퓨터의 main 에는 아직 없어요.** 그래서 pull 로 받아야 해요. 교재도 "매.우.중.요"라고 해요. 팀원이 여럿이면 다 합친 뒤 모두 pull 해요.

아래는 B 가 쳐요.

```bash
cd ~/pc-b/team
git checkout main
git pull origin main
git branch -a
```

- `git checkout main` 은 "main 으로 옮겨 가"라는 말이에요.
- `git branch -a` 는 "내 브랜치와 원격 브랜치 기록을 다 보여 줘"라는 말이에요.

```text
$ git checkout main
Switched to branch 'main'
Your branch is up to date with 'origin/main'.
$ git pull origin main
From https://github.com/partner-a/team
 * branch            main       -> FETCH_HEAD
   e314a22..126d3c5  main       -> origin/main
Updating e314a22..126d3c5
Fast-forward
 partner-b.txt | 1 +
 1 file changed, 1 insertion(+)
 create mode 100644 partner-b.txt
$ git branch -a
* main
  partner-b
  remotes/origin/HEAD -> origin/main
  remotes/origin/main
  remotes/origin/partner-b
```

**화면 읽는 법**

- pull 을 하니 `partner-b.txt` 가 들어왔어요.
- `remotes/origin/partner-b` 는 GitHub 에서 이미 지운 브랜치예요. 내 컴퓨터에 **옛 기록**만 남았어요.

> **조심** `Your branch is up to date` 는 "GitHub 과 같다"가 아니에요. "**마지막으로 받아 온 기록**과 같다"예요. 믿지 말고 pull 하세요.

이제 다 쓴 브랜치를 지워요.

> **조심** 지우는 명령이니 **브랜치 이름을 한 번 더 확인**하고 치세요. 앞의 세 명령은 교재에서 복사하지 말고 직접 치세요. 복사하면 엉뚱한 일이 생겨요([13]).

```bash
git branch -d partner-b
git push origin -d partner-b    # GitHub 에서 이미 지워서 에러 (실패 예시)
git fetch -p origin
git branch -a
```

**명령 풀이**

- `git branch -d 이름` 은 **내 컴퓨터**의 브랜치를 지워요.
- `git push origin -d 이름` 은 **GitHub** 의 브랜치를 지워요.
- `git fetch -p origin` 은 GitHub 에서 사라진 브랜치의 **옛 기록**을 정리해요. `-p` 는 가지치기(prune)예요.

```text
$ git branch -d partner-b
Deleted branch partner-b (was de765c5).
$ git push origin -d partner-b
error: unable to delete 'partner-b': remote ref does not exist
error: failed to push some refs to 'https://github.com/partner-a/team.git'
$ git fetch -p origin
From https://github.com/partner-a/team
 - [deleted]         (none)     -> origin/partner-b
$ git branch -a
* main
  remotes/origin/HEAD -> origin/main
  remotes/origin/main
```

**화면 읽는 법**

- `remote ref does not exist` 는 "그런 브랜치 없어"예요. 이미 Delete branch 로 지웠으니 에러가 나는 게 맞아요.

> **한 줄 정리** PR 이 끝나면 main 으로 가서 pull, 그리고 다 쓴 브랜치를 지워요.

## 13. 교재 글자를 복사해 붙이면 안 돼요

교재의 브랜치 정리 명령 세 줄은 하이픈(`-`) 자리에 **조금 더 긴 줄표**가 인쇄돼 있어요. 눈으로는 거의 똑같아요. 하지만 git 은 이걸 옵션이 아니라 **이름**으로 읽어요.

세 줄은 `git branch -d`, `git push origin -d`, `git fetch -p origin` 이에요.

아래는 복사한 **틀린 예**예요. 쳐도 에러만 나고 바뀌는 건 없어요.

```bash
git fetch –p origin             # 교재 글자 그대로입니다 (실패 예시)
```

```text
$ git fetch –p origin
fatal: '–p' does not appear to be a git repository
fatal: Could not read from remote repository.

Please make sure you have the correct access rights
and the repository exists.
```

> **조심** 나머지 둘은 **에러 없이 엉뚱한 일을 해요.** branch 명령은 지우는 대신 "줄표+d"라는 이상한 **새 브랜치를 만들어요.** push 명령은 그 이상한 브랜치를 GitHub 에 올리고, 지운 **partner-b 를 되살려요.**

> **한 줄 정리** 명령은 직접 쳐요. 하이픈은 키보드 숫자 0 오른쪽 키예요.

## 14. 일부러 충돌 만들기

두 브랜치에서 같은 파일의 같은 자리를 다르게 고쳐 볼게요. A 혼자 해요.

1. main 에서 dog, cat 브랜치를 만들어요.
2. dog 에서 `my.txt` 를 고쳐 main 에 합쳐요(교재는 PR 로 해요).
3. cat 에서 `my.txt` 의 같은 자리를 다르게 고쳐요.
4. cat 을 main 에 합치려 하면 충돌이 나요.

> **조심** [10] 의 규칙을 켰다면 `git push origin main` 이 막혀요. 그때는 PR 로 합치고(승인은 짝이), 충돌은 웹에서 풀어요([15] 끝).

먼저 main 에 `my.txt` 를 만들어요. 네 줄이에요(인사, 빈 줄, 소개, 빈 줄). VS Code 로 만들어도 돼요.

```bash
cd ~/pc-a/team
git pull origin main
printf '안녕하세요.\n\n저는 git을 학습중에 있습니다.\n\n' > my.txt
git add my.txt
git commit -m "my.txt 추가"
git push origin main
git branch dog
git branch cat
```

- `printf '글\n' > my.txt` 는 글을 파일에 써요. `\n` 은 줄 바꿈이에요.
- `git branch dog` 는 브랜치를 만들기만 해요. 옮겨 가지는 않아요.

```text
$ git pull origin main
From https://github.com/partner-a/team
 * branch            main       -> FETCH_HEAD
Already up to date.
$ git commit -m "my.txt 추가"
[main 3f6ca0a] my.txt 추가
 1 file changed, 4 insertions(+)
 create mode 100644 my.txt
$ git push origin main
To https://github.com/partner-a/team.git
   126d3c5..3f6ca0a  main -> main
```

dog 로 가서 강아지 줄을 쓰고, main 에 합쳐요. 뒤의 다섯 줄이 웹의 PR·합치기·지우기를 대신해요.

```bash
git checkout dog
echo "저는 강아지를 좋아합니다." >> my.txt
git add my.txt
git commit -m "dog: 강아지 한 줄"
git push -u origin dog
git checkout main
git merge dog
git push origin main
git branch -d dog
git push origin -d dog
```

```text
$ git checkout dog
Switched to branch 'dog'
$ git commit -m "dog: 강아지 한 줄"
[dog 9ee20cc] dog: 강아지 한 줄
 1 file changed, 1 insertion(+)
$ git push -u origin dog
To https://github.com/partner-a/team.git
 * [new branch]      dog -> dog
branch 'dog' set up to track 'origin/dog'.
$ git checkout main
Switched to branch 'main'
Your branch is up to date with 'origin/main'.
$ git merge dog
Updating 3f6ca0a..9ee20cc
Fast-forward
 my.txt | 1 +
 1 file changed, 1 insertion(+)
$ git push origin main
To https://github.com/partner-a/team.git
   3f6ca0a..9ee20cc  main -> main
$ git branch -d dog
Deleted branch dog (was 9ee20cc).
$ git push origin -d dog
To https://github.com/partner-a/team.git
 - [deleted]         dog
```

**화면 읽는 법**

- `Fast-forward` 는 "앞으로 감기"예요. main 이 그동안 안 바뀌어서 그냥 따라가기만 했어요. 충돌이 날 수 없어요.
- 이번에는 GitHub 에 dog 가 있어서 `git push origin -d dog` 가 잘 지웠어요([12] 와 달라요).

이제 cat 으로 가요. cat 은 dog 를 합치기 **전에** 만들어서 강아지 줄이 없어요.

```bash
git checkout cat
cat my.txt
echo "저는 고양이를 좋아합니다." >> my.txt
git add my.txt
git commit -m "cat: 고양이 한 줄"
git push -u origin cat
```

- `git checkout cat` 은 cat **브랜치로 옮기기**예요. `cat my.txt` 는 **파일 내용 보기**예요. 이름만 같아요.

```text
$ git checkout cat
Switched to branch 'cat'
$ cat my.txt
안녕하세요.

저는 git을 학습중에 있습니다.
$ git commit -m "cat: 고양이 한 줄"
[cat 4a02bc9] cat: 고양이 한 줄
 1 file changed, 1 insertion(+)
$ git push -u origin cat
To https://github.com/partner-a/team.git
 * [new branch]      cat -> cat
branch 'cat' set up to track 'origin/cat'.
```

**웹 화면 단계** : PR(cat → main)을 만들면 `Can't automatically merge` 가 떠요. 내 컴퓨터에서 같은 합치기를 해 봐요.

```bash
git checkout main
git merge cat                   # 충돌로 멈춥니다 (실패 예시)
git status
cat my.txt
```

```text
$ git checkout main
Switched to branch 'main'
Your branch is up to date with 'origin/main'.
$ git merge cat
Auto-merging my.txt
CONFLICT (content): Merge conflict in my.txt
Automatic merge failed; fix conflicts and then commit the result.
$ git status
On branch main
Your branch is up to date with 'origin/main'.

You have unmerged paths.
  (fix conflicts and run "git commit")
  (use "git merge --abort" to abort the merge)

Unmerged paths:
  (use "git add <file>..." to mark resolution)
	both modified:   my.txt

no changes added to commit (use "git add" and/or "git commit -a")
$ cat my.txt
안녕하세요.

저는 git을 학습중에 있습니다.

<<<<<<< HEAD
저는 강아지를 좋아합니다.
=======
저는 고양이를 좋아합니다.
>>>>>>> cat
```

> **한 줄 정리** 두 브랜치가 같은 자리를 다르게 고치면 충돌이 나요.

## 15. 충돌 읽고 풀기

충돌은 고장이 아니라 질문이에요. "둘 중 뭘 남길까요?" 하고 git 이 묻는 거예요.

git 은 파일 안에 **표시 줄 세 개**를 끼워 넣어요.

| 표시 | 뜻 |
|---|---|
| `<<<<<<< HEAD` | 여기부터 **지금 있는 브랜치**(main)의 내용 |
| `=======` | 가운데 경계선 |
| `>>>>>>> cat` | 여기까지 **들어오는 브랜치**(cat)의 내용 |

> **조심** 교재는 기호를 다섯 개로 적었지만 실제로는 **일곱 개**예요.

> **조심** GitHub 웹에서는 cat 이 위, main 이 아래예요. 웹은 cat 위에서 main 을 끌어오기 때문이에요. "**위 = 지금 있는 브랜치, 아래 = 들어오는 브랜치**"로 읽으면 늘 맞아요.

**푸는 법 세 단계**

1. 남길 내용을 정해 파일을 고쳐요.
2. 표시 줄 세 개를 지워요.
3. `git add` 하고 commit 해요.

VS Code 로 열면 버튼이 떠요. Accept Current Change(지금 것만), Accept Incoming Change(들어오는 것만), **Accept Both Changes(둘 다)**, Compare Changes(비교)예요.

우리는 **둘 다 남겨요.** 아래 `printf` 줄은 그 결과를 한 번에 쓴 거예요.

> **조심** `printf ... > my.txt` 는 파일을 통째로 새로 써요. 이 연습 파일에만 쓰세요. 진짜 작업에서는 편집기로 고치세요.

```bash
printf '안녕하세요.\n\n저는 git을 학습중에 있습니다.\n\n저는 고양이를 좋아합니다.\n저는 강아지를 좋아합니다.\n' > my.txt
git add my.txt
git commit -m "dog 와 cat 충돌 해결: 둘 다 남김"
git push origin main
git branch -d cat
git push origin -d cat
git log --oneline --graph -4
```

```text
$ git commit -m "dog 와 cat 충돌 해결: 둘 다 남김"
[main 4f8b5a1] dog 와 cat 충돌 해결: 둘 다 남김
$ git push origin main
To https://github.com/partner-a/team.git
   9ee20cc..4f8b5a1  main -> main
$ git branch -d cat
Deleted branch cat (was 4a02bc9).
$ git push origin -d cat
To https://github.com/partner-a/team.git
 - [deleted]         cat
$ git log --oneline --graph -4
*   4f8b5a1 (HEAD -> main, origin/main, origin/HEAD) dog 와 cat 충돌 해결: 둘 다 남김
|\  
| * 4a02bc9 cat: 고양이 한 줄
* | 9ee20cc dog: 강아지 한 줄
|/  
* 3f6ca0a my.txt 추가
```

**화면 읽는 법**

- `git log --oneline --graph` 는 커밋을 갈래 그림으로 보여 줘요. 두 갈래가 맨 위에서 다시 만났어요.
- 다 쓴 cat 은 지웠어요. 웹에서 PR 로 합쳤다면 Delete branch 를 누르고, 내 컴퓨터는 [12] 처럼 정리해요.

> **조심** 처음으로 되돌리고 싶으면 **commit 하기 전에** `git merge --abort` 를 쳐요.

**웹에서 풀 때** (웹 화면 단계)

1. PR 아래 **Resolve conflicts** 를 눌러요.
2. 표시를 지우고 내용을 고쳐요.
3. **Mark as resolved** → **Commit merge** 를 눌러요. 그다음은 보통의 Merge pull request 와 같아요.

- 웹에서는 줄이 겹친 **간단한 충돌만** 풀 수 있어요. 나머지는 내 컴퓨터에서 풀어요.
- 웹에서 풀면 해결 커밋이 **compare 브랜치(cat)** 에 들어가요. 그 브랜치가 규칙으로 보호돼 있으면 새 브랜치를 만들라고 해요.

> **한 줄 정리** 남길 것을 고르고, 표시 세 줄을 지우고, add 와 commit 을 해요.

## 16. 협력자 빼기

어디서 빼는지만 봐 둬요.

**웹 화면 단계 (A)** : Settings → Collaborators → 뺄 사람 줄의 오른쪽 버튼을 눌러요.

> **한 줄 정리** 초대한 곳(Collaborators)에서 빼기도 해요.

## 17. Fork 해서 PR 보내기

원본을 내 계정에 복사하고, 고쳐서, 원본에 합쳐 달라고 해요.

**웹 화면 단계 (B)**

1. 원본(partner-a/team) 오른쪽 위 **Fork** 를 눌러요. Owner(내 계정)와 Repository name 을 확인해요.
2. "Copy the main branch only"를 켜면 main 만 복사해요. **Create fork** 를 눌러요. 이름 아래에 "forked from partner-a/team"이 보이면 성공이에요.
3. 원본 주인은 Insights → Forks 에서 누가 복사했는지 볼 수 있어요.

**혼자 연습할 때만** 아래 상자를 쳐요. 위 단계를 대신해요.

```bash
# [연습 무대] B 가 웹에서 Fork 를 누른 것 대신입니다(main 만 복사)
mkdir -p ~/github/partner-b
git clone -q --bare --single-branch -b main https://github.com/partner-a/team.git ~/github/partner-b/team.git
```

이제 B 가 **내 복사본**을 받아요. 주소에 원본 주인이 아니라 **내 아이디**를 써요. 교재 실습은 "본인이름.txt"를 만들지만 여기서는 `인사.txt` 를 만들어요.

```bash
cd ~/pc-b
git clone https://github.com/partner-b/team.git       # 같은 이름 폴더가 이미 있어 거절됩니다 (실패 예시)
git clone https://github.com/partner-b/team.git my-fork
cd my-fork
git remote -v
echo "포크에서 보내는 인사" > 인사.txt
git status --short
git config --global core.quotepath false
git status --short
git add 인사.txt
git commit -m "fork: 인사 파일 추가"
git push origin main
```

```text
$ git clone https://github.com/partner-b/team.git
fatal: destination path 'team' already exists and is not an empty directory.
$ git clone https://github.com/partner-b/team.git my-fork
Cloning into 'my-fork'...
done.
$ git remote -v
origin	https://github.com/partner-b/team.git (fetch)
origin	https://github.com/partner-b/team.git (push)
$ git status --short
?? "\354\235\270\354\202\254.txt"
$ git status --short
?? 인사.txt
$ git commit -m "fork: 인사 파일 추가"
[main 69c79e3] fork: 인사 파일 추가
 1 file changed, 1 insertion(+)
 create mode 100644 인사.txt
$ git push origin main
To https://github.com/partner-b/team.git
   4f8b5a1..69c79e3  main -> main
```

**화면 읽는 법**

- 첫 clone 은 거절됐어요. `team` 폴더가 이미 있어서예요. 주소 뒤에 새 폴더 이름(`my-fork`)을 붙이면 돼요.
- `git remote -v` 는 "이 폴더는 어디와 이어져 있니?"예요. origin 이 내 복사본(partner-b/team)이에요.
- `??` 는 git 이 아직 모르는 새 파일이에요.
- `"\354\235\270..."` 은 깨진 게 아니라 한글을 번호로 보여 준 거예요. `git config --global core.quotepath false` 를 한 번 치면 한글로 보여요.

**웹 화면 단계 (B → A)**

1. B 는 내 복사본 화면에서 **Contribute → Open pull request** 를 눌러요.
2. base repository `partner-a/team` 의 `main` ← head repository `partner-b/team` 의 `main` 인지 보고 Create pull request 를 눌러요.
3. A 는 **원본 저장소의 Pull requests 탭**에서 검토하고 합쳐요. 승인 규칙이 있으면 승인 전까지 `Review required`, `Merging is blocked` 가 떠요.

> **조심** 아래 상자는 **혼자 연습할 때만** 쳐요. 검토 없이 원본 main 에 합쳐 올려요. 위 웹 화면 단계를 대신해요.

```bash
# [연습 무대] A 가 원본 저장소에서 B 의 PR 을 merge 한 것 대신입니다
cd ~/pc-a/team
git fetch -q https://github.com/partner-b/team.git main
git merge -q --no-ff FETCH_HEAD -m "Merge pull request #2 from partner-b/main"
git push -q origin main
```

> **한 줄 정리** Fork → clone → 고쳐서 push → PR 순서예요.

## 18. 내 복사본을 최신으로 맞추기 (Sync fork)

PR 이 합쳐지면 원본에 새 커밋이 생겨요. 내 복사본에는 없어요. 저절로 따라가지 않으니 직접 맞춰요.

**웹 화면 단계 (B)** : 내 복사본 화면 → **Sync fork** → **Update branch**. 그다음 내 컴퓨터에서 `git pull origin main` 을 쳐요.

명령으로 하면 이래요.

```bash
cd ~/pc-b/my-fork
git remote add upstream https://github.com/partner-a/team.git
git remote -v
git fetch upstream
git checkout main
git merge upstream/main
git push origin main
```

**명령 풀이**

- `git remote add upstream 주소` 는 "원본 주소에 `upstream` 이라는 별명을 붙여"라는 말이에요. 한 번만 하면 돼요.
- `git fetch upstream` 은 원본의 새 내용을 받아 와요.
- `git merge upstream/main` 은 내 main 에 합쳐요.
- `git push origin main` 은 내 복사본(GitHub)에 올려요.

```text
$ git remote -v
origin	https://github.com/partner-b/team.git (fetch)
origin	https://github.com/partner-b/team.git (push)
upstream	https://github.com/partner-a/team.git (fetch)
upstream	https://github.com/partner-a/team.git (push)
$ git fetch upstream
From https://github.com/partner-a/team
 * [new branch]      main       -> upstream/main
$ git checkout main
Already on 'main'
Your branch is up to date with 'origin/main'.
$ git merge upstream/main
Updating 69c79e3..683d865
Fast-forward
$ git push origin main
To https://github.com/partner-b/team.git
   69c79e3..683d865  main -> main
```

Sync fork 버튼을 누른 것과 같아요. Fork 의 PR 에서 충돌이 나도 [15] 처럼 풀면 돼요.

> **한 줄 정리** 원본에서 받고(fetch), 합치고(merge), 내 복사본에 올려요(push).

## 19. 정리와 점검표

| 하고 싶은 일 | 명령 |
|---|---|
| 저장소 받기 | `git clone 주소` (같은 이름 폴더가 있으면 `git clone 주소 새이름`) |
| 브랜치 만들고 옮겨 가기 | `git checkout -b 이름` |
| 브랜치 옮겨 가기 | `git checkout 이름` |
| 내 브랜치 올리기 | `git push -u origin 이름` |
| GitHub 의 새 내용 받기 | `git pull origin main` (commit 전에) |
| 내 컴퓨터의 브랜치 지우기 | `git branch -d 이름` |
| GitHub 의 브랜치 지우기 | `git push origin -d 이름` |
| 옛 기록 정리 | `git fetch -p origin` |
| 원본(upstream) 따라잡기 | `git fetch upstream` → `git merge upstream/main` → `git push origin main` |

**점검표** : 하나씩 확인해 보세요.

- [ ] `git branch` 로 지금 브랜치를 확인했다. master 면 `git branch -M main` 을 쳤다.
- [ ] commit 전에 `git pull origin main` 을 했다. push 가 거절되면 pull 하고 다시 push 했다.
- [ ] PR 의 base ← compare 방향을 보고 짝에게 승인받았다. 끝나고 내 컴퓨터 main 에서 pull 했다.
- [ ] 충돌 표시 세 줄(`<<<<<<<` · `=======` · `>>>>>>>`)을 다 지우고 add·commit 했다.
- [ ] 명령은 교재에서 복사하지 않고 직접 쳤다.
- [ ] Fork 에서 origin 은 내 복사본, upstream 은 원본인 것을 안다.

> **한 줄 정리** 받고(pull), 고치고(commit), 올리고(push), 검토 받아 합쳐요(PR).

## 확인 문제 5개

### 문제 1. (쉬움) 브랜치를 쓰는 까닭은 무엇일까요?

- ① 인터넷을 더 빠르게 쓰려고
- ② 원본(main)은 그대로 두고 따로 작업하려고
- ③ 파일 크기를 줄이려고
- ④ 짝의 컴퓨터를 대신 쓰려고

<details><summary>정답 보기</summary>


**정답** ② 원본(main)은 그대로 두고 따로 작업하려고

**왜냐하면** 브랜치는 main 에서 갈라져 나온 나만의 작업 줄기예요. 다 되면 main 에 합쳐요. ③은 아니에요. 브랜치는 이름표일 뿐 파일을 줄이지 않아요. 다시 볼 곳: 3번 섹션


</details>

### 문제 2. (쉬움) `partner-b` 브랜치를 **만들고 바로 옮겨 가려고** 해요. 빈칸에 들어갈 옵션은 무엇일까요?

```bash
git checkout ____ partner-b
```

<details><summary>정답 보기</summary>


**정답** `-b`

**왜냐하면** `git checkout -b 이름` 은 "만들고 옮겨 가"라는 말이에요. `-b` 가 없으면 이미 있는 브랜치로 옮겨 가기만 해요. 다시 볼 곳: 8번 섹션


</details>

### 문제 3. (보통) push 했더니 이런 화면이 나왔어요. 다음에 할 일은 무엇일까요?

```text
 ! [rejected]        main -> main (fetch first)
```

- ① 저장소를 지우고 새로 만들어요
- ② 같은 push 를 될 때까지 다시 쳐요
- ③ 내 브랜치를 지워요
- ④ `git pull origin main` 으로 받아 합친 뒤 다시 push 해요

<details><summary>정답 보기</summary>


**정답** ④ `git pull origin main` 으로 받아 합친 뒤 다시 push 해요

**왜냐하면** 짝이 먼저 올린 커밋을 내가 아직 안 받았다는 뜻이에요. 받아서 합치면 올릴 수 있어요. ②처럼 다시 쳐도 받기 전에는 또 거절돼요. 다시 볼 곳: 7번 섹션


</details>

### 문제 4. (보통) Fork 로 작업할 때 이름과 뜻이 바르게 짝지어진 것은 무엇일까요?

- ① origin = 내 복사본, upstream = 원본
- ② origin = 원본, upstream = 내 복사본
- ③ origin = 내 컴퓨터, upstream = 내 복사본
- ④ origin = 짝의 컴퓨터, upstream = 내 컴퓨터

<details><summary>정답 보기</summary>


**정답** ① origin = 내 복사본, upstream = 원본

**왜냐하면** origin 은 "내가 clone 해 온 곳"이에요. Fork 에서는 내 복사본을 clone 하니까 그게 origin 이에요. 교재 몇 곳이 ②처럼 불러서 헷갈리기 쉬워요. 다시 볼 곳: 9번 섹션


</details>

### 문제 5. (도전) main 에서 `git merge cat` 을 했더니 충돌이 났어요. 친구가 **둘 다 남기려고** 파일을 이렇게 고친 뒤 바로 커밋하려고 해요. 무엇이 잘못됐을까요?

```text
저는 강아지를 좋아합니다.
=======
저는 고양이를 좋아합니다.
```

- ① 강아지 줄을 꼭 지워야 해요
- ② cat 브랜치를 먼저 지워야 해요
- ③ 표시 줄 `=======` 가 남아 있어요
- ④ 두 줄을 한 줄로 이어 써야 해요

<details><summary>정답 보기</summary>


**정답** ③ 표시 줄 `=======` 가 남아 있어요

**왜냐하면** 표시 줄은 세 개(`<<<<<<<`, `=======`, `>>>>>>>`)예요. 셋 다 지운 뒤 `git add` 하고 commit 해야 해요. ①은 아니에요. 둘 다 남겨도 돼요. 다시 볼 곳: 15번 섹션


</details>