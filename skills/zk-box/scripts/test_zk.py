"""Self-check for zk.py's command line. Run: python3 -I test_zk.py"""
import os, subprocess, sys, tempfile, unittest

ZK = os.path.join(os.path.dirname(os.path.abspath(__file__)), "zk.py")


def zk(vault, *args):
    no_config = os.path.join(vault, "no-config.json")
    out = subprocess.run(
        [sys.executable, "-I", ZK, *args, "--vault", vault, "--config", no_config],
        capture_output=True, text=True, encoding="utf-8",
    )
    return out.returncode, out.stdout


def write(vault, rel, body):
    path = os.path.join(vault, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(body)


class ZkCli(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.vault = tmp.name

    def test_vault_prints_the_resolved_vault_path(self):
        code, out = zk(self.vault, "vault")
        self.assertEqual(code, 0)
        self.assertEqual(out.strip(), self.vault)

    def test_vault_fails_when_the_vault_does_not_exist(self):
        code, _ = zk(os.path.join(self.vault, "missing"), "vault")
        self.assertEqual(code, 1)

    def test_related_lists_inbox_notes_with_their_inbox_path(self):
        write(self.vault, "inbox/20261204-1727 大腦.md", "無法預期的刺激可以改善大腦")
        code, out = zk(self.vault, "related", "大腦 刺激")
        self.assertEqual(code, 0)
        self.assertIn("[[20261204-1727 大腦]]  (inbox/20261204-1727 大腦.md)", out)

    def test_related_marks_an_empty_card(self):
        write(self.vault, "黏性會話.md", "")
        code, out = zk(self.vault, "related", "黏性會話")
        self.assertEqual(code, 0)
        self.assertIn("[[黏性會話]]  (黏性會話.md)\n      （空白卡）", out)


if __name__ == "__main__":
    unittest.main()
