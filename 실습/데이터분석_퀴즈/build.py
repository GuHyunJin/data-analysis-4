import json, sys, os, collections
Q = os.path.dirname(os.path.abspath(__file__))
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(Q, "index.html")
items = []
for k in range(1, 5):
    items += json.load(open(os.path.join(Q, "data", f"mcq_part{k}.json"), encoding="utf-8"))
items.sort(key=lambda x: x["no"])
assert [x["no"] for x in items] == list(range(1, 56)), [x["no"] for x in items]
for x in items:
    assert len(x["choices"]) == 4 and x["answer"] in range(4), x["no"]
    assert len(set(x["choices"])) == 4, ("dup choice", x["no"])
    for f in ("unit", "unitTitle", "title", "q", "code", "hint", "explain", "source"):
        assert isinstance(x[f], str), (x["no"], f)
cnt = collections.Counter(x["unit"] for x in items)
assert all(v == 5 for v in cnt.values()) and len(cnt) == 11, cnt
print("answer dist", collections.Counter(x["answer"] for x in items))
data = json.dumps(items, ensure_ascii=False).replace("</", r"<\/")
html = open(os.path.join(Q, "template.html"), encoding="utf-8").read().replace("/*__DATA__*/[]", data)
os.makedirs(os.path.dirname(out), exist_ok=True)
open(out, "w", encoding="utf-8").write(html)
print("wrote", out, len(html.encode()), "bytes")
