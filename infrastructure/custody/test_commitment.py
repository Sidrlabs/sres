"""Neutral tests only; never load restricted evidence here."""
import hashlib
import json
import os
from pathlib import Path
import stat
import tempfile
import unittest

import commitment as c


class NeutralTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        root = Path(self.tmp.name)
        self.payload = root / "neutral.bin"
        self.opening = root / "opening.json"
        self.anchor = root / "anchor.json"
        self.payload.write_bytes(b"neutral SRES test\x00\xff")
        c.seal(self.payload, self.opening)
        c.anchor(self.opening, self.anchor)

    def test_valid(self):
        self.assertTrue(c.verify(self.payload, self.opening, self.anchor))

    def test_public_fields(self):
        obj = json.loads(self.anchor.read_bytes())
        self.assertEqual(set(obj), {"schema", "commitment"})
        self.assertRegex(obj["commitment"], r"^[0-9a-f]{64}$")

    def test_opening_private_mode(self):
        self.assertEqual(stat.S_IMODE(self.opening.stat().st_mode) & 0o077, 0)

    def test_known_formula(self):
        obj = {"nonce": "00" * 32, "payload_sha256": "11" * 32}
        expected = hashlib.sha256(b"SRES-EVIDENCE-COMMIT-V1\0" + bytes(32) + bytes([17]) * 32).hexdigest()
        self.assertEqual(c.commitment(obj), expected)

    def test_payload_tamper(self):
        self.payload.write_bytes(b"changed")
        self.assertFalse(c.verify(self.payload, self.opening, self.anchor))

    def test_nonce_tamper(self):
        obj = json.loads(self.opening.read_bytes())
        obj["nonce"] = "00" * 32 if obj["nonce"] != "00" * 32 else "11" * 32
        self.opening.write_text(json.dumps(obj))
        self.assertFalse(c.verify(self.payload, self.opening, self.anchor))

    def test_wrong_anchor(self):
        obj = json.loads(self.anchor.read_bytes())
        obj["commitment"] = "00" * 32 if obj["commitment"] != "00" * 32 else "11" * 32
        self.anchor.write_text(json.dumps(obj))
        self.assertFalse(c.verify(self.payload, self.opening, self.anchor))

    def test_no_overwrite(self):
        before = self.opening.read_bytes()
        with self.assertRaises(FileExistsError):
            c.seal(self.payload, self.opening)
        self.assertEqual(self.opening.read_bytes(), before)
        with self.assertRaises(FileExistsError):
            c.anchor(self.opening, self.anchor)

    def test_duplicate_field(self):
        self.anchor.write_text('{"schema":"sres-evidence-commit-v1","commitment":"' + "00"*32 + '","commitment":"' + "11"*32 + '"}')
        with self.assertRaises(ValueError):
            c.verify(self.payload, self.opening, self.anchor)

    def test_missing_payload_exit(self):
        self.payload.unlink()
        self.assertEqual(c.main(["verify", str(self.payload), str(self.opening), str(self.anchor)]), 2)

    def test_mismatch_exit(self):
        self.payload.write_bytes(b"invalid")
        self.assertEqual(c.main(["verify", str(self.payload), str(self.opening), str(self.anchor)]), 1)

    def test_invalid_extra_field(self):
        obj = json.loads(self.anchor.read_bytes())
        obj["unexpected"] = "secret"
        self.anchor.write_text(json.dumps(obj))
        with self.assertRaises(ValueError):
            c.verify(self.payload, self.opening, self.anchor)

    def test_fresh_nonce(self):
        other = self.opening.with_name("other.json")
        c.seal(self.payload, other)
        self.assertNotEqual(json.loads(self.opening.read_bytes())["nonce"], json.loads(other.read_bytes())["nonce"])


if __name__ == "__main__":
    unittest.main()
