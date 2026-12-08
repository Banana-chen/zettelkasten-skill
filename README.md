# 卡片盒筆記助理

讓 AI 幫你把工作、讀書時冒出來的想法存進 Obsidian，等你有空，再把值得的那幾則寫成筆記卡。

**你只需要記得一句話：「幫我記：……」。** 其他功能都是選配，用不到就不用。

---

## 每天：想到就說「幫我記」

```
你：幫我記：讀過的東西，闔上書說得出來才算記得。
AI：存好了：inbox/20260115-2130 說得出來才算記得.md
```

AI 把你的原話一字不改，存進 Obsidian 筆記資料夾裡的 `inbox/`，回你一行檔名就結束，不會問你問題。你回去做你的事。

只做這一步，就已經在用了。

## 有空時：把一則想法寫成卡

不是每則想法都要寫成卡。回頭看 `inbox/` 時，很多則會發現可以刪掉、可以先放著，或只跟某件工作有關。值得寫成卡的，是你想真正弄懂、以後還會用到的那幾則。

寫卡的規則只有三條：一張卡只寫一個想法、用自己的話寫、連到一張相關的舊卡並寫下為什麼有關。這就是「卡片盒筆記法」（Zettelkasten）。

### 第一步：想清楚（已經想清楚就跳過）

對 AI 說「陪我想：……」或「幫我整理 inbox」。

```
你：陪我想：讀過的東西，闔上書說得出來才算記得。
AI：寫下這句時，你剛遇到什麼事？（隨時說「先這樣」就停）
你：上週重讀一章覺得很熟，要講給同事聽時卻講不出來。
AI：為什麼講不出來就不算記得？什麼情況下不成立？
你：因為眼熟只是認得，不是記得。先這樣。
AI：你這次說的話：
    「讀過的東西，闔上書說得出來才算記得。」
    「上週重讀一章覺得很熟，要講給同事聽時卻講不出來。」
    「眼熟只是認得，不是記得。」
    可以拿去 Obsidian 寫成卡了：在最外層開一則新筆記，標題寫你想通的那句話。
    要把這些話存進 inbox 嗎？
你：好。
AI：存好了：inbox/20260117-2105 眼熟不等於記得.md
```

- 一次只問一題，一則想法最多三、四題。任何時候說「先這樣」，它就停下來，把你說過的話整理給你。
- 結束時它會問要不要把你的回答存進 `inbox/`。存的時候問題和回答成對放，過兩天回頭看還看得懂。
- 說「幫我整理 inbox」時，它一次拿一則給你看，問你這則要去哪；你說了它才搬或刪。
- 它會把你以前寫過的相關卡片拿出來給你看，問你有沒有關係。
- 它不會直接告訴你答案，也不會替你寫卡。AI 替你寫的筆記，記住的是 AI，不是你。

### 第二步：在 Obsidian 寫卡

1. 在筆記資料夾的最外層新增一則筆記。標題寫一句完整的話，說出你想通的事，例如「說得出來才算記得」，不要只寫「記憶」。
2. 內文用自己的話寫為什麼是這樣，加一個你遇過的例子。幾行就夠。
3. 在內文打 `[[` 加上一張相關舊卡的標題，連過去，旁邊寫一句為什麼有關。盒子裡還沒有相關的卡也沒關係。
4. 把用完的那則 `inbox/` 筆記刪掉。

存檔，這張卡就完成了。不用給 AI 檢查，也沒有審核。

## 想多做一點時（選配）

| 你想做的事 | 這樣說 |
|---|---|
| 收工時記下今天做了什麼 | 「收工了，今天做了……」（記進專案資料夾，跟卡片分開放） |
| 開始一件工作前，看看以前記過什麼 | 「我要開始做 X，先幫我複習相關的卡」 |
| 一個概念一直搞不清楚 | 「我搞不清楚 A 和 B 差在哪，陪我想」（它會拿你自己的卡來問你） |
| 想法、點子、工作擠成一團，不知從哪下手 | 「我卡住了……」 |
| 寫好的卡想聽聽意見 | `/banana-card-review 卡片標題`；後面加「挑戰」，它會專找反例（只給意見，不改你的卡，也沒有過不過關） |
| 看整個盒子的狀態：哪些卡沒連到別張、哪些連結壞了、`inbox/` 放多久了 | `/banana-box-health` |
| 同一個主題的卡多了，想做一張目錄卡（MOC）把它們串起來 | `/banana-box-health MOC 主題` |

