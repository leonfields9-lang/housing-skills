#!/usr/bin/env python3
"""Format and link check for the skills. Standard library only.

Checks SKILL.md frontmatter, the required fields, source link and status
label on every rule entry, internal links and anchors, that cited rule
numbers exist, and that the counts in the README table are right.
It does not open external links or judge whether a rule is right.
"""
import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
ROOT_DOCS = ["README.md", "CONTRIBUTING.md", "STANDARD.md", "CHANGELOG.md", "CODE_OF_CONDUCT.md"]
RULE_ID = r"(?:FMT-|F89-|R|P|H|M|B)\d+"
RULE_HEADING = re.compile(r"^#{2,3} (%s)\. " % RULE_ID, re.M)
ALLOWED_KEYS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
# Each tuple lists accepted spellings of one required field.
FIELDS = [
    ("Rule",),
    ("Source", "Citation", "Kind and citation"),
    ("Date read", "As of"),
    ("Effective", "Effective or as of", "As of"),
    ("What changes it",),
    ("What people get wrong",),
    ("Status",),
]

# How a status may start. Practice entries (P1, P2 ...) use the last one only.
STATUS = re.compile(r"(Source checked|Source read) (\d{4}-\d{2}-\d{2}|[A-Z][a-z]+ \d{1,2}, \d{4})|UNVERIFIED: ")
PRACTICE_STATUS = re.compile(r"Practice; no source checked")

errors = []


def fail(path, message):
    errors.append("%s: %s" % (path.relative_to(ROOT), message))


def check_frontmatter(path):
    match = re.match(r"---\n(.*?)\n---\n", path.read_text(encoding="utf-8"), re.S)
    if not match:
        return fail(path, "missing frontmatter")
    top, metadata, parent = {}, {}, None
    for line in match.group(1).splitlines():
        key, sep, value = line.strip().partition(":")
        if not sep:
            fail(path, "cannot read frontmatter line: %s" % line)
        elif line.startswith(" ") and parent == "metadata":
            metadata[key] = value.strip().strip('"')
        else:
            parent = key
            top[key] = value.strip()
    for key in set(top) - ALLOWED_KEYS:
        fail(path, "frontmatter key not allowed: %s" % key)
    name = top.get("name", "")
    if name != path.parent.name or not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64:
        fail(path, "name must be lowercase, hyphenated and match the folder")
    if not 0 < len(top.get("description", "")) <= 1024:
        fail(path, "description must be 1 to 1024 characters")
    for key in ("version", "last_checked", "jurisdiction"):
        if not metadata.get(key):
            fail(path, "metadata.%s is missing" % key)
    if metadata.get("last_checked") and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", metadata["last_checked"]):
        fail(path, "metadata.last_checked must be YYYY-MM-DD")


def check_rules(path):
    """Check every rule entry and return the set of rule numbers."""
    text = path.read_text(encoding="utf-8")
    ids = set()
    headings = list(RULE_HEADING.finditer(text))
    if not headings:
        fail(path, "no rule entries found")
    for heading in headings:
        rule = heading.group(1)
        if rule in ids:
            fail(path, "duplicate rule number %s" % rule)
        ids.add(rule)
        # The entry runs to the next heading or divider.
        body = re.split(r"^(?:#{1,4} |---$)", text[heading.end():], maxsplit=1, flags=re.M)[0]
        present = set(re.findall(r"^- \*\*([^*]+?):\*\*[ \t]*\S", body, re.M))
        for names in FIELDS:
            if not present.intersection(names):
                fail(path, "%s is missing '%s'" % (rule, names[0]))
        practice = re.fullmatch(r"P\d+", rule)
        status = re.search(r"^- \*\*Status:\*\*[ \t]*(\S.*)$", body, re.M)
        if status and not (PRACTICE_STATUS if practice else STATUS).match(status.group(1)):
            fail(path, "%s has a status label we do not use: %s" % (rule, status.group(1)))
        sources = re.findall(r"^- \*\*(?:Source|Citation|Kind and citation):\*\*(.*)$", body, re.M)
        if not practice and "](https://" not in " ".join(sources):
            fail(path, "%s has no source link" % rule)
    return ids


def check_citations(path, ids):
    text = path.read_text(encoding="utf-8")
    text = re.sub(r"\]\([^)]*\)", "]", text)  # ignore URLs
    cited = set(re.findall(r"(?<![\w.-])(%s)(?![\w-])" % RULE_ID, text))
    # Expand ranges such as "R1 to R37" or "P1 to P13".
    for prefix, start, end in re.findall(r"(FMT-|F89-|R|P|H|M|B)(\d+) to \1(\d+)", text):
        width = len(start) if "-" in prefix else 0
        cited.update(prefix + str(n).zfill(width) for n in range(int(start), int(end) + 1))
    for rule in sorted(cited - ids):
        fail(path, "cites %s, which is not in rules.md" % rule)


def anchors(path):
    """Heading anchors, as GitHub builds them."""
    seen, result = {}, set()
    for title in re.findall(r"^#{1,6} +(.*?)\s*$", path.read_text(encoding="utf-8"), re.M):
        slug = re.sub(r"[^\w\- ]", "", title.lower()).replace(" ", "-")
        count = seen.get(slug, 0)
        seen[slug] = count + 1
        result.add("%s-%d" % (slug, count) if count else slug)
    return result


def check_links(path):
    text = path.read_text(encoding="utf-8")
    text = re.sub(r"^```.*?^```", "", text, flags=re.M | re.S)
    for target in re.findall(r"\]\(([^)\s]+)\)", text):
        if re.match(r"[a-z]+:", target) or target.startswith("../../issues") or target.startswith("../../actions"):
            continue  # external links and GitHub pages are not checked
        name, _, anchor = unquote(target).partition("#")
        linked = (path.parent / name).resolve() if name else path
        if not linked.is_relative_to(ROOT) or not linked.exists():
            fail(path, "broken link: %s" % target)
        elif anchor and linked.suffix == ".md" and anchor not in anchors(linked):
            fail(path, "broken anchor: %s" % target)


def main():
    skills = sorted(p for p in (ROOT / "skills").iterdir() if p.is_dir())
    if not skills:
        errors.append("skills: no skill folders found")
    total = 0
    readme = (ROOT / "README.md").read_text(encoding="utf-8") if (ROOT / "README.md").is_file() else ""
    for skill in skills:
        files = {name: skill / name for name in ("SKILL.md", "rules.md", "cases.md")}
        missing = [name for name, path in files.items() if not path.is_file()]
        if missing:
            fail(skill, "missing %s" % ", ".join(missing))
            continue
        check_frontmatter(files["SKILL.md"])
        ids = check_rules(files["rules.md"])
        total += len(ids)
        for path in files.values():
            check_citations(path, ids)
            check_links(path)
        cases = len(re.findall(r"^## Case \d+", files["cases.md"].read_text(encoding="utf-8"), re.M))
        print("%s: %d rules, %d cases" % (skill.name, len(ids), cases))
        row = r"^\| \[[^\]]+\]\(skills/%s/SKILL\.md\) \|.*\| %d \| %d \|$" % (skill.name, len(ids), cases)
        if not re.search(row, readme, re.M):
            errors.append("README.md: the table should say %d rules and %d cases for %s" % (len(ids), cases, skill.name))
    for name in ROOT_DOCS:
        path = ROOT / name
        if path.is_file():
            check_links(path)
        else:
            errors.append("%s: missing" % name)
    for error in errors:
        print("FAIL " + error)
    print("%d skills, %d rules, %d problems" % (len(skills), total, len(errors)))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
