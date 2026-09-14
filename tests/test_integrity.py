"""Exercise real preservation failures against small synthetic packets."""

from pathlib import Path
import json
import tempfile
import unittest
import zipfile

from verify_repository import digest, verify


class IntegrityTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(prefix="evergreen-integrity-")
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        (self.root / "packet").mkdir()
        (self.root / "archive").mkdir()
        (self.root / "provenance").mkdir()
        data = b"Preserved evidence\n"
        packet_manifest = json.dumps({"files": [{"path": "record.txt", "bytes": len(data), "sha256": digest(data)}]}).encode()
        contents = {"record.txt": data, "PACKET_MANIFEST.json": packet_manifest}
        archive = self.root / "archive/packet.zip"
        with zipfile.ZipFile(archive, "w") as zipped:
            for name, payload in contents.items():
                zipped.writestr(name, payload)
                (self.root / "packet" / name).write_bytes(payload)
        manifest = {
            "format_version": 1,
            "packet_root": "packet",
            "archive": {"path": "archive/packet.zip", "bytes": archive.stat().st_size, "sha256": digest(archive.read_bytes())},
            "files": [{"path": name, "bytes": len(payload), "sha256": digest(payload)} for name, payload in contents.items()],
        }
        self.manifest = self.root / "provenance/source_manifest.json"
        self.manifest.write_text(json.dumps(manifest), encoding="utf-8")

    def assert_rejected(self, text):
        result = verify(self.root)
        self.assertFalse(result["repository_integrity"], result)
        self.assertTrue(any(text in item for item in result["failures"]), result)

    def test_unchanged_packet_passes(self):
        result = verify(self.root)
        self.assertTrue(result["repository_integrity"], result)
        self.assertEqual(result["expanded_files_checked"], 2)
        self.assertEqual(result["original_manifest_entries_checked"], 1)

    def test_modified_evidence_is_rejected(self):
        (self.root / "packet/record.txt").write_bytes(b"Rewritten evidence\n")
        self.assert_rejected("Expanded file differs")

    def test_missing_evidence_is_rejected(self):
        (self.root / "packet/record.txt").unlink()
        self.assert_rejected("Missing expanded file")

    def test_injected_evidence_is_rejected(self):
        (self.root / "packet/invented.txt").write_bytes(b"Not supplied\n")
        self.assert_rejected("Unexpected expanded file")

    def test_changed_original_zip_is_rejected(self):
        archive = self.root / "archive/packet.zip"
        archive.write_bytes(archive.read_bytes() + b"added bytes")
        self.assert_rejected("Original archive differs")

    def test_rehashing_a_changed_copy_does_not_match_the_archive(self):
        path = self.root / "packet/record.txt"
        path.write_bytes(b"Changed but newly hashed\n")
        manifest = json.loads(self.manifest.read_text())
        manifest["files"][0].update(bytes=path.stat().st_size, sha256=digest(path.read_bytes()))
        self.manifest.write_text(json.dumps(manifest))
        self.assert_rejected("Archived member differs")

    def test_manifest_path_cannot_escape_repository(self):
        manifest = json.loads(self.manifest.read_text())
        manifest["files"][0]["path"] = "../outside.txt"
        self.manifest.write_text(json.dumps(manifest))
        self.assert_rejected("Unsafe relative path")


if __name__ == "__main__":
    unittest.main()
