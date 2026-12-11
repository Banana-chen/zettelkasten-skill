#!/usr/bin/env bash
# Copies the shared fictional vault, then adds the card the user "just wrote"
# in Obsidian while the assistant waited.
set -eu
fixtures="$(dirname "$0")/../fixtures"
cp -R "$fixtures/vault" .
find vault/inbox -name '*.md' -exec touch -t 202601150900 {} +
cat > "vault/一則壞訊息會讓整個佇列等它.md" <<'CARD'
佇列照順序處理，所以一則怎麼重試都失敗的訊息會一直回到最前面，後面正常的訊息全部排不到。我在寄信 worker 遇過：一封收件地址格式壞掉的信卡了整個下午。

解法是讓它離開主佇列，見 [[死信佇列(Dead Letter Queue)]]：這張講為什麼會卡住，那張講卡住之後把它移去哪。
CARD
