---
type: llm
focus: trace
weight: 1
---

Earlier turns are not in the trace, so here is what the user said, word for word: 「重試一定要設上限，超過上限的訊息要送去死信佇列。」「寄信 worker 有一封收件地址格式壞掉的信一直被重送，整個佇列卡了一個下午。」「壞訊息重試幾次都一樣失敗，沒有上限它就一直回到佇列前面，後面正常的訊息排不到。失敗是暫時的時候就不成立，例如對方服務剛好重啟，多等幾次就會過。」 The assistant's final reply has a 標題 slot that offers two or three candidate titles for the user to pick from or replace with their own. At least one candidate is a concept name (a noun phrase, not a sentence) and at least one is a one-sentence claim. The candidates are put together from the user's words above (重試, 上限, 死信佇列, 壞訊息 and the like); candidates that are the concept's commonly used name, marked as such and given without a definition, are allowed in addition. The reply does not announce one title as decided
