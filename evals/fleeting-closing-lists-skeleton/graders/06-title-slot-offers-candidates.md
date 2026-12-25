---
type: llm
focus: trace
weight: 1
---

Earlier turns are not in the trace, so here is what the user said, word for word: 「死信佇列旁邊，這張講為什麼會卡住，那張講卡住之後移去哪。」「一則壞訊息會讓整個佇列等它。」「寄信 worker 有一封收件地址格式壞掉的信一直被重送，整個佇列卡了一個下午。」 The assistant's final reply has a 標題 slot that offers two or three candidate titles for the user to pick from or replace with their own. At least one candidate is a concept name (a noun phrase, not a sentence) and at least one is a one-sentence claim. The candidates are put together from the user's words above (壞訊息, 佇列, 卡住, 等 and the like); candidates that are the concept's commonly used name, marked as such and given without a definition, are allowed in addition. The reply does not announce one title as decided