用平常說話的方式說就好，不用一字不差。Codex 的指令開頭是 `$`，例如 `$banana-card-review`。

## 你的筆記資料夾會長這樣

Obsidian 把存筆記的資料夾叫做 **Vault**。用一陣子之後會長這樣：

```
你的 Vault/
├── 說得出來才算記得.md   ← 你寫的卡，都放最外層
├── MOC：某個主題.md      ← 目錄卡（選配），卡多了以後才需要
├── inbox/                ← 「幫我記」存的原話，和你回答過的問答
├── 點子/                 ← 想做的東西，整理 inbox 時可以搬過來
└── 某個專案/             ← 「收工了」時 AI 記下的工作紀錄
```

AI 只會寫 `inbox/` 和專案資料夾。最外層你寫的卡，它只讀不改；刪任何東西之前都會先問你。

`inbox/` 最好在一兩天內回頭看一次，決定每則要去哪：寫成卡、搬到 `點子/`、搬到專案資料夾、留著等答案，或刪掉。不是一兩天內就要寫成卡。

## 背後的四個技能

出問題、或要跟 AI 確認有沒有裝好時，會用到這些名字。四個都以 `banana-` 開頭，在 AI 工具裡打 `/banana` 就能看到全部：

| 技能 | 意思 | 負責 |
|---|---|---|
| `banana-note-keeper` | 記錄員 | 「幫我記」、「收工了」、開工前複習 |
| `banana-thinking-partner` | 提問夥伴 | 「陪我想」、「幫我整理 inbox」、「我卡住了」 |
| `banana-card-review` | 檢查一張卡 | `/banana-card-review 卡片標題`，只在你打指令時出現 |
| `banana-box-health` | 盒子健檢 | `/banana-box-health`，只在你打指令時出現 |

（有些 AI 工具不支援「只在打指令時出現」這個限制，`banana-card-review` 和 `banana-box-health` 可能會自己出來。）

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

> 請幫我把 `https://github.com/Banana-chen/zettelkasten-skill` 下載到我的電腦，然後把 `skills/` 底下的四個資料夾（`banana-note-keeper`、`banana-thinking-partner`、`banana-card-review`、`banana-box-health`）連結或複製到全域 skill 資料夾 `~/.agents/skills/`（Windows 為 `%USERPROFILE%\.agents\skills\`），四個放在同一層。如果我用的是 Claude Code，也請在 `~/.claude/skills/` 建好同樣四個連結。

它做完之後，**關掉 AI 助理再重開**，新技能才會被讀到。

### 第 4 步：告訴 AI 你的 Vault 在哪

重開之後，把這段話貼給它，角括號的部分換成第 1 步記下的位置：

> 我的 Obsidian 資料夾在 `＜你的 Vault 位置＞`，請幫我建好 `~/.config/zettelkasten/config.json`。不屬於卡片盒的資料夾（例如 `日記`、`私人`）也加進 `skip_dirs`。

### 第 5 步：試一句

> 幫我記：試試看這套筆記工具。

然後打開 Obsidian，`inbox/` 裡應該多了一個帶日期時間的檔案，內容就是你那句話。成功了。如果它沒有自動存進 `inbox/`，可以先問 AI「你現在看得到 `banana-note-keeper` 嗎？」確認第 3 步的資料夾有放對並重開工具。

### 常見問題

- **AI 一直問我問題，好累。** 說「先這樣」它就停。只說「幫我記」時它不該問任何問題；如果還是會追問，代表你裝的是舊版，照下面「之後怎麼更新」更新。
- **我叫 AI 幫我寫卡，它怎麼只存了我的話？** 這是刻意的。說「幫我寫成卡」「先幫我起草」時，它只把你的原話存進 `inbox/`，卡要你自己寫。想有人陪你把它想清楚，說「陪我想」。
- **每則都要寫成卡嗎？** 不用。大部分記下來的東西最後會被刪掉或一直放著，這很正常。
- **要裝 Python 嗎？** 不用。有的話 AI 搜你的卡會更快更準；沒有的話它改用內建的檔案搜尋。
- **AI 會不會改壞我的筆記？** 最外層的正式卡它只讀。它只寫 `inbox/` 和專案資料夾，刪任何東西之前都會先問你。想再加一道鎖，看下面「進階」裡的唯讀設定。
- **我可以用英文的 Obsidian、中文的卡嗎？** 可以。技能不管介面語言，也不限定你用什麼語言寫卡。
- **我已經有一個放了很多筆記的 Vault，可以直接用嗎？** 可以。第一次先打 `/banana-box-health` 看健康檢查，它會告訴你哪些卡還沒連起來、哪些連結是壞的，從那裡開始整理。
- **之後怎麼更新？**
  - 用 Claude Code Plugin 安裝的：會隨市場機制檢查更新，或打 `/plugin marketplace update`。
  - 用 `npx skills` 安裝的：執行 `npx skills update`。
  - 用終端機連結安裝的：執行 `git -C ~/zettelkasten-skill pull` 後重開工具。
  - 用「請 AI 幫你裝」安裝的：請 AI 幫你把 `https://github.com/Banana-chen/zettelkasten-skill` 更新到最新版（連結就 `git pull`，複製就重新覆蓋那四個資料夾），做完重開工具。
  - **從 1.x 升級到 2.0**：四個技能改名了（舊名是 `zk-capture`、`zk-think`、`zk-check`、`zk-box`），指令也跟著換成 `/banana-card-review` 和 `/banana-box-health`。用 Plugin 安裝的照上面更新就好。用連結或複製安裝的，更新後請 AI 幫你刪掉四個舊的 `zk-` 開頭的技能資料夾或連結，再照「第 3 步」裝一次，不然舊名字會留著、指到不存在的地方。
  - 從更早的單一 `SKILL.md` 版本升級也一樣：先刪掉舊的技能資料夾或連結，再照「第 3 步」裝一次。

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
for s in banana-note-keeper banana-thinking-partner banana-card-review banana-box-health; do
  ln -s ~/zettelkasten-skill/skills/$s ~/.agents/skills/$s
  ln -s ~/.agents/skills/$s ~/.claude/skills/$s   # 只有 Claude Code 需要這行
