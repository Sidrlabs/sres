# Owner-local custody setup — Arch Linux

Candidate; no owner-machine installation or key generation has been performed. The operator must execute this locally, not in ChatGPT/Codex or public CI with real data. Never give an agent a signing key, secret passphrase, or owner credential. The procedure is Git-only; external/LFS objects, submodules, uncommitted files, PR metadata, repository settings, and absent/deleted refs are NOT covered. Verify coverage privately or stop. See E1_CUSTODY_R1.md. Existing neutral bootstrap can be used for a bounded owner drill; no restricted experiments or actual public anchor authorized.

## 1. Dependencies and workspace

Arch Linux packages: `sudo pacman -S --needed git python gnupg` (use normal full-system update practice, no partial upgrade). See https://wiki.archlinux.org/title/GnuPG. Run remaining commands as normal user, not root. Use an existing mounted encrypted volume (LUKS or equivalent), owner-only folder, outside public checkout. We do not format disks or assume HOME encryption. Inspect with lsblk -f and findmnt; a mapped device alone is not a proof of encryption. Choose actual encrypted path; the placeholder below is not automatically created.

```bash
umask 077
export GPG_TTY="$(tty)"
export WORK=/path/to/your/mounted/encrypted/owner-workspace
test -d "$WORK" || exit 1
chmod 700 "$WORK"
mkdir -p -m 700 "$WORK/gnupg" "$WORK/staging"
export GNUPGHOME="$WORK/gnupg"
gpg --full-generate-key
gpg --list-secret-keys --keyid-format long --fingerprint
```

Generate a dedicated signing-capable primary key and encryption subkey (GnuPG default RSA and RSA or ECC signing/encryption options), strong unique passphrase, owner-controlled recovery/export, and record the full primary 40-hex fingerprint independently. Use a new identity label, no personal identifying data if public signature metadata might later be approved. Do not send key material or passphrase to ChatGPT. Keep protected recovery copy of key and revocation certificate outside GitHub and separate from encrypted archive copies. Review key expiry/rotation and test decryptability before relying on it.

## 2. Read-only clone and backup

Obtain candidate code from the exact reviewed/pinned public revision; inspect it before running. Public code lives outside the encrypted archive workspace. Use existing owner GitHub authentication (prefer read-only scoped access for fetching). No credentials in URLs. Set `PRIVATE_REMOTE` privately to the authorized private repository clone URL; do not paste it into public artifacts. Run only after confirming required evidence is Git-only and volume is encrypted.

```bash
git clone --mirror "$PRIVATE_REMOTE" "$WORK/evidence.git"
# Set KEY to the independently verified primary fingerprint.
read -r -p 'Owner GPG fingerprint: ' KEY
# Set CODE to absolute path of pinned public infrastructure/custody.
python3 "$CODE/owner_backup.py" create \
  --workspace "$WORK/staging" --encrypted-workspace-confirmed \
  --git-only-confirmed --key "$KEY" --mirror "$WORK/evidence.git" \
  --output "$WORK/backup-001"
```

The script creates an exact bundle plus ref inventory, salted commitment, detached OpenPGP signature, encrypted archive, then performs a fresh decryption and restore check before copying output. It does not push anything, generate keys, change private repo, delete prior backups or publish the anchor. The output directory must not exist. Treat incomplete output as failed; investigate rather than overwrite. Confirmation flags are explicit owner attestations, not machine verification of encryption or external artifact completeness. Stage on trusted encrypted volume; owner-only permissions do not prevent root/other processes with same UID from reading. Do not run agents under that UID with access to workspace/keys.

## 3. Independent copy and recovery

Keep anchor.json and anchor.asc as owner-held reference separate from archive and GitHub; keep at least two encrypted archive copies on different media, one off-device/outside GitHub. Never rely on the anchor shipped alongside an untrusted replacement archive. Verify each independent copy with the previously witnessed anchor/signature and pinned key:

```bash
python3 "$CODE/owner_backup.py" verify \
  --workspace "$WORK/staging" --encrypted-workspace-confirmed \
  --key "$KEY" --cipher "$BACKUP_COPY/evidence.gpg" \
  --anchor "$TRUSTED_ANCHOR/anchor.json" \
  --signature "$TRUSTED_ANCHOR/anchor.asc"
```

Here BACKUP_COPY and TRUSTED_ANCHOR are actual owner-chosen absolute directories. Expected success marker: SRES_LOCAL_BACKUP_CHECK=PASS. Restore occurs in a fresh temporary directory and compares all backed-up refs and symbolic HEAD; live repository is untouched. Retain exact bytes and approved retention policy. Test key recovery from separately secured key backup before declaring disaster recovery. Do not post outputs with private paths/refs, nonce, archive, key or hashes. Report only neutral PASS/FAIL, tool versions and whether independent copy was verified. Public anchor publication requires separate explicit disclosure approval, signature verification and protected-branch merge by owner.

## 4. Limitations and review

This candidate assumes a stable trusted local Git mirror, a dedicated trusted GnuPG keyring and trusted local filesystem; no protection from a malicious OS, owner key misuse, omitted pre-commit evidence, or a writer that controls both the input and expected witness. Source refs checked before/after bundling and against restored inventory; no guarantee of remote snapshot completeness. GnuPG authenticated encryption and trusted signature, not new cryptography. Test-only CI uses ephemeral unprotected keys and synthetic files in disposable storage; not actual owner disk encryption. Real local key, encrypted staging, second copy, recovery, role separation, disclosure and reviewer verification remain pending. No E2.
