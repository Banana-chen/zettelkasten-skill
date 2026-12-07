---
tags: [zettelkasten]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

壞訊息重試幾次都一樣失敗，沒有上限它就一直回到佇列前面，後面正常的訊息排不到。失敗是暫時的時候就不成立，例如對方服務剛好重啟，多等幾次就會過。
