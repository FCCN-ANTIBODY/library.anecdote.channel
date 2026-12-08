import subprocess
import tempfile
import unittest
from pathlib import Path

from xray import record

BIN = Path(__file__).resolve().parent.parent / "bin" / "xray"


def sh(cwd, *a):
    return subprocess.run(a, cwd=cwd, capture_output=True, text=True, check=False)


class XrayBranch(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        r = self.repo = Path(self.tmp.name)
        sh(r, "git", "init", "-q", "-b", "xray/city")
        (r / "WORN.scopes").write_text("city.fort-collins\n")
        (r / "agendas" / "2026-12-02").mkdir(parents=True)
        (r / "agendas" / "2026-12-02" / "release.scopes").write_text("url.fcgov..com.agenda\nkind.pdf\n")
        (r / "parks" / "spring-park").mkdir(parents=True)
        (r / "parks" / "spring-park" / "city.scopes").write_text("park.spring-park.near.route.14\n")
        (r / "parks" / "spring-park" / "release.scopes").write_text("url.fcgov..com.parks\n")
        (r / "parks" / "spring-park" / "shape.geojson").write_text("{}")
        (r / "minutes" / "2026-11-04").mkdir(parents=True)
        (r / "minutes" / "2026-11-04" / "path.scopes").write_text("path.cityclerk.files\n")
        (r / "minutes" / "2026-11-04" / "bay1-head.scopes").write_text("pages.12\nhash.sha256.ab12\n")
        (r / "minutes" / "2026-11-05").mkdir(parents=True)
        (r / "minutes" / "2026-11-05" / "path.scopes").write_text("path.cityclerk.files\n")
        sh(r, "git", "add", "-A")
        sh(r, "git", "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "look")

    def tearDown(self):
        self.tmp.cleanup()

    def test_listed_and_held(self):
        things, worn = record.things(self.repo, "HEAD")
        self.assertEqual(record.held(things["agendas/2026-12-02"]), [])
        self.assertEqual(record.held(things["parks/spring-park"]), [record.BYTES])
        self.assertEqual(record.held(things["minutes/2026-11-04"]), ["bay1-head"])
        self.assertEqual(record.held(things["minutes/2026-11-05"]), [])   # a second reader is not the bytes
        self.assertEqual(worn["parks/spring-park"], ["city.fort-collins"])

    def test_find_uses_worn_lines(self):
        hits = dict(record.find(self.repo, "HEAD", ["fort", "collins", "pdf"]))
        self.assertEqual(list(hits), ["agendas/2026-12-02"])

    def test_hook_keeps_retain_on_the_lan(self):
        sh(self.repo, "git", "config", "--add", "library.lan", "origin.local")
        self.assertEqual(sh(self.repo, str(BIN), "hook").returncode, 0)
        hook = self.repo / ".git" / "hooks" / "pre-push"
        push = lambda url, ref: subprocess.run([str(hook), "origin", url], input=f"x 1 {ref} 0\n", text=True, capture_output=True).returncode
        self.assertEqual(push("git@github.com:a/b", "refs/heads/retain/bay1"), 1)
        self.assertEqual(push("ssh://origin.local/lib", "refs/heads/retain/bay1"), 0)
        self.assertEqual(push("git@github.com:a/b", "refs/heads/xray/city"), 0)


if __name__ == "__main__":
    unittest.main()
