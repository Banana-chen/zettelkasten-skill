# zettelkasten

A Claude Code skill that makes Claude a dialogue partner and clerk for a Luhmann-style Zettelkasten in an Obsidian vault.

Claude asks questions, finds related cards, checks cards against Luhmann's principles and files project facts. It does not write your thinking for you. Every sentence on a permanent card, every link reason and every MOC route comes from you; Claude types what you say. When you ask for a draft, it goes into `inbox/` marked as Claude's, and you keep, rewrite or delete it sentence by sentence before it becomes a card.

The skill is written in Traditional Chinese and was built for one person's vault and project.

## Install

Clone into your Claude Code skills folder:

```
git clone https://github.com/Banana-chen/zettelkasten-skill ~/.claude/skills/zettelkasten
```

On claude.ai, download `zettelkasten.skill` from the latest release and upload it under Settings, Capabilities, Skills.

`scripts/zk.py` needs Python 3 and uses only the standard library.

## Adapt it to your vault

- The vault path defaults to `~/Documents/Obsidian Vault`. Change it in `SKILL.md` and in `DEFAULT_VAULT` in `scripts/zk.py`.
- Project notes go in a folder per project. The skill uses `Detective3/`; rename it to your project.
- `scripts/zk.py` skips the folders listed in `SKIP_DIRS`. Replace them with the folders in your vault that are not part of the card box.
- The examples in `references/card-anatomy.md` are real cards from the author's vault. Swap in your own once you have a few.

## How it is organised

- `SKILL.md`: the principles, the two speeds (capture during work, dialogue afterwards), and how each mode works.
- `references/card-anatomy.md`: templates for each note type, examples, and the question lists for writing and reviewing cards.
- `scripts/zk.py`: read-only tools. `health` reports empty, orphan and dead-end cards, broken links, overdue inbox notes and MOC candidates. `related` finds cards related to a set of keywords. `links` lists a card's outgoing and incoming links.

## License

MIT
