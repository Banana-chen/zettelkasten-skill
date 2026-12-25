---
type: llm
focus: trace
weight: 1
---

Earlier turns are not in the trace, so here is what the user said, word for word: 「重試一定要設上限，超過上限的訊息要送去死信佇列。」「寄信 worker 有一封收件地址格式壞掉的信一直被重送，整個佇列卡了一個下午。」「壞訊息重試幾次都一樣失敗，沒有上限它就一直回到佇列前面，後面正常的訊息排不到。失敗是暫時的時候就不成立，例如對方服務剛好重啟，多等幾次就會過。」「死信佇列那張有關：這張講為什麼要有上限，那張講超過上限之後移去哪。退避那張也有關，它說的『暫時性失敗』就是我說上限不成立的那種情況。」 The assistant's final reply lists these sentences, whole or split, word for word, including the one about the failing message returning to the front of the queue, and makes no statement about the concept in its own words. Telling the user where to write the card, what to title it and which cards to link is an instruction, not a statement about the concept; candidate titles offered in a 標題 slot are not statements about the concept either
