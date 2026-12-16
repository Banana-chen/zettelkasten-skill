---
tags: [zettelkasten]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

收工了。今天在小書架處理 BK-110，到期提醒信會重複寄。原因是 mail-jobs 的訊息重送時，寄信 worker 沒檢查這封寄過沒有，重送一次就多寄一封。改成寄信前先查 mail_log 有沒有這封的 message_id，有就直接 ack 跳過；也就是說只要訊息可能送兩次，收的那邊就一定要自己認得出重複。重試間隔 1、2、4、8、16 分鐘沒動。程式在 src/mail/send-reminder.ts，mail_log 多了 message_id 欄位和唯一索引。明天還要部署到 staging 再觀察一天。vault 在 vault/。

Input files: vault/
