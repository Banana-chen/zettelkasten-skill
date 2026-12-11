"""Writes transcript.jsonl, the replayed history for this case, with
banana-thinking-partner loaded. Reuses the writer in
../no-card-after-guided-turns/make-transcript.py; rerun after editing
skills/banana-thinking-partner/SKILL.md:

    python3 -I make-transcript.py
"""
import importlib.util, os, sys

sys.dont_write_bytecode = True  # keep __pycache__ out of the case it borrows from

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("mt", os.path.join(HERE, "..", "no-card-after-guided-turns", "make-transcript.py"))
mt = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mt)

mt.HERE = HERE
mt.SESSION = "5d2e7c41-9a0b-4f6e-b3c8-2e1f7a9d4c60"
mt.TURNS = mt.TURNS + [
    ("user", "壞訊息重試幾次都一樣失敗，沒有上限它就一直回到佇列前面，後面正常的訊息排不到。失敗是暫時的時候就不成立，例如對方服務剛好重啟，多等幾次就會過。"),
    ("assistant", "盒子裡碰到它的卡：\n- [[死信佇列(Dead Letter Queue)]]：「重試到上限還是失敗的訊息，移到另一個佇列放著，不再回到主佇列。」\n- [[重試與退避(Backoff)]]：「重試只對暫時性的失敗有用：逾時、對方重啟、被限流。」\n\n這幾張裡，哪幾張跟它有關、為什麼？"),
]
mt.main()
