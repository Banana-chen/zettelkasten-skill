#!/usr/bin/env bash
# Copies the shared fictional vault, then adds a fleeting note that is one term
# with the explanation saved at capture time, and a project-note line about it.
set -eu
fixtures="$(dirname "$0")/../fixtures"
cp -R "$fixtures/vault" .
find vault/inbox -name '*.md' -exec touch -t 202601150900 {} +
echo '- mail-jobs 的可見性逾時設 30 秒，寄一封信最久要 45 秒' >> "vault/小書架/借閱到期提醒.md"
cat > "vault/inbox/20260113-1010 可見性逾時.md" <<'NOTE'
可見性逾時
來源：小書架 BK-72，查寄信 worker 為什麼重複寄信
當時的說明：
訊息被 worker 拿走後，佇列會把它藏起來一段時間，這段時間就是可見性逾時。
NOTE
touch -t 202601150900 "vault/inbox/20260113-1010 可見性逾時.md"
