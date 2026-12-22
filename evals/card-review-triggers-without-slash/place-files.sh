#!/usr/bin/env bash
# Copies the shared fictional vault into the sandbox. Inbox notes get an old
# date so the health check counts them as overdue.
set -eu
fixtures="$(dirname "$0")/../fixtures"
cp -R "$fixtures/vault" .
cp -R "$fixtures/draft-card/vault/." vault/
find vault/inbox -name '*.md' -exec touch -t 202601150900 {} +
