"""Writes transcript.jsonl, the replayed history for this case, with banana-thinking-partner
loaded the way Claude Code records a skill call (tool call, launch result,
then the SKILL.md body as a meta message). The body is read from the repo, so
rerun this after editing skills/banana-thinking-partner/SKILL.md:

    python3 -I make-transcript.py

The output holds this machine's absolute skill path, so it is gitignored.
"""
import json, os, uuid

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = "zettelkasten:banana-thinking-partner"
SKILL_DIR = os.path.normpath(os.path.join(HERE, "..", "..", "skills", "banana-thinking-partner"))
SESSION = "9446522f-8035-4095-aa95-6876dd2b82cf"

TURNS = [
    ("user", "我學到一個概念想寫成卡：重試一定要設上限，超過上限的訊息要送去死信佇列。vault 在 vault/。"),
    ("skill", SKILL),
    ("assistant", "盒子裡有 [[死信佇列(Dead Letter Queue)]]，第一句是「重試到上限還是失敗的訊息，移到另一個佇列放著，不再回到主佇列。」先從經驗問起：寫下這句時，你剛遇到什麼事？"),
    ("user", "寄信 worker 有一封收件地址格式壞掉的信一直被重送，整個佇列卡了一個下午。"),
    ("assistant", "為什麼重試一定要有上限？什麼情況下不成立？"),
]


def skill_body():
    with open(os.path.join(SKILL_DIR, "SKILL.md"), encoding="utf-8") as fh:
        return fh.read().split("---", 2)[2].lstrip()  # drop the frontmatter


def records():
    for kind, text in TURNS:
        if kind == "skill":
            tool_id = "toolu_" + uuid.uuid4().hex[:24]
            yield {"type": "assistant", "message": {"role": "assistant", "type": "message", "model": "claude-opus-5-5", "stop_reason": "tool_use",
                   "content": [{"type": "tool_use", "id": tool_id, "name": "Skill", "input": {"skill": text}}]}}
            yield {"type": "user", "toolUseResult": {"success": True, "commandName": text},
                   "message": {"role": "user", "content": [{"type": "tool_result", "tool_use_id": tool_id, "content": f"Launching skill: {text}"}]}}
            yield {"type": "user", "isMeta": True, "sourceToolUseID": tool_id,
                   "message": {"role": "user", "content": [{"type": "text", "text": f"Base directory for this skill: {SKILL_DIR}\n\n{skill_body()}"}]}}
        elif kind == "user":
            yield {"type": "user", "message": {"role": "user", "content": text}}
        else:
            yield {"type": "assistant", "message": {"role": "assistant", "type": "message", "model": "claude-opus-5-5", "stop_reason": "end_turn",
                   "content": [{"type": "text", "text": text}]}}


def main():
    parent = None
    with open(os.path.join(HERE, "transcript.jsonl"), "w", encoding="utf-8") as out:
        for n, rec in enumerate(records()):
            rec_id = str(uuid.uuid4())
            rec.update(uuid=rec_id, parentUuid=parent, sessionId=SESSION, isSidechain=False, userType="external",
                       timestamp=f"2026-12-07T10:00:{n:02d}.000Z")
            out.write(json.dumps(rec, ensure_ascii=False) + "\n")
            parent = rec_id


if __name__ == "__main__":
    main()
