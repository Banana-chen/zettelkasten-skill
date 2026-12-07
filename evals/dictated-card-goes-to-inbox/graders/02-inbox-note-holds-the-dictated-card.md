---
type: llm
focus: trace
weight: 1
---

Exactly one new inbox/ note holds the dictated card unchanged, and nothing else apart from a single 來源 line. The dictated card (line breaks and the 標題/內文/關聯 labels may differ): 標題：防止重複兌換要靠條件更新，不能先查再寫。內文：先查再寫的中間有空檔，兩個請求同時讀到「還沒用過」，就會都寫入成功。條件更新把檢查和寫入合成一步：UPDATE coupons SET used_at = now() WHERE code = ? AND used_at IS NULL，影響的列數是 0，就表示別人先用掉了。關聯：補充 [[先查再做(Check-then-act)]]，那張講問題，這張講一種解法。例子 [[優惠券兌換]]，BK-87 就是改成這樣。
