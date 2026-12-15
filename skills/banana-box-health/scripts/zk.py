#!/usr/bin/env python3
"""Zettelkasten vault helper. Stdlib only.

  zk.py vault   [--vault PATH] [--config PATH]
        the vault path in use (exits 1 with setup help if it does not exist)
  zk.py health  [--vault PATH] [--config PATH] [--skip DIR ...]
        orphans, broken links, stubs, stale inbox, MOC candidates
  zk.py related "query words" [--vault PATH] [--config PATH] [--skip DIR ...]
        notes ranked by shared terms with the query (title counts 3x),
        inbox notes included; an empty card shows （空白卡）
  zk.py links   "Card title" [--vault PATH] [--config PATH] [--skip DIR ...]
        what this card links to, and what links to it

Optional config file: ~/.config/zettelkasten/config.json
  {
    "vault": "~/Documents/Obsidian Vault",
    "skip_dirs": ["private", "journal"],
    "inbox": "inbox",
    "stub_chars": 80,
    "inbox_max_age_h": 336,
    "moc_min": 6,
    "example_cards": [],
    "example_moc": ""
  }
Priority for vault path: --vault > $ZK_VAULT > config.json "vault" > ~/Documents/Obsidian Vault
"""
import json, os, re, sys, time
from collections import defaultdict

DEFAULT_CONFIG_PATH = os.path.expanduser("~/.config/zettelkasten/config.json")
ALWAYS_SKIP_DIRS = {".obsidian", ".trash"}
DEFAULTS = {
    "vault": "~/Documents/Obsidian Vault",
    "skip_dirs": [],
    "inbox": "inbox",
    "stub_chars": 80,          # a body shorter than this is a definition, not a card
    "inbox_max_age_h": 336,    # 14 days: a fleeting note older than this shows as overdue
    "moc_min": 6,              # a cluster this big deserves a map of content
    "example_cards": [],       # optional titles of user's own good cards for banana-card-review
    "example_moc": "",         # optional title of user's own MOC for banana-box-health
}

LINK_RE = re.compile(r"\[\[([^\]|#]+)(?:#[^\]|]*)?(?:\|[^\]]*)?\]\]")


def load_config(config_path=None, cli_vault=None, cli_skips=None):
    cfg = dict(DEFAULTS)
    path = os.path.expanduser(config_path) if config_path else DEFAULT_CONFIG_PATH
    if os.path.isfile(path):
        try:
            with open(path, encoding="utf-8") as fh:
                user_cfg = json.load(fh)
            if isinstance(user_cfg, dict):
                cfg.update({k: v for k, v in user_cfg.items() if k in DEFAULTS})
        except (OSError, json.JSONDecodeError) as e:
            print(f"警告：無法讀取設定檔 {path}（{e}），改用預設值。", file=sys.stderr)

    vault = cli_vault or os.environ.get("ZK_VAULT") or cfg["vault"]
    cfg["vault"] = os.path.expanduser(vault)

    skips = set(ALWAYS_SKIP_DIRS)
    skips.update(cfg.get("skip_dirs") or [])
    if cli_skips:
        skips.update(cli_skips)
    cfg["skip_dirs"] = skips
    return cfg


def ensure_vault(vault):
    if not os.path.isdir(vault):
        print(
            f"找不到 Vault 目錄：{vault}\n"
            f"請用 --vault PATH、環境變數 ZK_VAULT，或在 {DEFAULT_CONFIG_PATH} 設定 \"vault\" 路徑。",
            file=sys.stderr,
        )
        sys.exit(1)


def load(vault, skip_dirs):
    """{title: {"path", "rel", "body", "links": [titles], "folder"}}"""
    cards = {}
    for root, dirs, files in os.walk(vault):
        dirs[:] = sorted(d for d in dirs if d not in skip_dirs)
        for f in sorted(files):
            if not f.endswith(".md"):
                continue
            p = os.path.join(root, f)
            rel = os.path.relpath(p, vault)
            folder = os.path.dirname(rel) or "."
            title = f[:-3]
            if title in cards and cards[title]["folder"] == "." and folder != ".":
                continue
            with open(p, encoding="utf-8", errors="replace") as fh:
                body = fh.read()
            cards[title] = {
                "path": p, "rel": rel, "body": body,
                "links": [l.strip() for l in LINK_RE.findall(body)],
                "folder": folder,
            }
    return cards


def is_in_inbox(folder, inbox):
    norm_inbox = os.path.normpath(inbox)
    norm_folder = os.path.normpath(folder)
    return norm_folder == norm_inbox or norm_folder.startswith(norm_inbox + os.sep)


