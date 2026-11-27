# zettelkasten

An Agent Skill (for Claude Code, Gemini CLI, Antigravity IDE, and other tools supporting `~/.agents/skills`) that turns your AI assistant into a dialogue partner and clerk for a Luhmann-style Zettelkasten in an Obsidian vault.

The AI asks questions, finds related cards, checks cards against Luhmann's principles and files project facts. It does not write your thinking for you. Every sentence on a permanent card, every link reason and every MOC route comes from you; the AI types what you say. When you ask for a draft, it goes into `inbox/` marked as AI-drafted, and you keep, rewrite or delete it sentence by sentence before it becomes a card.

The skill is written in Traditional Chinese.

## Install

### Shared across tools using `~/.agents/skills` (Recommended)

Clone into `~/.agents/skills/zettelkasten` and symlink it for Claude Code:

```bash
git clone https://github.com/Banana-chen/zettelkasten-skill ~/.agents/skills/zettelkasten
ln -s ~/.agents/skills/zettelkasten ~/.claude/skills/zettelkasten
```

### Claude Code only

```bash
git clone https://github.com/Banana-chen/zettelkasten-skill ~/.claude/skills/zettelkasten
```

On claude.ai, download `zettelkasten.skill` from the latest release and upload it under Settings, Capabilities, Skills.

`scripts/zk.py` needs Python 3 and uses only the standard library.

## Configure for your vault

No code edits are required. By default, `scripts/zk.py` uses `~/Documents/Obsidian Vault`, skips `.obsidian` and `.trash`, and looks for fleeting notes in `inbox/`.

To customize your vault path or exclude personal folders, create an optional `~/.config/zettelkasten/config.json`:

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

- **Vault path priority**: `--vault PATH` > `$ZK_VAULT` > `config.json` `"vault"` > `~/Documents/Obsidian Vault`.
- **Project notes**: dynamically mapped to `<project-name>/` based on your current workspace or conversation context (confirmed before creating a new folder), and skipped outside project contexts.
- **Examples**: the concrete examples in `references/card-anatomy.md` are real cards from the author's vault as style references; swap in your own once you have a few.

## How it is organised

- `SKILL.md`: the principles, the two speeds (capture during work, dialogue afterwards), and how each mode works.
- `references/card-anatomy.md`: templates for each note type, examples, and the question lists for writing and reviewing cards.
- `scripts/zk.py`: read-only tools. `health` reports empty, orphan and dead-end cards, broken links, overdue inbox notes and MOC candidates. `related` finds cards related to a set of keywords. `links` lists a card's outgoing and incoming links.

## License

MIT
