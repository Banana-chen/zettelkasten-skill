# Zettelkasten 卡片盒筆記法助理

四個 Agent Skill，陪你在 Obsidian 裡經營魯曼卡片盒（Zettelkasten）。

**卡由你寫。** AI 幫你存下工作中冒出的一句話、問你問題、檢查你寫好的卡、報告卡片盒的狀態；永久卡、連結理由和索引卡（MOC）都由你在 Obsidian 親手寫。用自己的話寫出來，才是理解發生的地方。

---

## 四個 Skill

| Skill | 什麼時候 | 它做什麼 | 它會寫進 Vault 的 |
|---|---|---|---|
| `zk-capture` 記 | 工作中、收工、開工前 | 原樣存下你的一句話；記專案事實；開工前找出相關舊卡和你還沒寫的空白卡 | `inbox/` 閃念、`<專案名>/` 專案筆記 |
| `zk-think` 問 | 想寫卡、整理 inbox、卡住時 | 一次一題，從具體經驗問起；把相關筆記並排給你看；你問才給切法 | 只做你說出口的搬移和刪除 |
| `zk-check` 查 | 你寫完一張卡之後 | 先問想法、再列形狀，驗收它入盒了沒有，問用完的閃念要不要刪 | 只刪你同意刪的閃念 |
| `zk-box` 盒 | 偶爾 | 健檢報告；陪你想一組卡在回答什麼問題 | 不寫 |

`zk-capture` 和 `zk-think` 會在你自然說話時自己啟動；`zk-check` 和 `zk-box` 只在你打指令時啟動。

## 平常怎麼說

| 你想做的事 | 這樣說 |
|---|---|
| 工作中冒出一句話 | 「記一下：……」 |
| 沒時間想，先存起來 | 「先幫我起草一張關於……的卡」（存的是你的原話，之後再寫） |
| 收工 | 「收工了，今天做了……」 |
| 開始一件事前 | 「我要開始做 X，先幫我複習」 |
| 想把一個概念寫成卡 | 「我學到……，想寫成卡」 |
| 整理 inbox | 「幫我整理 inbox」 |
| 想法、點子、工作擠成一團 | 「我卡住了，……」 |
| 寫完一張卡 | `/zk-check 卡片標題`，或 `/zk-check 卡片標題 挑戰` |
| 看卡片盒的狀態 | `/zk-box`，或 `/zk-box MOC 主題` |

Codex 的指令前綴是 `$`，例如 `$zk-check`。

---

## 安裝

適用於支援 Agent Skills 的本機工具（Codex、Claude Code、Gemini CLI、Antigravity IDE 等）。四個資料夾要放在**同一層**，因為其他三個會用到 `zk-box/scripts/zk.py`。

### 準備
先安裝 [Obsidian](https://obsidian.md/) 並建立一個 Vault，記下資料夾位置。

### 方法 A：請 AI 幫你裝（Windows／macOS 通用）
把這段話貼給你的 AI 工具：

> 請幫我把 `https://github.com/Banana-chen/zettelkasten-skill` 下載到我的電腦，然後把 `skills/` 底下的四個資料夾（`zk-capture`、`zk-think`、`zk-check`、`zk-box`）連結或複製到全域 skill 資料夾 `~/.agents/skills/`（Windows 為 `%USERPROFILE%\.agents\skills\`），四個放在同一層。如果我用的是 Claude Code，也請在 `~/.claude/skills/` 建好同樣四個連結。

### 方法 B：終端機

```bash
git clone https://github.com/Banana-chen/zettelkasten-skill ~/zettelkasten-skill
mkdir -p ~/.agents/skills ~/.claude/skills
for s in zk-capture zk-think zk-check zk-box; do
  ln -s ~/zettelkasten-skill/skills/$s ~/.agents/skills/$s
  ln -s ~/.agents/skills/$s ~/.claude/skills/$s   # 只有 Claude Code 需要這行
done
```

### 設定 Vault 路徑
重開工具後說：

> 我的 Obsidian 資料夾在 `＜你的 Vault 路徑＞`，請幫我建好 `~/.config/zettelkasten/config.json`。不屬於卡片盒的資料夾（例如 `日記`、`私人`）也加進 `skip_dirs`。

> **沒有 Python 也能用。** `zk.py` 只用 Python 3 標準庫，有 Python 時更快更準；沒有時 AI 會改用內建的檔案讀取與搜尋。

### 選配：讓 Vault 根目錄對 AI 唯讀
Skill 本身就規定 AI 不寫根目錄。想再多一道保險，可以用工具自己的權限設定擋住根目錄。以 Claude Code 為例，在 `~/.claude/settings.json` 加一條拒絕規則，換成你的 Vault 路徑：

```json
{
  "permissions": {
    "deny": ["Edit(~/Documents/Obsidian Vault/*.md)"]
  }
}
```

- `*` 不跨資料夾，所以只擋根目錄，`inbox/` 和專案資料夾照常可寫。這條規則也涵蓋建立新檔案。
- Windows 寫成 `Edit(//c/Users/你的名字/Documents/Obsidian Vault/*.md)`；WSL 用 Linux 的寫法。
- 它擋不住透過終端機指令（例如 `rm`、`mv`）或腳本改檔。

---

<details>
<summary><strong>進階設定與開發</strong></summary>

### 設定檔：`~/.config/zettelkasten/config.json`（選填）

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

Vault 路徑優先順序：這次對話指定的 > 環境變數 `ZK_VAULT` > `config.json` 的 `"vault"` > `~/Documents/Obsidian Vault`。`zk.py vault` 會印出目前用的路徑。

### Vault 結構

- 根目錄：永久卡與 `MOC：…` 索引卡，由你寫。
- `inbox/`：閃念，兩天內決定去處（寫成卡、變成點子、進專案筆記、留著等答案、刪掉）。
- `點子/`：想做的東西，都放在這一個資料夾。
- `<專案名>/`：只對單一專案有意義的事實。

### 檔案

- `skills/<名稱>/SKILL.md`：四個 skill。
- `skills/zk-box/scripts/zk.py`：唯讀的輔助腳本，指令有 `vault`、`health`、`related`、`links`；`test_zk.py` 是它的自我檢查（`python3 -I test_zk.py`）。
- `evals/`：行為測試的案例，目前用 Claude Code 的 `claude plugin eval` 執行；skill 本身不綁定任何模型或工具。所有案例共用 `evals/fixtures/` 裡的虛構 Vault（一個虛構的借書網站專案「小書架」和一般的軟體概念卡）。`no-card-after-guided-turns` 跑之前先執行它的 `make-transcript.py`，產生載入了 `zk-think` 的對話紀錄。
- `.claude-plugin/plugin.json`：只為了讓 `claude plugin eval` 認得這個 repo；用連結安裝時用不到。

`zk-check` 的好卡範例和 `zk-box` 的 MOC 範例只是示意，換成你自己寫得好的卡，對照最有效。

</details>

## License

MIT
