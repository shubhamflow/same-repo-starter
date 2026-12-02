#!/usr/bin/env python3
"""The rules check. Runs before every save (pre-commit) and again on the shared server (pre-receive),
where nobody can skip it. Usage: python3 -I rules_gate.py <folder holding the setup>"""
import json, os, re, sys

BUDGETS = {"rules/how-we-work.md": (40, 6000), "rules/our-brand.md": (30, 4000)}  # (max rules, max bytes)
SECRETS = [r"sk-[A-Za-z0-9_-]{16,}", r"AKIA[0-9A-Z]{16}", r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
           r"(?i)\b(password|api[_-]?key|secret)\s*[:=]\s*\S{6,}"]
PERSONAL = ["CLAUDE.local.md", ".env", ".claude/settings.local.json"]


def check(root):
    problems = []
    log = open(os.path.join(root, "CHANGELOG.md")).read() if os.path.exists(os.path.join(root, "CHANGELOG.md")) else ""
    numbers = re.findall(r"^## (\d{4})\b", log, re.M)
    entries = set(numbers)
    if not entries:
        problems.append("CHANGELOG.md has no entries")
    for n in sorted(entries):
        if numbers.count(n) > 1:
            problems.append(f"CHANGELOG.md: entry {n} is used {numbers.count(n)} times; take the next free number")
    seen = {}
    for path, (max_rules, max_bytes) in BUDGETS.items():
        full = os.path.join(root, path)
        if not os.path.exists(full):
            problems.append(f"{path}: missing")
            continue
        text = open(full).read()
        rules = [(n, l) for n, l in enumerate(text.splitlines(), 1) if l.startswith("- ")]
        if len(rules) > max_rules:
            problems.append(f"{path}: {len(rules)} rules, over its limit of {max_rules}; merge or retire one first")
        if len(text.encode()) > max_bytes:
            problems.append(f"{path}: {len(text.encode())} bytes, over its limit of {max_bytes}; merge or retire one first")
        for n, line in rules:
            m = re.search(r"↗\s*(\d{4})\s*$", line)
            if not m:
                problems.append(f"{path}:{n}: a rule with no source; end it with ↗ and its changelog entry")
            elif m.group(1) not in entries:
                problems.append(f"{path}:{n}: points to changelog entry {m.group(1)}, which doesn't exist")
            key = re.sub(r"[^a-z0-9]+", " ", re.sub(r"↗.*$", "", line).lower()).strip()
            if key in seen:
                problems.append(f"{path}:{n}: says the same as {seen[key]}")
            seen.setdefault(key, f"{path}:{n}")
    for name in PERSONAL:
        if os.path.exists(os.path.join(root, name)):
            problems.append(f"{name}: a personal file is in the shared setup; it must stay on your own machine")
    for dirpath, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d != ".git"]
        for f in files:
            full = os.path.join(dirpath, f)
            try:
                text = open(full, encoding="utf-8").read()
            except (UnicodeDecodeError, OSError):
                continue
            for pat in SECRETS:
                if re.search(pat, text):
                    problems.append(f"{os.path.relpath(full, root)}: looks like it holds a key or password; remove it")
                    break
    return problems


if __name__ == "__main__":
    root = sys.argv[1] if len(sys.argv) > 1 else "."
    found = check(root)
    for p in found:
        print("  ✗ " + p)
    print("rules check: " + ("REFUSED, " + str(len(found)) + " problem(s)" if found else "passed"))
    sys.exit(1 if found else 0)
