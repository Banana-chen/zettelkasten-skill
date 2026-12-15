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


def section(out, heading):
    after = out.split(f"## {heading}", 1)[1]
    return after.split("\n## ", 1)[0]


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

    def test_health_flags_stubs_only_at_root_but_empty_anywhere_in_box(self):
        write(self.vault, "根短卡.md", "只有一句定義。")
        write(self.vault, "點子/想做的小工具.md", "做個檢查斷鏈的小工具。")
        write(self.vault, "小書架/BK-1.md", "修好搜尋空白。")
        write(self.vault, "點子/空點子.md", "")
        write(self.vault, "inbox/空閃念.md", "")
        code, out = zk(self.vault, "health")
        self.assertEqual(code, 0)
        stubs_block = section(out, "短卡")
        self.assertIn("- 根短卡", stubs_block)
        self.assertNotIn("想做的小工具", stubs_block)
        self.assertNotIn("BK-1", stubs_block)
        empty_block = section(out, "空白卡")
        self.assertIn("- 空點子", empty_block)
        self.assertNotIn("空閃念", empty_block)

    def test_health_treats_nested_inbox_folders_as_inbox(self):
        write(self.vault, "inbox/sub/舊閃念.md", "")
        old_path = os.path.join(self.vault, "inbox/sub/舊閃念.md")
        old_time = os.path.getmtime(old_path) - 15 * 24 * 3600  # past the 14-day default
        os.utime(old_path, (old_time, old_time))
        code, out = zk(self.vault, "health")
        self.assertEqual(code, 0)
        self.assertIn("卡片 0 張（inbox 另有 1 張）", out)
        empty_block = section(out, "空白卡")
        self.assertNotIn("舊閃念", empty_block)
        stale_block = section(out, "inbox 逾期")
        self.assertIn("舊閃念", stale_block)

    def test_related_matches_two_letter_tech_terms_and_ignores_stopwords(self):
        write(self.vault, "DB 索引.md", "在查詢慢的時候才幫 DB 加索引。")
        write(self.vault, "英文筆記.md", "It is easy to do it in time.")
        code, out = zk(self.vault, "related", "DB in to")
        self.assertEqual(code, 0)
        self.assertIn("[[DB 索引]]", out)
        self.assertNotIn("[[英文筆記]]", out)

    def test_root_card_is_not_overwritten_by_same_name_subfolder_note(self):
        write(self.vault, "快取.md", "根目錄的永久卡內容，連到 [[失效策略]]。")
        write(self.vault, "小書架/快取.md", "專案筆記裡的快取設定。")
        code, out = zk(self.vault, "links", "快取")
        self.assertEqual(code, 0)
        self.assertIn("# [[快取]]  (快取.md)", out)
        self.assertIn("→ 失效策略", out)


if __name__ == "__main__":
    unittest.main()
