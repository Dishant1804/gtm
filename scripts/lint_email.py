#!/usr/bin/env python3
"""Check cold email drafts against the mechanical rules in references/messaging.md.

Input: a file, or stdin. Separate emails with a line containing only ===.
An optional first line "Subject: ..." is checked too. Leave the legal footer out.
Exit code 1 when any email has a FAIL.
"""
import re
import sys

SPIN = re.compile(r"(?<!\{)\{([^{}]*\|[^{}]*)\}(?!\})")
FIELD = re.compile(r"\{\{[^{}]+\}\}")
HARD_CTA = re.compile(
    r"\b(\d+\s*(?:-\s*)?(?:min|mins|minute|minutes)\b(?!\s+(?:demo|video|clip|read))"
    r"|book (?:a|some) (?:call|time|meeting)|schedule a|hop on a|jump on a|calendly)", re.I)


def longest(text):
    """Keep the longest spin branch and count each merge field as one word."""
    text = FIELD.sub("FIELD", text)
    return SPIN.sub(lambda m: max(m.group(1).split("|"), key=lambda b: len(b.split())), text)


def check(raw):
    fails, warns = [], []
    lines = raw.strip().splitlines()
    subject = None
    if lines and lines[0].lower().startswith("subject:"):
        subject = lines[0].split(":", 1)[1].strip()
        lines = lines[1:]
    body = "\n".join(lines).strip()

    words = len(re.findall(r"[^\W_][\w'’$%,.+-]*", longest(body)))
    if words > 65:
        fails.append(f"{words} words; maximum is 65")
    elif words > 45:
        warns.append(f"{words} words; ideal is 25-45")
    if re.search("[—–]", raw):
        fails.append("em or en dash")
    if re.search(r"https?://|www\.", body):
        fails.append("link in body")
    if HARD_CTA.search(body):
        fails.append("asks for a meeting or time")
    if "?" not in body:
        warns.append("no question, so no clear CTA")

    branches = 1
    for match in SPIN.finditer(FIELD.sub("FIELD", body)):
        branches *= len(match.group(1).split("|"))
    if branches == 1:
        warns.append("no spintax")

    if subject is not None:
        plain = longest(subject)
        bare = plain.replace("FIELD", "")
        if not 1 <= len(plain.split()) <= 3:
            fails.append("subject must be 1-3 words")
        if bare != bare.lower():
            fails.append("subject must be lowercase")
        if re.search(r"\d", bare):
            fails.append("number in subject")
        if re.search("[\U0001F000-\U0001FAFF☀-➿]", bare):
            fails.append("emoji in subject")
        if re.match(r"(re|fwd?)\s*:", bare, re.I):
            fails.append("re:/fwd: is misleading on a first email")

    fields = sorted(set(FIELD.findall(raw)))
    return words, branches, fields, fails, warns


def main():
    if len(sys.argv) > 1 and sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        return 0
    text = open(sys.argv[1], encoding="utf-8").read() if len(sys.argv) > 1 else sys.stdin.read()
    emails = [e for e in re.split(r"(?m)^===\s*$", text) if e.strip()]
    if not emails:
        print("No email text found.", file=sys.stderr)
        return 2
    failed = False
    for number, email in enumerate(emails, 1):
        words, branches, fields, fails, warns = check(email)
        failed |= bool(fails)
        print(f"Email {number}: {'FAIL' if fails else 'PASS'}  {words} words, {branches} spin versions")
        for item in fails:
            print(f"  FAIL  {item}")
        for item in warns:
            print(f"  warn  {item}")
        if fields:
            print(f"  fields to fill: {', '.join(fields)}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
