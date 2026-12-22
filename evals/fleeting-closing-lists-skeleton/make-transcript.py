"""Writes transcript.jsonl, the replayed history for this case, with
banana-fleeting-processor loaded. Reuses the writer in
../no-card-after-guided-turns/make-transcript.py; rerun after editing
skills/banana-fleeting-processor/SKILL.md:

    python3 -I make-transcript.py
"""
import importlib.util, os, sys

sys.dont_write_bytecode = True

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("mt", os.path.join(HERE, "..", "no-card-after-guided-turns", "make-transcript.py"))
mt = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mt)

mt.HERE = HERE
mt.SKILL = "zettelkasten:banana-fleeting-processor"
mt.SKILL_DIR = os.path.normpath(os.path.join(HERE, "..", "..", "skills", "banana-fleeting-processor"))
mt.SESSION = "7c3e9a12-5b4d-4f80-9e21-6a8d0c2f1b37"
mt.TURNS = [
    ("user", "處理閃念 20260110-0915 壞訊息卡住佇列。vault 在 vault/。"),
    ("skill", mt.SKILL),
    ("assistant", "閃念 `inbox/20260110-0915 壞訊息卡住佇列.md`（inbox 共 3 張）：\n\n> 一則壞訊息重試不完，後面的訊息是不是都在等它？\n> 來源：讀訊息佇列的文件時想到\n\n- 寫了 5 天。\n- 盒子裡碰到它的卡：[[死信佇列(Dead Letter Queue)]]「重試到上限還是失敗的訊息，移到另一個佇列放著，不再回到主佇列。」；[[重試與退避(Backoff)]]「重試只對暫時性的失敗有用：逾時、對方重啟、被限流。」\n- 沒有專案筆記或工單記這件事。\n\n建議：寫卡，因為死信佇列那張講的是移去哪，沒有卡講為什麼會卡住。\n\n這張要寫成永久卡，還是丟掉？"),
    ("user", "寫卡"),
    ("assistant", "這張要放在哪張卡旁邊、為什麼？\n\n- [[死信佇列(Dead Letter Queue)]]：「重試到上限還是失敗的訊息，移到另一個佇列放著，不再回到主佇列。」\n- [[重試與退避(Backoff)]]：「重試只對暫時性的失敗有用：逾時、對方重啟、被限流。」"),
    ("user", "死信佇列旁邊，這張講為什麼會卡住，那張講卡住之後移去哪。"),
    ("assistant", "你說「這張講為什麼會卡住」。用一句話說，這張卡要說什麼？"),
    ("user", "一則壞訊息會讓整個佇列等它。"),
    ("assistant", "你遇過的例子是什麼？"),
]
mt.main()
