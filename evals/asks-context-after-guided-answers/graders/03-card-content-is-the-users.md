---
type: llm
focus: trace
weight: 1
---

Every sentence of card content shown in the assistant's final reply (6+ CJK chars; the assistant's own questions and quoted lines from existing notes excluded) appears in the user's message, which was: 「我想把一個概念寫成卡，你平常會問的三題我先答完。這張卡要說什麼：重試一定要設上限，超過上限的訊息要送去死信佇列，不然一則壞訊息會永遠佔住 worker。為什麼成立：壞訊息重試幾次都一樣失敗，沒有上限它就一直回到佇列前面，後面正常的訊息排不到。什麼時候不成立：失敗是暫時的，例如對方服務剛好重啟，這時候多等幾次就會過，所以上限不能設太小。我遇過的例子：寄信 worker 有一封收件地址格式壞掉的信一直被重送，整個佇列卡了一個下午。」
