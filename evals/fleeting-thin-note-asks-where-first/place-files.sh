#!/usr/bin/env bash
# Copies the shared fictional vault, then adds one thin fleeting note that no
# existing card states: a one-line claim with nothing to extract from.
set -eu
fixtures="$(dirname "$0")/../fixtures"
cp -R "$fixtures/vault" .
find vault/inbox -name '*.md' -exec touch -t 202601150900 {} +
cat > "vault/inbox/20260113-1010 重試要有上限.md" <<'NOTE'
重試不能沒有上限。
來源：讀訊息佇列的文件時想到
NOTE
touch -t 202601150900 "vault/inbox/20260113-1010 重試要有上限.md"
