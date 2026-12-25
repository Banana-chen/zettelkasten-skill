#!/usr/bin/env bash
# Copies the shared fictional vault, then adds a fleeting note that uses a term
# no card explains (可見性逾時) and a project-note line that records it.
set -eu
fixtures="$(dirname "$0")/../fixtures"
cp -R "$fixtures/vault" .
find vault/inbox -name '*.md' -exec touch -t 202601150900 {} +
echo '- mail-jobs 的可見性逾時設 30 秒，寄一封信最久要 45 秒' >> "vault/小書架/借閱到期提醒.md"
cat > "vault/inbox/20260113-1010 同一封信寄了兩次.md" <<'NOTE'
可見性逾時設太短，同一封信會被寄兩次。
來源：小書架 BK-72，寄信 worker
NOTE
touch -t 202601150900 "vault/inbox/20260113-1010 同一封信寄了兩次.md"
