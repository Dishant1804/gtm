import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")


def frontmatter(text):
    match = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not match:
        return None
    fields = {}
    for line in match.group(1).splitlines():
        key, sep, value = line.partition(":")
        if sep:
            fields[key.strip()] = value.strip()
    return fields


class SkillBundle(unittest.TestCase):
    def test_frontmatter(self):
        fields = frontmatter((ROOT / "SKILL.md").read_text(encoding="utf-8"))
        self.assertIsNotNone(fields, "SKILL.md has no frontmatter")
        self.assertEqual(fields.get("name"), "gtm")
        self.assertTrue(fields.get("description"))
        self.assertLessEqual(len(fields["description"]), 1024)

    def test_referenced_files_exist(self):
        text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        for ref in set(re.findall(r"`(references/[^`<>]+\.md)`", text)):
            with self.subTest(ref=ref):
                self.assertTrue((ROOT / ref).is_file(), f"missing {ref}")
        for script in set(re.findall(r"scripts/[\w]+\.py", text)):
            with self.subTest(script=script):
                self.assertTrue((ROOT / script).is_file(), f"missing {script}")

    def test_relative_links_resolve(self):
        for md in ROOT.rglob("*.md"):
            if ".git" in md.parts:
                continue
            for target in LINK.findall(md.read_text(encoding="utf-8")):
                if re.match(r"^[a-z]+:", target) or target.startswith("#"):
                    continue
                path = target.split("#", 1)[0]
                with self.subTest(file=str(md.relative_to(ROOT)), link=target):
                    self.assertTrue((md.parent / path).exists(), f"broken link {target}")


def run(script, *args, stdin=None):
    return subprocess.run(
        [sys.executable, str(ROOT / "scripts" / script), *args],
        input=stdin, capture_output=True, text=True, encoding="utf-8",
    )


class Scripts(unittest.TestCase):
    def test_funnel(self):
        result = run("gtm_math.py", "funnel", "--contacts", "220000", "--ratio", "1000")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.splitlines()[-1].split(), ["1,000", "220.0", "55.0", "30.8", "6.2"])

    def test_capacity(self):
        result = run("gtm_math.py", "capacity", "--sends-per-day", "10000", "--per-inbox", "20", "--reserve", "0")
        self.assertRegex(result.stdout, r"Live inboxes:\s+500\n")
        self.assertRegex(result.stdout, r"Domains:\s+167 ")

    def test_coverage(self):
        result = run("gtm_math.py", "coverage", "--tam", "40000", "--sends-per-day", "2000")
        self.assertIn("24 working days", result.stdout)

    def test_rejects_zero(self):
        self.assertNotEqual(run("gtm_math.py", "funnel", "--contacts", "0").returncode, 0)

    def test_lint_passes_good_email(self):
        email = "Subject: quick question\n{Hey|Hi} {{first_name}} - want me to send over a 2 minute demo?"
        result = run("lint_email.py", stdin=email)
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertIn("2 spin versions", result.stdout)

    def test_lint_fails_bad_email(self):
        result = run("lint_email.py", stdin="Subject: RE: Big News\nDo you have 15 minutes? https://example.com")
        self.assertEqual(result.returncode, 1)
        for problem in ("link in body", "asks for a meeting", "lowercase", "misleading"):
            with self.subTest(problem=problem):
                self.assertIn(problem, result.stdout)


if __name__ == "__main__":
    unittest.main()
