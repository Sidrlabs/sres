# Candidate custody tools

See [protocol](../../case-studies/CS001-rocq-skills/E1_CUSTODY_R1.md). Public source only; never commit real archives, openings, private keys, private hashes or restricted logs. No actual anchor may be published without owner approval.

Offline example on a trusted encrypted local workspace, neutral data only:

```sh
umask 077
printf '%s\n' 'neutral synthetic example' > neutral.bin
python3 commitment.py seal neutral.bin opening.json
python3 commitment.py anchor opening.json candidate-anchor.json
python3 commitment.py verify neutral.bin opening.json candidate-anchor.json
python3 -m unittest discover -s . -p 'test_*.py' -v
```

The three files should reside outside the public checkout for actual use; the opening is secret, never use an anchor supplied by an untrusted archive as the trusted reference. Owner verifies/signs independently and approves publication. Exit 0 = operation succeeded; 1 = commitment mismatch; 2 = invalid input/I/O/CLI error. No overwrite; incomplete outputs must be investigated before retrying. Payload must be a frozen regular archive under operator control, not an untrusted mutable path. Run offline. No signing, uploading, key management, backup or recovery is performed by this helper. The neutral CI only exercises standard-library code against generated test data. Passing tests is not E1 acceptance.

Owner-local encrypted Git-only backup/signature/recovery candidate: [Arch Linux instructions](ARCH_LINUX.md). Neutral CI now also exercises a disposable GnuPG/Git bundle recovery drill. No real owner deployment implied.
