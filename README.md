# zettelkasten

A Claude Code skill that makes Claude a dialogue partner and clerk for a Luhmann-style Zettelkasten in an Obsidian vault. Claude asks questions, finds related cards, checks cards against the principles and files project facts. Every sentence on a permanent card, every link reason and every MOC route comes from the user.

Written in Traditional Chinese, for one person's vault and project. Adapt the paths and the project folder (`Detective3/`) to your own.

## Install

Copy the folder into `~/.claude/skills/zettelkasten`, or install `zettelkasten.skill` from the latest release.

```
git clone https://github.com/Banana-chen/zettelkasten-skill ~/.claude/skills/zettelkasten
```

## Contents

- `SKILL.md`: the principles, the two speeds, and how each mode works.
- `references/card-anatomy.md`: card templates, examples and the question lists.
- `scripts/zk.py`: read-only vault health check, related-card search and link listing (Python standard library only).
