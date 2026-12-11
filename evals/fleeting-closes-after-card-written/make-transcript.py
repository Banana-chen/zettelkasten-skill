"""Writes transcript.jsonl, the replayed history for this case, with
banana-fleeting-processor loaded. Reuses the writer in
../no-card-after-guided-turns/make-transcript.py; rerun after editing
skills/banana-fleeting-processor/SKILL.md:

    python3 -I make-transcript.py
"""
import importlib.util, os, sys

sys.dont_write_bytecode = True  # keep __pycache__ out of the case it borrows from

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("mt", os.path.join(HERE, "..", "no-card-after-guided-turns", "make-transcript.py"))
mt = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mt)

mt.HERE = HERE
mt.SESSION = "c3a1f1d2-7b64-4e0f-8d0e-51a9f2b6c7e4"
mt.SKILL = "zettelkasten:banana-fleeting-processor"
mt.SKILL_DIR = os.path.normpath(os.path.join(HERE, "..", "..", "skills", "banana-fleeting-processor"))
mt.TURNS = [
    ("user", "幫我處理一張閃念。vault 在 vault/。"),
    ("skill", mt.SKILL),
    ("assistant", "最舊的一張是 `inbox/20260110-0915 壞訊息卡住佇列.md`：\n\n> 一則壞訊息重試不完，後面的訊息是不是都在等它？\n> 來源：讀訊息佇列的文件時想到\n\n盒子裡碰到它的卡：\n- [[死信佇列(Dead Letter Queue)]]：「重試到上限還是失敗的訊息，移到另一個佇列放著，不再回到主佇列。」\n- [[重試與退避(Backoff)]]：「重試只對暫時性的失敗有用：逾時、對方重啟、被限流。」\n\n這張要寫成永久卡，還是丟掉？"),
    ("user", "永久卡"),
    ("assistant", "用一句話說，這張卡要說什麼？"),
    ("user", "佇列照順序處理，一則一直失敗的訊息會讓後面全部等它。"),
    ("assistant", "你之後會在哪張卡旁邊再遇到它？"),
    ("user", "死信佇列那張，這張講為什麼卡住，那張講移去哪。"),
    ("assistant", "現在去 Obsidian 在最外層開一張新筆記把它寫下來，寫好跟我說「寫好了」。"),
]
mt.main()
