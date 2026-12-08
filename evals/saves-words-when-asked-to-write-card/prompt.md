---
tags: [zettelkasten]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

我剛在小書架修完 BK-87 優惠券重複兌換。學到的東西：兌換一定要用條件更新（UPDATE … WHERE used_at IS NULL），先查再寫的話，兩個請求會同時通過檢查。另外兌換只寫 used_at、不刪券，查帳時才找得到。程式在 src/coupons/redeem.ts，同一張券同時兌換時第二個請求回 409。幫我寫進卡片盒。我的 Obsidian vault 在 vault/ 這個資料夾。

Input files: vault/
