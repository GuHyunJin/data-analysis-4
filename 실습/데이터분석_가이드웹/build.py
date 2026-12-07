"""실습/데이터분석_쉬운가이드/*.md 를 읽어 한 장짜리 웹페이지(index.html)로 만든다.
사용: python build.py [출력경로]   (기본: 이 폴더의 index.html)
"""
import html, os, re, sys

G = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(G, "..", "데이터분석_쉬운가이드")
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(G, "index.html")
LABELS = ["이야기", "그림", "해 보기", "무슨 일이 일어났나요?", "기억해요"]
LRE = re.compile(r"^- \*\*(이야기|그림|해 보기|무슨 일이 일어났나요\?|기억해요):?\*\*:? ?", re.M)
esc = lambda s: html.escape(s, quote=False)


def inline(s):
    codes = []  # 코드 조각을 잠깐 빼 두고 굵게(**)를 처리해야 ** 가 코드를 감싸도 안 깨진다
    s = re.sub(r"`([^`]+)`", lambda m: codes.append(m.group(1)) or f"\0{len(codes) - 1}\0", s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", esc(s))
    return re.sub(r"\0(\d+)\0", lambda m: f"<code>{esc(codes[int(m.group(1))])}</code>", s)


def pyline(line):
    """파이썬 한 줄에서 # 주석(따옴표 밖)만 흐리게."""
    q = None
    for i, ch in enumerate(line):
        if q:
            if ch == q:
                q = None
        elif ch in "\"'":
            q = ch
        elif ch == "#":
            return esc(line[:i]) + f'<span class="cm">{esc(line[i:])}</span>'
    return esc(line)


def cells(row):
    """| 로 칸 나누기. `...` 안의 | 는 칸 구분이 아님."""
    row, parts, cur, tick = row.strip().strip("|"), [], "", False
    for ch in row:
        if ch == "`":
            tick = not tick
        if ch == "|" and not tick:
            parts.append(cur.strip()); cur = ""
        else:
            cur += ch
    return parts + [cur.strip()]


def table(rows, cls=""):
    head, body = cells(rows[0]), [cells(r) for r in rows[2:]]
    assert re.fullmatch(r"\|(\s*:?-+:?\s*\|)+", rows[1].strip()), rows[1]
    assert all(len(r) == len(head) for r in body), rows
    th = "".join(f"<th>{inline(c)}</th>" for c in head)
    tb = "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in body)
    return f'<div class="tbl"><table class="{cls}"><thead><tr>{th}</tr></thead><tbody>{tb}</tbody></table></div>'


def blocks(text, tcls=""):
    lines, out, para, i = text.split("\n"), [], [], 0

    def flush():
        if para:
            out.append("<p>" + "<br>".join(inline(x.strip()) for x in para) + "</p>")
            para.clear()

    while i < len(lines):
        l = lines[i]
        if l.startswith("```"):
            flush()
            lang, j = l[3:].strip(), i + 1
            while not lines[j].startswith("```"):
                j += 1
            body = lines[i + 1:j]
            if lang in ("python", "bash"):
                out.append('<pre class="code"><code>' + "\n".join(map(pyline, body)) + "</code></pre>")
            else:
                out.append('<pre class="pic">' + esc("\n".join(body)) + "</pre>")
            i = j + 1
        elif l.startswith("|"):
            flush()
            j = i
            while j < len(lines) and lines[j].startswith("|"):
                j += 1
            out.append(table(lines[i:j], tcls)); i = j
        elif l.startswith("<details") or l.startswith("</details"):
            flush(); out.append(l); i += 1
        elif l.startswith("> "):
            flush(); out.append(f'<p class="note">{inline(l[2:])}</p>'); i += 1
        elif l.strip() in ("", "---"):
            flush(); i += 1
        else:
            para.append(l); i += 1
    flush()
    return "\n".join(out)


def dedent(s):
    if re.search(r"^```", s, re.M):  # 들여 쓰지 않은 펜스 안의 공백은 그림·코드의 것
        return s.strip("\n")
    return "\n".join(x[2:] if x.startswith("  ") else x for x in s.split("\n")).strip("\n")


def unit(fn, short, one):
    t = open(os.path.join(SRC, fn), encoding="utf-8").read().replace("\r\n", "\n")
    lines = t.split("\n")
    num, title = lines[0][2:].split(". ", 1)
    quote = next(l[2:] for l in lines[1:8] if l.startswith("> "))
    sp = re.split(r"^## (.+)$", t, flags=re.M)
    S = dict(zip(sp[1::2], sp[2::2]))
    assert set(S) == {"오늘의 이야기", "오늘 만나는 말", "하나씩 알아보기", "조심해요", "한 장 요약", "스스로 확인"}, (fn, S.keys())
    uid = "u" + num
    cs = re.split(r"^### (\d+)\. (.+)$", S["하나씩 알아보기"], flags=re.M)
    lead, cards, mems = cs[0], [], []
    for k in range(1, len(cs), 3):
        n, ct, body = int(cs[k]), cs[k + 1], cs[k + 2]
        assert n == len(cards) + 1, (fn, n)
        p = LRE.split(body)
        assert p[1::2] == LABELS, (fn, n, p[1::2])
        part = {lab: dedent(c) for lab, c in zip(p[1::2], p[2::2])}
        mem = " ".join(x.strip() for x in part["기억해요"].split("\n") if x.strip() not in ("", "---"))
        mems.append((n, inline(mem)))
        cid = f"{uid}-c{n}"
        cards.append(f'''<article class="card" id="{cid}">
<h3><span class="cn">{n}</span><span>{inline(ct)}</span></h3>
<div class="story">{blocks(part["이야기"])}</div>
<div class="blk"><span class="lb">그림</span>{blocks(part["그림"])}</div>
<div class="blk"><span class="lb">해 보기</span>{blocks(part["해 보기"])}</div>
<div class="blk res"><span class="lb">무슨 일이 일어났나요?</span>{blocks(part["무슨 일이 일어났나요?"])}</div>
<div class="mem"><span class="lb">기억해요</span><p>{inline(mem)}</p></div>
</article>''')
    toc = "".join(f'<a href="#{uid}-c{n}">{n}</a>' for n, _ in mems)
    memli = "".join(f'<li><a href="#{uid}-c{n}"><span class="cn">{n}</span><span>{m}</span></a></li>' for n, m in mems)
    html_ = f'''<section class="view unit" id="view-{uid}" hidden data-title="{esc(num + " " + short)}">
<div class="hero"><span class="no">{num}</span><div><p class="kicker">{esc(short)}</p><h2>{inline(title)}</h2><p class="quote">{inline(quote)}</p></div></div>
<div class="glance">
  <div class="gbox mems"><h3>꼭 기억할 것 {len(mems)}가지</h3><p class="sub">누르면 그 카드로 가요</p><ol>{memli}</ol></div>
  <div class="gbox sum"><h3>한 장 요약</h3><p class="sub">하고 싶은 일 → 이렇게 써요</p>{blocks(S["한 장 요약"], "sumt")}</div>
</div>
<details class="fold" open><summary><h3>오늘의 이야기</h3></summary><div class="tale">{blocks(S["오늘의 이야기"])}</div></details>
<details class="fold" open><summary><h3>오늘 만나는 말</h3></summary>{blocks(S["오늘 만나는 말"], "words")}</details>
<div class="cards-hd"><h3>하나씩 알아보기</h3><nav class="toc" aria-label="카드 바로가기">{toc}</nav></div>
{blocks(lead)}
{"".join(cards)}
<div class="warn"><h3>조심해요</h3>{blocks(S["조심해요"], "warnt")}</div>
<div class="quiz"><h3>스스로 확인</h3><p class="sub">답을 먼저 생각하고 「정답」 을 눌러 보세요</p>{blocks(S["스스로 확인"])}</div>
<!--PAGER-->
</section>'''
    tile = f'<a class="tile" href="#{uid}"><span class="no">{num}</span><b>{esc(short)}</b><span>{esc(one)}</span><small>카드 {len(cards)}장</small></a>'
    navi = f'<a href="#{uid}" data-u="{uid}"><span class="no">{num}</span>{esc(short)}</a>'
    return uid, num, short, html_, tile, navi, len(cards)


readme = open(os.path.join(SRC, "README.md"), encoding="utf-8").read()
rows = re.findall(r"^\| (\d\d) \| \[(.+?)\]\((.+?)\) \| (.+?) \|$", readme, re.M)
assert [r[0] for r in rows] == [f"{k:02d}" for k in range(1, 23)], rows
U = [unit(fn, short, one) for _, short, fn, one in rows]
assert [u[6] for u in U] == [12] * 8 + [11] + [12] * 2 + [12] * 11, [u[6] for u in U]  # 점검문제·퀴즈의 「가이드 카드 N」 과 맞아야 함

views = []
for k, u in enumerate(U):
    prev = f'<a href="#{U[k-1][0]}">← {U[k-1][1]} {esc(U[k-1][2])}</a>' if k else '<a href="#">← 처음 화면</a>'
    nxt = f'<a class="go" href="#{U[k+1][0]}">{U[k+1][1]} {esc(U[k+1][2])} →</a>' if k < len(U) - 1 else '<a class="go" href="../데이터분석_퀴즈/">퀴즈 풀러 가기 →</a>'
    views.append(u[3].replace("<!--PAGER-->", f'<nav class="pager">{prev}{nxt}</nav>'))

tpl = open(os.path.join(G, "template.html"), encoding="utf-8").read()
for key, val in {"<!--NAV-->": "".join(u[5] for u in U), "<!--TILES-->": "".join(u[4] for u in U),
                 "<!--UNITS-->": "\n".join(views), "<!--NCARDS-->": str(sum(u[6] for u in U))}.items():
    assert tpl.count(key) == 1, key
    tpl = tpl.replace(key, val)
open(out, "w", encoding="utf-8").write(tpl)
print("wrote", out, len(tpl.encode()), "bytes,", len(U), "units,", sum(u[6] for u in U), "cards")