done
```

這四個技能是一組套件，必須放在同一層，因為其他三個會呼叫 `banana-box-health/scripts/zk.py`。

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
| `inbox` | 「幫我記」存檔的資料夾名字 |
| `stub_chars` | 最外層的卡內文少於這個字數，健檢時列為「短卡」 |
| `inbox_max_age_h` | `inbox/` 裡的筆記放超過這麼多小時，健檢時列為「逾期」 |
| `moc_min` | 互相連結的一群卡達到這個數量，健檢時提示可以寫目錄卡 |
| `example_cards` | （選填）自己 Vault 裡寫得好的卡片標題清單，`banana-card-review` 優先拿它們當對照 |
| `example_moc` | （選填）自己 Vault 裡的目錄卡標題，`banana-box-health` 優先拿它當對照 |

Vault 位置的優先順序：這次對話裡指定的 > 環境變數 `ZK_VAULT` > 設定檔的 `vault` > `~/Documents/Obsidian Vault`。`zk.py vault` 會印出目前用的是哪一個。

### 檔案

- `skills/<名稱>/SKILL.md`：四個技能的說明書，AI 讀的就是這些。
- `skills/banana-box-health/scripts/zk.py`：唯讀的輔助腳本，指令有 `vault`、`health`、`related`、`links`；`test_zk.py` 是它的自我檢查（`python3 -I test_zk.py`）。
- `evals/`：行為測試，目前用 Claude Code 的 `claude plugin eval` 執行；技能本身不綁定任何模型或工具。所有案例共用 `evals/fixtures/` 裡的虛構 Vault（一個虛構的借書網站專案「小書架」和一般的軟體概念卡）。`no-card-after-guided-turns` 跑之前先執行它的 `make-transcript.py`，產生載入了 `banana-thinking-partner` 的對話紀錄。
- `.claude-plugin/plugin.json` 與 `marketplace.json`：供 Claude Code Plugin 安裝、自動更新與 `claude plugin eval` 使用；手動連結安裝時用不到。

`banana-card-review` 的好卡範例和 `banana-box-health` 的目錄卡範例只是示意；想換成自己寫得好的卡，填進上面 `config.json` 的 `example_cards` 與 `example_moc` 即可，不用直接改 `SKILL.md`（之後 `git pull` 更新也不會衝突）。

</details>

## License

MIT
