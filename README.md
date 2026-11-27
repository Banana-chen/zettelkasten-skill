# Zettelkasten 卡片盒筆記法助理

把你的 AI 變成一位**魯曼卡片盒（Zettelkasten）對話夥伴兼管理員**，陪你在 Obsidian 裡把學到的東西沉澱成「一卡一概念」的永久卡片。

AI 會幫你**問問題、找相關舊卡、檢查卡片有沒有盲點、做健檢與整理檔案**——但**不會替你寫思考**。永久卡上的每一句話、每一條連結理由、每一張索引卡（MOC）的路線，都由你用自己的話說出來，AI 負責照打。就算你請它先起草，草稿也只會放在 `inbox/`，等你一句一句確認「留、改、刪」之後，才會升級成正式卡片。

---

## 平常怎麼跟它對話？

裝好之後，直接用自然語言說話就可以了，不需要背指令：

| 你想做的事 | 直接這樣對 AI 說 |
|---|---|
| 突然想到一句話、一個靈感 | 「幫我記一下：……」（原樣存進 `inbox/`，30 秒結束不打斷你） |
| 沒時間想，先讓 AI 寫個草稿 | 「先幫我起草一張關於……的卡」（存成 `inbox/草稿 …`，之後再改寫成你的話） |
| 有空時整理收集到的靈感 | 「幫我整理 inbox」 |
| 剛讀完一篇文章／書、想寫成永久卡 | 「我剛讀完……，學到一個概念想寫成卡」（AI 最多問 3 個問題，陪你想清楚並連回舊卡） |
| 自己寫了一張卡，想請 AI 幫看 | 「幫我看一下《卡片名稱》這張卡，這樣寫站得住嗎？」 |
| 想知道卡片盒目前狀態 | 「幫我做一次卡片盒健檢」（找出孤兒卡、斷鏈、逾期 inbox、可以建 MOC 的主題） |
| 開始新任務或寫作前先複習 | 「我要開始寫／做 X，先幫我複習相關的卡」 |

---

## 開始使用（Windows + Codex 應用程式版）

### 準備工作
先安裝 [Obsidian](https://obsidian.md/) 並建立一個筆記庫（Vault），記下這個資料夾的位置（例如 `C:\Users\你的名字\Documents\Obsidian Vault`）。

### 步驟 1：安裝 Skill（免碰終端機）

**方法 A：直接請 Codex 幫你裝（最簡單）**
打開 Codex 應用程式，直接複製以下這段話貼給它：

> 請幫我把 `https://github.com/Banana-chen/zettelkasten-skill` 這個 repository 下載並安裝到我的使用者全域 skill 資料夾 `%USERPROFILE%\.agents\skills\zettelkasten`，確保裡面有 `SKILL.md`、`references/` 和 `scripts/`。

**方法 B：手動下載 ZIP**
1. 點擊這個頁面右上角綠色的 **`<> Code`** → **`Download ZIP`**。
2. 解壓縮後，把資料夾重新命名為 `zettelkasten`。
3. 打開檔案總管，在網址列輸入 `%USERPROFILE%\.agents\skills` 按 Enter（如果資料夾不存在就新建一個）。
4. 把 `zettelkasten` 整個資料夾放進去（確認裡面直接看得到 `SKILL.md`）。

### 步驟 2：重開 Codex
**完全關閉並重新開啟** Codex 應用程式，它就會自動載入新的 Skill。

### 步驟 3：告訴 Codex 你的 Obsidian 資料夾在哪裡
打開一個新對話，直接輸入 `$zettelkasten`（或直接用自然語言）對它說：

> 我的 Obsidian 資料夾在 `C:\Users\你的名字\Documents\Obsidian Vault`，請幫我建好 `~/.config/zettelkasten/config.json` 設定檔。裡面如果有我不屬於卡片盒的資料夾（例如 `日記`、`私人`），也幫我加進 `skip_dirs`。

這樣就完成了！以後你只要正常對話，或輸入 `$zettelkasten` 就能啟動它。

> **沒有裝 Python 也能用嗎？**
> 可以！這個 Skill 附帶了一個輔助健檢腳本（`scripts/zk.py`），電腦有裝 Python 3 時跑起來更快更準；就算沒裝 Python，AI 也會自動改用內建的檔案讀取與搜尋功能完成健檢和找舊卡，不需要另外安裝開發工具。

---

## 其他工具怎麼安裝

### Claude Code / Gemini CLI / Antigravity IDE（共用同一份，推薦）

```bash
git clone https://github.com/Banana-chen/zettelkasten-skill ~/.agents/skills/zettelkasten
ln -s ~/.agents/skills/zettelkasten ~/.claude/skills/zettelkasten
```

### 只用 Claude Code

```bash
git clone https://github.com/Banana-chen/zettelkasten-skill ~/.claude/skills/zettelkasten
```

### claude.ai 網頁版
前往右側 **Releases** 下載 `zettelkasten.skill`，在 claude.ai 的 **Settings → Capabilities → Skills** 上傳。
> 注意：網頁版無法直接讀寫你電腦裡的 Obsidian 資料夾，AI 會陪你對話並整理好卡片文字，由你手動複製貼進 Obsidian。

---

<details>
<summary><strong>進階設定與專案結構（給想自訂規則或開發者參考）</strong></summary>

### 設定檔：`~/.config/zettelkasten/config.json`（選填）

不需要修改任何程式碼即可自訂 Vault 路徑與規則。未建立設定檔時，預設使用 `~/Documents/Obsidian Vault`，並只排除 `.obsidian` 與 `.trash`。

```json
{
  "vault": "~/Documents/Obsidian Vault",
  "skip_dirs": ["private", "journal"],
  "inbox": "inbox",
  "stub_chars": 80,
  "inbox_max_age_h": 48,
  "moc_min": 6
}
```

- **Vault 路徑優先順序**：`--vault PATH` > 環境變數 `ZK_VAULT` > `config.json` 的 `"vault"` > `~/Documents/Obsidian Vault`。
- **專案筆記**：依當前工作區或對話脈絡動態對應 `<專案名>/`（首次建立新資料夾前會先確認）；非專案場景（讀書、日常學習）自動跳過。
- **範例**：`references/card-anatomy.md` 裡的具體範例取自作者真實 Vault，作為語氣與結構參考；等你累積幾張自己的好卡後，隨時可以換成你自己的範例。

### 檔案結構

- `SKILL.md`：五條跨分支硬規則、Vault 設定、路由表與快模式（捕捉／起草、專案筆記、回顧）。
- `references/writing-cards.md`：寫永久卡、處理 inbox、文獻筆記流程、寫前預覽確認門檻與筆記樣板。
- `references/review-and-challenge.md`：魯曼八大原則、檢查卡片與挑戰模式、好卡與還不是卡的真實範例。
- `references/health-and-moc.md`：卡片盒健檢分工與建立路線型 MOC 的對話流程與範例。
- `scripts/zk.py`：僅使用 Python 3 標準庫的唯讀工具，提供 `health`（盒檢）、`related`（找相關卡）、`links`（查雙向連結），支援 macOS / Linux / Windows（UTF-8）。

</details>

## License

MIT