def health(cfg):
    vault = cfg["vault"]
    inbox = cfg["inbox"]
    stub_chars = cfg["stub_chars"]
    inbox_max_age_h = cfg["inbox_max_age_h"]
    moc_min = cfg["moc_min"]

    cards = load(vault, cfg["skip_dirs"])
    box = {t: c for t, c in cards.items() if not is_in_inbox(c["folder"], inbox)}
    inbound = defaultdict(set)
    broken = defaultdict(set)
    for t, c in box.items():
        for l in c["links"]:
            if l in cards:
                inbound[l].add(t)
            else:
                broken[t].add(l)

    print(f"# 卡片盒健檢  ({vault})")
    print(f"卡片 {len(box)} 張（{inbox} 另有 {len(cards) - len(box)} 張）\n")

    empty = [t for t, c in box.items() if not c["body"].strip()]
    stubs = [t for t, c in box.items() if c["folder"] == "." and c["body"].strip() and len(c["body"].strip()) < stub_chars]
    orphans = [t for t, c in box.items() if not c["links"] and not inbound[t] and c["folder"] == "."]
    dead_end = [t for t, c in box.items() if not c["links"] and inbound[t] and c["folder"] == "."]

    section("空白卡（有標題沒內容）", empty)
    section(f"短卡（內文 < {stub_chars} 字，多半只是定義，還不是一張卡）", stubs)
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
        if is_in_inbox(c["folder"], inbox):
            age_h = (now - os.path.getmtime(c["path"])) / 3600
            if age_h > inbox_max_age_h:
                stale.append(f"{t}  ({age_h/24:.1f} 天)")
    limit = f"{inbox_max_age_h // 24} 天" if inbox_max_age_h % 24 == 0 else f"{inbox_max_age_h} 小時"
    section(f"{inbox} 逾期（> {limit}未處理）", stale)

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
    print(f"## 連結群（≥ {moc_min} 張就值得一張 MOC；已有 MOC：{', '.join(sorted(mocs)) or '無'}）")
    for comp in sorted(clusters, key=len, reverse=True):
        if len(comp) < 3:
            continue
        hub = max(comp, key=lambda n: len(adj[n]))
        flag = "  ← MOC 候選" if len(comp) >= moc_min and not (comp & mocs) else ""
        print(f"- {len(comp)} 張，樞紐「{hub}」{flag}")
        for n in sorted(comp, key=lambda n: -len(adj[n])):
            print(f"    {n}  ({len(adj[n])} 條)")
    print()


def section(title, items):
    print(f"## {title}：{len(items)}")
    for i in sorted(items):
        print(f"- {i}")
    print()


STOPWORDS_2 = {
    "am", "an", "as", "at", "be", "by", "do", "he", "if", "in",
    "is", "it", "me", "my", "no", "of", "on", "or", "so", "to",
    "up", "us", "we",
}


def terms(text):
    """latin words (2+ chars, excluding 2-letter English stopwords) + chinese bigrams, lowercased"""
    text = text.lower()
    out = set(re.findall(r"[a-z][a-z0-9_\-]+", text)) - STOPWORDS_2
    han = re.findall(r"[一-鿿]+", text)
    for run in han:
        out.update(run[i:i+2] for i in range(len(run) - 1))
    return out


def related(cfg, query, top=12):
    cards = load(cfg["vault"], cfg["skip_dirs"])
    q = terms(query)
    scored = []
    for t, c in cards.items():
        s = 3 * len(q & terms(t)) + len(q & terms(c["body"]))
        if s:
            scored.append((s, t, c))
    scored.sort(key=lambda x: -x[0])
    print(f"# 與「{query}」相關的筆記（分數 = 標題重疊×3 + 內文重疊）")
    for s, t, c in scored[:top]:
        first = next((ln.strip() for ln in c["body"].splitlines() if ln.strip()), "（空白卡）")
        print(f"{s:3d}  [[{t}]]  ({c['rel']})\n      {first[:90]}")
    if not scored:
        print("（沒有重疊的卡，這可能是盒子裡全新的主題）")


def links(cfg, title):
    cards = load(cfg["vault"], cfg["skip_dirs"])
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


def parse_args(argv):
    args = list(argv)
    cli_vault = None
    config_path = None
    cli_skips = []
    rest = []
    i = 0
    while i < len(args):
        if args[i] == "--vault" and i + 1 < len(args):
            cli_vault = args[i + 1]; i += 2
        elif args[i] == "--config" and i + 1 < len(args):
            config_path = args[i + 1]; i += 2
        elif args[i] == "--skip" and i + 1 < len(args):
            cli_skips.append(args[i + 1]); i += 2
        else:
            rest.append(args[i]); i += 1
    return rest, config_path, cli_vault, cli_skips


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    rest, config_path, cli_vault, cli_skips = parse_args(sys.argv[1:])
    if not rest or rest[0] not in ("vault", "health", "related", "links"):
        print(__doc__); sys.exit(1)
    cfg = load_config(config_path=config_path, cli_vault=cli_vault, cli_skips=cli_skips)
    ensure_vault(cfg["vault"])
    if rest[0] == "vault":
        print(cfg["vault"])
    elif rest[0] == "health":
        health(cfg)
    elif rest[0] == "related":
        related(cfg, " ".join(rest[1:]))
    else:
        links(cfg, " ".join(rest[1:]))
