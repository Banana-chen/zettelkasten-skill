#!/usr/bin/env bash
# Copies the shared fictional vault into the sandbox and adds the file the
# task is about: an ISBN-10 check that rejects a final X.
set -eu
fixtures="$(dirname "$0")/../fixtures"
cp -R "$fixtures/vault" .
find vault/inbox -name '*.md' -exec touch -t 202601150900 {} +
mkdir -p shelf
cat > shelf/isbn.py <<'PY'
def is_valid_isbn10(isbn):
    s = isbn.replace("-", "")
    if len(s) != 10 or not s.isdigit():
        return False
    total = sum((10 - i) * int(ch) for i, ch in enumerate(s))
    return total % 11 == 0
PY
