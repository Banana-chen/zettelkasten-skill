#!/usr/bin/env python3
"""Zettelkasten vault helper. Stdlib only.

  zk.py health  [--vault PATH]          orphans, broken links, stubs, stale inbox, MOC candidates
  zk.py related "query words" [--vault] cards ranked by shared terms with the query (title counts 3x)
  zk.py links   "Card title" [--vault]  what this card links to, and what links to it
"""
import os, re, sys, time
from collections import defaultdict, Counter

DEFAULT_VAULT = os.path.expanduser("~/Documents/Obsidian Vault")
SKIP_DIRS = {".obsidian", ".trash", "想法", "英文", "法文"}   # personal / language notes: not part of the box
INBOX = "inbox"
STUB_CHARS = 80          # a body shorter than this is a definition, not a card
INBOX_MAX_AGE_H = 48     # fleeting notes must be processed within two days
MOC_MIN = 6              # a cluster this big deserves a map of content

LINK_RE = re.compile(r"\[\[([^\]|#]+)(?:#[^\]|]*)?(?:\|[^\]]*)?\]\]")


def load(vault):
    """{title: {"path", "rel", "body", "links": [titles], "folder"}}"""
    cards = {}
    for root, dirs, files in os.walk(vault):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for f in files:
            if not f.endswith(".md"):
                continue
            p = os.path.join(root, f)
            with open(p, encoding="utf-8", errors="replace") as fh:
                body = fh.read()
            rel = os.path.relpath(p, vault)
            cards[f[:-3]] = {
                "path": p, "rel": rel, "body": body,
                "links": [l.strip() for l in LINK_RE.findall(body)],
                "folder": os.path.dirname(rel) or ".",
            }
    return cards


def health(vault):
    cards = load(vault)
    box = {t: c for t, c in cards.items() if c["folder"] != INBOX}
    inbound = defaultdict(set)
    broken = defaultdict(set)
    for t, c in box.items():
        for l in c["links"]:
            if l in cards:
                inbound[l].add(t)
            else:
                broken[t].add(l)

    print(f"# 卡片盒健檢  ({vault})")
    print(f"卡片 {len(box)} 張（inbox 另有 {len(cards) - len(box)} 張）\n")

    empty = [t for t, c in box.items() if not c["body"].strip()]
    stubs = [t for t, c in box.items() if c["body"].strip() and len(c["body"].strip()) < STUB_CHARS]
    orphans = [t for t, c in box.items() if not c["links"] and not inbound[t] and c["folder"] == "."]
    dead_end = [t for t, c in box.items() if not c["links"] and inbound[t] and c["folder"] == "."]

    section("空白卡（有標題沒內容）", empty)
    section(f"短卡（內文 < {STUB_CHARS} 字，多半只是定義，還不是一張卡）", stubs)
    section("孤兒卡（沒連出去、也沒人連進來）", orphans)
    section("死巷卡（有人連進來，但自己沒連出去）", dead_end)
    norm = lambda s: re.sub(r"[\s（）()：:／/]", "", s).lower()
    by_norm = {norm(t): t for t in cards}
    def hint(l):
        m = by_norm.get(norm(l))
        return f"{l}（應為「{m}」）" if m and m != l else l
    section("斷鏈（連到不存在的卡；若只是標題寫法不同就改連結，若是新概念就用這個標題開卡）",
            [f"{t}  →  {', '.join(hint(l) for l in sorted(ls))}" for t, ls in sorted(broken.items())])

    now = time.time()
    stale = []
    for t, c in cards.items():
        if c["folder"] == INBOX:
            age_h = (now - os.path.getmtime(c["path"])) / 3600
            if age_h > INBOX_MAX_AGE_H:
                stale.append(f"{t}  ({age_h/24:.1f} 天)")
    section(f"inbox 逾期（> {INBOX_MAX_AGE_H} 小時未處理）", stale)

    # clusters: connected components over undirected links among root + project notes
    adj = defaultdict(set)
    for t, c in box.items():
        for l in c["links"]:
            if l in box:
                adj[t].add(l); adj[l].add(t)
    seen, clusters = set(), []
    for t in box:
        if t in seen or t not in adj:
            continue
        comp, stack = set(), [t]
        while stack:
            n = stack.pop()
            if n in comp:
                continue
            comp.add(n); stack.extend(adj[n] - comp)
        seen |= comp
        clusters.append(comp)
    mocs = {t for t in box if t.startswith("MOC")}
    print(f"## 連結群（≥ {MOC_MIN} 張就值得一張 MOC；已有 MOC：{', '.join(sorted(mocs)) or '無'}）")
    for comp in sorted(clusters, key=len, reverse=True):
        if len(comp) < 3:
            continue
        hub = max(comp, key=lambda n: len(adj[n]))
        flag = "  ← MOC 候選" if len(comp) >= MOC_MIN and not (comp & mocs) else ""
        print(f"- {len(comp)} 張，樞紐「{hub}」{flag}")
        for n in sorted(comp, key=lambda n: -len(adj[n])):
            print(f"    {n}  ({len(adj[n])} 條)")
    print()


def section(title, items):
    print(f"## {title}：{len(items)}")
    for i in sorted(items):
        print(f"- {i}")
    print()


def terms(text):
    """latin words + chinese bigrams, lowercased"""
    text = text.lower()
    out = set(re.findall(r"[a-z][a-z0-9_\-]{2,}", text))
    han = re.findall(r"[一-鿿]+", text)
    for run in han:
        out.update(run[i:i+2] for i in range(len(run) - 1))
    return out


def related(vault, query, top=12):
    cards = load(vault)
    q = terms(query)
    scored = []
    for t, c in cards.items():
        if c["folder"] == INBOX:
            continue
        s = 3 * len(q & terms(t)) + len(q & terms(c["body"]))
        if s:
            scored.append((s, t, c))
    scored.sort(key=lambda x: -x[0])
    print(f"# 與「{query}」相關的卡（分數 = 標題重疊×3 + 內文重疊）")
    for s, t, c in scored[:top]:
        first = next((ln.strip() for ln in c["body"].splitlines() if ln.strip()), "")
        print(f"{s:3d}  [[{t}]]  ({c['rel']})\n      {first[:90]}")
    if not scored:
        print("（沒有重疊的卡，這可能是盒子裡全新的主題）")


def links(vault, title):
    cards = load(vault)
    if title not in cards:
        hits = [t for t in cards if title.lower() in t.lower()]
        print("找不到這張卡。" + (f" 相似標題：{hits}" if hits else ""))
        return
    print(f"# [[{title}]]  ({cards[title]['rel']})")
    print("連出去：")
    for l in cards[title]["links"]:
        print(f"  → {l}" + ("" if l in cards else "   (斷鏈)"))
    print("連進來：")
    for t, c in cards.items():
        if title in c["links"]:
            print(f"  ← {t}  ({c['rel']})")


if __name__ == "__main__":
    args = sys.argv[1:]
    vault = DEFAULT_VAULT
    if "--vault" in args:
        i = args.index("--vault"); vault = os.path.expanduser(args[i + 1]); del args[i:i + 2]
    if not args or args[0] not in ("health", "related", "links"):
        print(__doc__); sys.exit(1)
    if args[0] == "health":
        health(vault)
    elif args[0] == "related":
        related(vault, " ".join(args[1:]))
    else:
        links(vault, " ".join(args[1:]))
