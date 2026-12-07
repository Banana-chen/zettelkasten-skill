---
tags: [zettelkasten]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

收工了。今天在小書架把 BK-103 修掉：搜尋書名時，關鍵字裡的全形空白沒被當成分隔，「台灣　歷史」查不到東西。改成查詢前先把全形空白換成半形。程式在 src/search/normalize-query.ts。沒有什麼概念值得開卡，記一下事實就好。vault 在 vault/。

Input files: vault/
