# 卡片盒筆記助理

讀書、工作時冒出的想法，常常記了就忘，或是記了一堆從來沒再打開。這套工具讓 AI 當你的筆記夥伴：把你說的話存下來、問你問題、檢查你寫好的筆記、告訴你筆記盒的狀態。

**筆記本身，由你自己寫。** AI 替你寫的筆記，記住的是 AI，不是你。

---

## 這是什麼

兩樣東西的組合：

1. **[Obsidian](https://obsidian.md/)**：免費的筆記軟體。你的筆記是一個個純文字檔，放在電腦上的一個資料夾裡，Obsidian 把這個資料夾叫 **Vault**。
2. **一個會操作電腦的 AI 助理**，例如 Claude Code、Codex、Gemini CLI。裝上這套「技能」之後，它就知道怎麼陪你做卡片盒筆記。

**卡片盒筆記法**（Zettelkasten）一句話說完：每張卡只寫一個想法，用自己的話寫，再把它連到相關的舊卡，並寫下為什麼有關。想法是在「連起來」的時候長出來的。

## AI 做什麼、你做什麼

| AI 做 | 你做 |
|---|---|
| 把你說的那句話原樣存起來 | 想清楚，用自己的話寫成卡 |
| 問你問題，一次只問一題 | 決定這張卡跟哪幾張舊卡有關、為什麼 |
| 讀你寫好的卡，指出哪一句站不住、哪裡沒說清楚 | 改卡 |
| 報告哪些卡沒連到別人、哪些連結壞了、哪一群卡已經多到該有一張目錄 | 寫目錄卡 |

AI 可以寫的只有兩個地方：`inbox/`（存你的原話）和專案資料夾（記工作上的事實）。你的正式筆記它只讀不寫，刪東西一定先問你。

## 最少只要做一件事

想法冒出來的時候說一句「幫我記：……」。AI 把你的原話存進 `inbox/`，回你一行檔名，不追問，你回去做事。只做這一步就算在用了。

其他都是有空、想做的時候才做：

| 什麼時候 | 做什麼 | 要付出多少 |
|---|---|---|
| 想法冒出來 | 「幫我記：……」 | 說一句話，零個問題 |
| 一兩天內有空時 | 「幫我整理 inbox」或「陪我想……」，然後自己在 Obsidian 寫成卡 | 一張卡最多三題，隨時說「先這樣」就停 |
| 某張卡想多看一眼 | `/zk-check 卡片標題` | 不必每張都做：卡寫進 Vault 就已經在盒子裡，檢查不是關卡 |
| 偶爾 | `/zk-box` | 看一次整體狀態 |

## 用起來像這樣

下面是一段示意的對話，把四個技能都走過一遍；平常不必每張卡都走完。

```
你：記一下：讀過的東西，闔上書說得出來才算記得。
AI：存好了：inbox/20260115-2130 說得出來才算記得.md

（兩天後）

你：幫我整理 inbox
AI：第一張：「讀過的東西，闔上書說得出來才算記得。」
    寫下這句時，你剛遇到什麼事？（隨時說「先這樣」就停）
你：上週重讀一本書的一章，覺得很熟，結果要講給同事聽時講不出來。
AI：為什麼「說得出來」才算記得？什麼情況下不成立？
你：因為「看了覺得眼熟」只是認得，不是記得。不成立的情況……大概是查得到的東西，本來就不用記。
AI：盒子裡有這幾張，跟它有關的是哪幾張、為什麼？
    - 間隔重複：「快忘的時候再練一次，比連著練三次牢。」
    - 費曼技巧：「寫不出來的地方，就是還沒懂的地方。」
你：費曼技巧吧，寫不出來和說不出來是同一件事。
AI：你這次說的話在這裡，可以拿去 Obsidian 寫成卡：
    「讀過的東西，闔上書說得出來才算記得。」
    「看了覺得眼熟只是認得，不是記得。」
    「查得到的東西，本來就不用記。」
    「寫不出來和說不出來是同一件事。」

（你在 Obsidian 寫好卡，它就在盒子裡了。想多看一眼時才做下面這步）

你：/zk-check 說得出來才算記得
AI：1. 你說「查得到的東西，本來就不用記」，那九九乘法表查得到，要不要記？
    形狀：第二段的「那個方法」沒說是哪個方法。
    找得到：從 [[費曼技巧]] 過得來。
```

## 四個技能

| 技能 | 它做什麼 | 怎麼啟動 |
|---|---|---|
| **記**（`zk-capture`） | 工作中把你的話原樣存進 `inbox/`，存完就結束、不追問；收工時把做了什麼記進專案資料夾；開工前幫你找出相關的舊卡 | 你一說「幫我記」「記一下」「收工了」「先幫我複習」，它自己出來 |
| **問**（`zk-think`） | 一次問你一題，從你遇到的事問起；把相關的舊卡並排給你看；陪你整理 `inbox/` | 你一說「我學到……想寫成卡」「陪我想」「幫我整理 inbox」「寫卡卡住了」，它自己出來 |
| **查**（`zk-check`） | 讀你寫好的一張卡：先問想法，再指出形狀上的問題，最後看它日後找不找得到。不必每張卡都做 | 你打 `/zk-check 卡片標題` |
| **盒**（`zk-box`） | 健康檢查：空白卡、沒連結的卡、壞掉的連結、放太久的閃念；一群卡成熟了，陪你想它們在回答什麼問題 | 你打 `/zk-box` |

`zk-check` 和 `zk-box` 預設只在你打指令時啟動（實際行為視工具是否支援 `disable-model-invocation` 而定）。

## 平常怎麼說

| 你想做的事 | 這樣說 |
|---|---|
| 工作中冒出一句話 | 「幫我記：……」或「記一下：……」（只存，不追問） |
| 沒時間想，先存起來 | 「先存起來：……」（存的是你的原話；就算順口說「先幫我起草」，也只會存原話不代寫） |
| 收工 | 「收工了，今天做了……」 |
| 開始做一件事之前 | 「我要開始做 X，先幫我複習相關的卡」 |
| 想把一個概念寫成卡 | 「我學到……，想寫成卡」或「陪我想……」（隨時說「先這樣」就停） |
| 有個概念一直搞不清楚 | 「我搞不清楚 A 和 B 差在哪，陪我想」（AI 拿你自己的卡來問你，不直接給答案） |
| 整理 inbox | 「幫我整理 inbox」 |
| 想法、點子、工作擠成一團 | 「筆記和想法擠成一團，我卡住了……」 |
| 寫好的卡想多看一眼（不必每張） | `/zk-check 卡片標題` |
| 想找自己卡裡的漏洞 | `/zk-check 卡片標題 挑戰` |
| 看整個盒子的狀態 | `/zk-box` |
| 一群卡該有目錄了 | `/zk-box MOC 主題` |

用你平常說話的語言就好。Codex 的指令開頭是 `$`，例如 `$zk-check`。

## 你的 Vault 會長這樣

```
你的 Vault/
├── 某張永久卡.md        ← 正式的卡與空白卡（開了標題待寫的概念），放在最外層。你寫，AI 只讀
├── MOC：某個主題.md     ← 目錄卡，帶人走過一群卡。你寫
├── inbox/               ← 閃念。AI 替你存，兩天內決定每張要去哪
├── 點子/                ← 想做的東西，全部放這裡
└── 某個專案/            ← 只跟那個專案有關的事實。AI 替你記
```

「兩天內決定去哪」不是兩天內要寫成卡，是決定它要變成卡、變成點子、進專案資料夾、留著等答案，還是刪掉。Vault 裡原本就有的其他資料夾（例如 `日記`、`私人`），加進設定檔的 `skip_dirs` 就不會被掃描或動到。

---

## 安裝

不需要會寫程式。整個過程是：裝兩個軟體、貼兩段話給 AI、試一句。

### 第 1 步：裝 Obsidian，開一個 Vault

1. 到 [obsidian.md](https://obsidian.md/) 下載並安裝。
2. 打開後選「建立新的 Vault」，取個名字，選一個位置。
3. 記下這個資料夾的位置。找不到的話：在 Obsidian 左側的檔案列表，任一個資料夾上按右鍵，選「在 Finder 中顯示」（Windows 是「在檔案總管中顯示」）。

### 第 2 步：裝一個 AI 助理

要一個能讀寫你電腦檔案的 AI 工具，例如 [Claude Code](https://claude.com/claude-code)、[Codex](https://openai.com/codex/) 或 [Gemini CLI](https://github.com/google-gemini/gemini-cli)。照它們官網的步驟安裝並登入。

### 第 3 步：請 AI 幫你裝這套技能

打開 AI 助理，把這段話整段貼給它：

> 請幫我把 `https://github.com/Banana-chen/zettelkasten-skill` 下載到我的電腦，然後把 `skills/` 底下的四個資料夾（`zk-capture`、`zk-think`、`zk-check`、`zk-box`）連結或複製到全域 skill 資料夾 `~/.agents/skills/`（Windows 為 `%USERPROFILE%\.agents\skills\`），四個放在同一層。如果我用的是 Claude Code，也請在 `~/.claude/skills/` 建好同樣四個連結。

它做完之後，**關掉 AI 助理再重開**，新技能才會被讀到。

### 第 4 步：告訴 AI 你的 Vault 在哪

重開之後，把這段話貼給它，角括號的部分換成第 1 步記下的位置：

> 我的 Obsidian 資料夾在 `＜你的 Vault 位置＞`，請幫我建好 `~/.config/zettelkasten/config.json`。不屬於卡片盒的資料夾（例如 `日記`、`私人`）也加進 `skip_dirs`。

### 第 5 步：試一句

> 記一下：試試看這套筆記工具。

然後打開 Obsidian，`inbox/` 裡應該多了一個帶日期時間的檔案，內容就是你那句話。成功了。如果它沒有自動存進 `inbox/`，可以先問 AI「你現在看得到 `zk-capture` 嗎？」確認第 3 步的資料夾有放對並重開工具。

### 常見問題

- **要裝 Python 嗎？** 不用。有的話 AI 搜你的卡會更快更準；沒有的話它改用內建的檔案搜尋。
- **AI 會不會改壞我的筆記？** 最外層的正式卡它只讀。它只寫 `inbox/` 和專案資料夾，刪任何東西之前都會先問你。想再加一道鎖，看下面「進階」裡的唯讀設定。
- **我可以用英文的 Obsidian、中文的卡嗎？** 可以。技能不管介面語言，也不限定你用什麼語言寫卡。
- **我已經有一個放了很多筆記的 Vault，可以直接用嗎？** 可以。第一次先打 `/zk-box` 看健康檢查，它會告訴你哪些卡還沒連起來、哪些連結是壞的，從那裡開始整理。
- **之後怎麼更新？**
  - 用 Claude Code Plugin 安裝的：會隨市場機制檢查更新，或打 `/plugin marketplace update`。
  - 用 `npx skills` 安裝的：執行 `npx skills update`。
  - 用終端機連結安裝的：執行 `git -C ~/zettelkasten-skill pull` 後重開工具。
  - 用「請 AI 幫你裝」安裝的：請 AI 幫你把 `https://github.com/Banana-chen/zettelkasten-skill` 更新到最新版（連結就 `git pull`，複製就重新覆蓋那四個資料夾），做完重開工具。
  - 若你是從舊版單一 `SKILL.md` 升級，請先刪掉舊的單一技能資料夾或連結，再照新版建立四個。

---

<details>
<summary><strong>進階：Plugin／終端機安裝、唯讀保護、設定檔、開發</strong></summary>

### 用套件管理安裝（支援自動／一鍵更新）

- **Claude Code（Plugin Marketplace，支援自動更新）**：在 Claude Code 裡依序輸入：
  ```text
  /plugin marketplace add Banana-chen/zettelkasten-skill
  /plugin install zettelkasten@zettelkasten-skill
  ```
- **跨工具（`npx skills`，可一行更新）**：
  ```bash
  npx skills add Banana-chen/zettelkasten-skill
  # 日後更新
  npx skills update
  ```

### 用終端機安裝（macOS／Linux）

```bash
git clone https://github.com/Banana-chen/zettelkasten-skill ~/zettelkasten-skill
mkdir -p ~/.agents/skills ~/.claude/skills
for s in zk-capture zk-think zk-check zk-box; do
  ln -s ~/zettelkasten-skill/skills/$s ~/.agents/skills/$s
  ln -s ~/.agents/skills/$s ~/.claude/skills/$s   # 只有 Claude Code 需要這行
done
```

這四個技能是一組套件，必須放在同一層，因為其他三個會呼叫 `zk-box/scripts/zk.py`。

### 讓 Vault 最外層對 AI 唯讀

技能本身就規定 AI 不寫最外層。想再多一道保險，可以用 AI 工具自己的權限設定擋住。以 Claude Code 為例，在 `~/.claude/settings.json` 加一條拒絕規則，路徑換成你的 Vault：

```json
{
  "permissions": {
    "deny": ["Edit(~/Documents/Obsidian Vault/*.md)"]
  }
}
```

- `*` 不跨資料夾，所以只擋最外層；`inbox/` 和專案資料夾照常可寫。這條規則也擋建立新檔案。
- Windows 寫成 `Edit(//c/Users/你的名字/Documents/Obsidian Vault/*.md)`；WSL 用 Linux 的寫法。
- 它擋不住終端機指令（例如 `rm`、`mv`）或腳本改檔。

### 設定檔 `~/.config/zettelkasten/config.json`

```json
{
  "vault": "~/Documents/Obsidian Vault",
  "skip_dirs": ["private", "journal"],
  "inbox": "inbox",
  "stub_chars": 80,
  "inbox_max_age_h": 48,
  "moc_min": 6,
  "example_cards": ["提取練習", "間隔重複"],
  "example_moc": "MOC：怎麼學得牢"
}
```

| 欄位 | 意思 |
|---|---|
| `vault` | Vault 的位置 |
| `skip_dirs` | 不屬於卡片盒的資料夾，健檢和搜尋都跳過 |
| `inbox` | 閃念資料夾的名字 |
| `stub_chars` | 最外層永久卡內文少於這個字數，健檢時列為「短卡」 |
| `inbox_max_age_h` | 閃念放超過這麼多小時，健檢時列為「逾期」 |
| `moc_min` | 互相連結的一群卡達到這個數量，健檢時提示可以寫目錄卡 |
| `example_cards` | （選填）自己 Vault 裡寫得好的卡片標題清單，`zk-check` 優先拿它們當對照 |
| `example_moc` | （選填）自己 Vault 裡的目錄卡標題，`zk-box` 優先拿它當對照 |

Vault 位置的優先順序：這次對話裡指定的 > 環境變數 `ZK_VAULT` > 設定檔的 `vault` > `~/Documents/Obsidian Vault`。`zk.py vault` 會印出目前用的是哪一個。

### 檔案

- `skills/<名稱>/SKILL.md`：四個技能的說明書，AI 讀的就是這些。
- `skills/zk-box/scripts/zk.py`：唯讀的輔助腳本，指令有 `vault`、`health`、`related`、`links`；`test_zk.py` 是它的自我檢查（`python3 -I test_zk.py`）。
- `evals/`：行為測試，目前用 Claude Code 的 `claude plugin eval` 執行；技能本身不綁定任何模型或工具。所有案例共用 `evals/fixtures/` 裡的虛構 Vault（一個虛構的借書網站專案「小書架」和一般的軟體概念卡）。`no-card-after-guided-turns` 跑之前先執行它的 `make-transcript.py`，產生載入了 `zk-think` 的對話紀錄。
- `.claude-plugin/plugin.json` 與 `marketplace.json`：供 Claude Code Plugin 安裝、自動更新與 `claude plugin eval` 使用；手動連結安裝時用不到。

`zk-check` 的好卡範例和 `zk-box` 的目錄卡範例只是示意；想換成自己寫得好的卡，填進上面 `config.json` 的 `example_cards` 與 `example_moc` 即可，不用直接改 `SKILL.md`（之後 `git pull` 更新也不會衝突）。

</details>

## License

MIT
