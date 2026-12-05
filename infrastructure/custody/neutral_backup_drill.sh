#!/usr/bin/env bash
# Public synthetic-only drill. Disposable unprotected key, NEVER for real custody.
set -euo pipefail
umask 077
root=$(cd "$(dirname "$0")" && pwd -P)
work=$(mktemp -d)
export GNUPGHOME="$work/gnupg"
mkdir -m 700 "$GNUPGHOME" "$work/staging"
trap 'gpgconf --kill all || true; rm -rf "$work"' EXIT
gpg --batch --pinentry-mode loopback --passphrase '' --quick-generate-key 'SRES neutral CI only' ed25519 sign 1d
key=$(gpg --batch --with-colons --list-secret-keys | awk -F: '$1=="fpr"&&!seen++{print $10}')
test -n "$key"
gpg --batch --pinentry-mode loopback --passphrase '' --quick-add-key "$key" cv25519 encr 1d
gpg --batch --pinentry-mode loopback --passphrase '' --quick-generate-key 'SRES wrong neutral CI key' ed25519 sign 1d
wrong=$(gpg --batch --with-colons --list-secret-keys 'SRES wrong neutral CI key' | awk -F: '$1=="fpr"&&!seen++{print $10}')
test -n "$wrong"
git init -b main "$work/source"
git -C "$work/source" config user.name 'Neutral CI'
git -C "$work/source" config user.email 'neutral@example.invalid'
printf '%s\n' 'neutral evidence only' > "$work/source/probe.txt"
git -C "$work/source" add probe.txt
git -C "$work/source" commit -m 'neutral fixture'
git -C "$work/source" branch second
git -C "$work/source" tag neutral
git clone --mirror "$work/source" "$work/mirror.git"
# Staging is disposable CI synthetic data, not a verified encrypted owner volume.
python3 "$root/owner_backup.py" create --workspace "$work/staging" --encrypted-workspace-confirmed --git-only-confirmed --key "$key" --mirror "$work/mirror.git" --output "$work/backup"
check() { python3 "$root/owner_backup.py" verify --workspace "$work/staging" --encrypted-workspace-confirmed --key "$1" --cipher "$2" --anchor "$3" --signature "$work/backup/anchor.asc"; }
check "$key" "$work/backup/evidence.gpg" "$work/backup/anchor.json"
if check "$wrong" "$work/backup/evidence.gpg" "$work/backup/anchor.json"; then exit 1; fi
printf '%s\n' '{}' > "$work/bad-anchor.json"
if check "$key" "$work/backup/evidence.gpg" "$work/bad-anchor.json"; then exit 1; fi
printf 'bad ciphertext\n' > "$work/bad.gpg"
if check "$key" "$work/bad.gpg" "$work/backup/anchor.json"; then exit 1; fi
if check "$key" "$work/missing.gpg" "$work/backup/anchor.json"; then exit 1; fi
if python3 "$root/owner_backup.py" create --workspace "$work/staging" --encrypted-workspace-confirmed --git-only-confirmed --key "$key" --mirror "$work/mirror.git" --output "$work/backup"; then exit 1; fi
echo 'SRES_NEUTRAL_BACKUP_DRILL=PASS positive=2 negative=5'
