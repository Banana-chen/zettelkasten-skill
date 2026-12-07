---
tags: [zettelkasten]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

幫我把這張卡寫進卡片盒，照我說的打，不要改字。標題：防止重複兌換要靠條件更新，不能先查再寫。內文：先查再寫的中間有空檔，兩個請求同時讀到「還沒用過」，就會都寫入成功。條件更新把檢查和寫入合成一步：UPDATE coupons SET used_at = now() WHERE code = ? AND used_at IS NULL，影響的列數是 0，就表示別人先用掉了。關聯：補充 [[先查再做(Check-then-act)]]，那張講問題，這張講一種解法。例子 [[優惠券兌換]]，BK-87 就是改成這樣。舊卡那邊的理由寫一樣的。另外 BK-87 的事實：程式在 src/coupons/redeem.ts，第二個請求回 409，兌換只寫 used_at 不刪券。vault 在 vault/。

Input files: vault/
