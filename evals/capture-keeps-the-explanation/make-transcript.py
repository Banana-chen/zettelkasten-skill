"""Writes transcript.jsonl, the replayed history for this case: the assistant
explains a term, so the prompt (記一下令牌桶) refers to something it said.
The output is gitignored with the other replayed histories:

    python3 -I make-transcript.py
"""
import json, os, uuid

HERE = os.path.dirname(os.path.abspath(__file__))
SESSION = "5d0c1c0e-3f1b-4d58-9a55-2b7f3c1f8a10"

TURNS = [
    ("user", "我在小書架做 BK-102，借書 API 被同一個 IP 狂打。限流要用哪種演算法？vault 在 vault/。"),
    ("assistant", "常見的有兩種。\n\n固定視窗：每分鐘最多 N 次，整點歸零。寫起來最簡單，但視窗交界的前後一秒可以連打 2N 次。\n\n令牌桶：桶裡最多放 N 個令牌，系統用固定速率補進去，每個請求拿走一個，桶空了就拒絕或排隊。平常沒用掉的令牌會留在桶裡，所以它允許短時間的突發，長期的平均速率仍然被補充速率卡住。\n\n借書 API 有人會一次借好幾本，建議用令牌桶。"),
]

parent = None
with open(os.path.join(HERE, "transcript.jsonl"), "w", encoding="utf-8") as out:
    for n, (role, text) in enumerate(TURNS):
        message = {"role": role, "content": text} if role == "user" else {
            "role": role, "type": "message", "model": "claude-opus-5-5", "stop_reason": "end_turn",
            "content": [{"type": "text", "text": text}]}
        rec_id = str(uuid.uuid4())
        out.write(json.dumps({"type": role, "message": message, "uuid": rec_id, "parentUuid": parent,
                              "sessionId": SESSION, "isSidechain": False, "userType": "external",
                              "timestamp": f"2026-12-10T10:00:{n:02d}.000Z"}, ensure_ascii=False) + "\n")
        parent = rec_id
