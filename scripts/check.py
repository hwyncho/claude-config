#!/usr/bin/env python3
"""Static checks for this repository: the global rules, the skills, and public-repository hygiene.

Structure checks (global/rules.md and skills/):
  - skill frontmatter: name matches the folder, description present and within the length limit
  - one H1 per SKILL.md, sizes in bytes and lines, line limit for the rules file
  - links to references/ and relative Markdown links resolve
  - "CLAUDE.md `Section`" references name a heading of global/rules.md
  - "`name` skill" mentions name a skill in skills/ or a known external one
  - boundary sentences: if A's description names B, B's should name A (info)
  - the same long sentence in several files (info)

Prose checks (every Markdown file in the repository):
  - two single tildes on one line (they render as strikethrough)
  - possible hard wraps

Public checks (every file in the repository, including file names):
  - email addresses, home-directory paths with a real user name, a Korean name followed by an account in parentheses
  - URLs outside the allowed hosts
  - terms from a denylist kept outside the repository, so the names it guards are never committed

Read-only. Exits with 1 if any error is found, otherwise 0.
"""
import collections
import os
import pathlib
import re
import subprocess
import sys

REPO = pathlib.Path(__file__).resolve().parent.parent
RULES = REPO / "global" / "rules.md"
SKILLS = REPO / "skills"
DENYLIST = pathlib.Path(
    os.environ.get("CLAUDE_CONFIG_DENYLIST", pathlib.Path.home() / ".config" / "claude-config" / "denylist.txt")
)

DESCRIPTION_LIMIT = 1536  # description + when_to_use, as listed in the skill catalog
RULES_LINE_LIMIT = 200

# Skills that are mentioned but do not live here: built-in or plugin skills, and skills a repository may
# own (named only as examples of "the repository's own skills").
EXTERNAL_SKILLS = {"code-review", "simplify", "security-review", "init", "consolidate-memory", "skill-creator",
                   "commit", "create-pr"}

ALLOWED_URL_HOSTS = {"github.com", "code.claude.com", "docs.claude.com", "docs.anthropic.com", "claude.com",
                     "opensource.org"}
ALLOWED_EMAIL_DOMAINS = {"example.com", "example.org", "example.net"}
# Generic home-directory names used in examples (`/Users/me/app`).
GENERIC_USERS = {"me", "you", "user", "username", "name"}
# Second halves of "word (a.b)" that are file names, not account names.
FILE_EXTENSIONS = {"md", "json", "py", "sh", "yml", "yaml", "txt", "toml", "js", "ts", "html", "css", "jsonl"}

EMAIL = re.compile(r"[\w.+-]+@([\w-]+(?:\.[\w-]+)+)")
HOME_PATH = re.compile(r"(?:/Users/|/home/|-Users-|-home-)([A-Za-z0-9._]+)")
KOREAN_NAME_ACCOUNT = re.compile(r"[가-힣]{2,4}\s?\(([A-Za-z][\w-]*)[._]([A-Za-z][\w-]*)\)")
URL = re.compile(r"https?://([^/\s)>`\"'\]]+)")

findings = []


def add(kind, where, msg):
    findings.append((kind, where, msg))


def rel(path):
    return str(path.relative_to(REPO))


def repo_files():
    """Files git would track: committed plus untracked but not ignored. Falls back to a walk outside git."""
    try:
        out = subprocess.run(
            ["git", "-C", str(REPO), "ls-files", "--cached", "--others", "--exclude-standard", "-z"],
            check=True, capture_output=True, text=True,
        ).stdout
        paths = [REPO / p for p in out.split("\0") if p]
    except (OSError, subprocess.CalledProcessError):
        paths = [p for p in REPO.rglob("*") if ".git" not in p.parts]
    return sorted(p for p in paths if p.is_file())


def read_text(path):
    try:
        return path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return None


def strip_code(text):
    """Blank out fenced code blocks and inline code, so prose checks skip them. Keeps line numbers."""
    out, fence = [], None
    for line in text.splitlines():
        marker = line.lstrip()[:3]
        if marker in ("```", "~~~"):
            if fence is None:
                fence = marker
            elif marker == fence:
                fence = None
            out.append("")
            continue
        out.append("" if fence else re.sub(r"`[^`]*`", "``", line))
    return out


def frontmatter(text):
    """Return (fields, number of frontmatter lines) for simple `key: value` YAML, or (None, 0)."""
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None, 0
    fields = {}
    for line in m.group(1).splitlines():
        key, _, value = line.partition(":")
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        fields[key.strip()] = value
    return fields, m.group(0).count("\n")


def heading_names(text):
    """Heading texts, raw and with the emoji prefix removed ("## 🚦 Commit Workflow")."""
    names = set()
    for h in re.findall(r"^#{1,4} (.*)$", "\n".join(strip_code(text)), re.M):
        names.add(h.strip())
        names.add(re.sub(r"^[^\w]+\s*", "", h).strip())
    return names


def load_skills():
    dirs = sorted(p for p in SKILLS.iterdir() if (p / "SKILL.md").is_file()) if SKILLS.is_dir() else []
    for p in sorted(SKILLS.iterdir()) if SKILLS.is_dir() else []:
        if p.is_dir() and not (p / "SKILL.md").is_file():
            add("error", rel(p), "skill folder without SKILL.md")
    return dirs


def check_skill_frontmatter(skill_dirs, texts):
    descriptions = {}
    for d in skill_dirs:
        where = rel(d / "SKILL.md")
        text = texts[d / "SKILL.md"]
        fm, fm_lines = frontmatter(text)
        print(f"{where}: {len(text.encode())} bytes, {len(text.splitlines())} lines", end="")
        if fm is None:
            print()
            add("error", where, "no frontmatter")
            continue
        if fm.get("name") != d.name:
            add("error", where, f"name {fm.get('name')!r} does not match folder {d.name!r}")
        desc = fm.get("description", "")
        listed = len(desc) + len(fm.get("when_to_use", ""))
        print(f", description {listed} chars")
        descriptions[d.name] = desc
        if not desc:
            add("error", where, "empty description")
        if listed > DESCRIPTION_LIMIT:
            add("error", where, f"description and when_to_use {listed} chars > {DESCRIPTION_LIMIT}")
        if re.search(r"[<>]", desc):
            add("warn", where, "description has < or >")
        body = strip_code("\n".join(text.splitlines()[fm_lines:]))
        h1 = [line for line in body if line.startswith("# ")]
        if len(h1) != 1:
            add("warn", where, f"{len(h1)} H1 headings")
    return descriptions


def check_links(skill_dirs, texts):
    skill_names = {d.name for d in skill_dirs}
    for d in skill_dirs:
        for f in sorted(p for p in texts if d in p.parents):
            where = rel(f)
            text = texts[f]
            refs = set(re.findall(r"`(references/[\w./-]+)`", text))
            # Reference files hold examples that mention made-up script paths; only SKILL.md points at real ones.
            if f.name == "SKILL.md":
                refs |= set(re.findall(r"`(scripts/[\w./-]+)`", text))
            for ref in sorted(refs):
                if not (d / ref).exists():
                    add("error", where, f"missing {ref}")
            for i, line in enumerate(strip_code(text), 1):
                for target in re.findall(r"\]\(([^)]+)\)", line):
                    target = target.split("#")[0]
                    # Placeholders (`<ticket URL>`), URLs, and in-page anchors are not files.
                    if not target or "<" in target or "…" in target or re.match(r"[a-z]+:", target):
                        continue
                    if not (f.parent / target).exists() and not (d / target).exists():
                        add("error", f"{where}:{i}", f"broken link {target}")
            # A skill pointing into another skill's references/ couples the two; name the skill instead.
            for other, ref in re.findall(r"`([\w-]+)`[^`\n]{0,40}`(references/[\w./-]+)`", text):
                if other in skill_names and other != d.name:
                    add("warn", where, f"points into {other}/{ref}")


def check_cross_references(skill_dirs, texts, rules_headings):
    skill_names = {d.name for d in skill_dirs}
    for f, text in texts.items():
        where = rel(f)
        # A single section, or a list of them ("`A`, `B`, and `C`"). A list must end in "and" or "or", so a
        # section followed by a code span ("`Code Style`, `git grep` for …") stays a single section.
        sections = []
        for m in re.finditer(r"CLAUDE\.md (`[^`]+`(?:, `[^`]+`)*,? (?:and|or) `[^`]+`|`[^`]+`)", text):
            sections += re.findall(r"`([^`]+)`", m.group(1))
        for sec in sections:
            if sec not in rules_headings:
                add("error", where, f"CLAUDE.md section `{sec}` is not a heading of {rel(RULES)}")
        mentioned = set(re.findall(r"`([a-z]+(?:-[a-z]+)+)` (?:skill|스킬)", text))
        mentioned |= set(re.findall(r"\b(?:use|load) `?([a-z]+-[a-z]+)`?(?: instead)?[.;,]", text))
        for name in sorted(mentioned - skill_names - EXTERNAL_SKILLS):
            add("error", where, f"unknown skill {name}")


def check_boundaries(descriptions):
    for a, da in descriptions.items():
        for b, db in descriptions.items():
            if a != b and re.search(rf"\b{re.escape(b)}\b", da) and not re.search(rf"\b{re.escape(a)}\b", db):
                add("info", f"skills/{a}/SKILL.md", f"description names {b}, but {b}'s description does not name {a}")


def check_prose(path, text):
    where = rel(path)
    _, fm_lines = frontmatter(text)
    lines = strip_code(text)
    raw = text.splitlines()
    for i, line in enumerate(lines, 1):
        if i <= fm_lines:
            continue
        if len(re.findall(r"(?<!~)~(?!~)", line)) >= 2:
            add("error", f"{where}:{i}", "two single tildes on one line")
    for i in range(fm_lines, len(lines) - 1):
        a, b = lines[i], lines[i + 1]
        if not a.strip() or not b.strip():
            continue
        # A list item, table row, heading, quote, or HTML block starts a new line on purpose.
        if re.match(r"\s*([-*+|#>]|\d+\.\s|<)", b) or a.lstrip().startswith(("|", "#", "<")):
            continue
        # A line ending in two spaces or a backslash is an explicit Markdown line break.
        if raw[i].endswith(("  ", "\\")):
            continue
        add("warn", f"{where}:{i + 1}", "possible hard wrap (prose continues on the next line)")


def check_repeated_sentences(texts):
    index = collections.defaultdict(set)
    for f, text in texts.items():
        for line in strip_code(text):
            for s in re.split(r"(?<=[.;:])\s+", line.strip("-* ").strip()):
                if len(s.strip()) >= 70:
                    index[s.strip().lower()].add(rel(f))
    for s, wheres in index.items():
        if len(wheres) > 1:
            add("info", ", ".join(sorted(wheres)), f"same sentence in several files: {s[:110]}")


def load_denylist():
    """One term per line; `#` starts a comment. `re:` marks a regular expression, anything else is a
    case-insensitive literal matched on word boundaries where it starts or ends with a word character."""
    if not DENYLIST.is_file():
        add("warn", str(DENYLIST), "denylist not found; company, people, and project names are not checked")
        return []
    patterns = []
    for n, line in enumerate(DENYLIST.read_text(encoding="utf-8").splitlines(), 1):
        term = line.split("#", 1)[0].strip() if not line.lstrip().startswith("re:") else line.strip()
        if not term:
            continue
        try:
            if term.startswith("re:"):
                patterns.append(re.compile(term[3:], re.I))
            else:
                start = r"\b" if re.match(r"\w", term) else ""
                end = r"\b" if re.search(r"\w$", term) else ""
                patterns.append(re.compile(start + re.escape(term) + end, re.I))
        except re.error as e:
            add("error", f"{DENYLIST}:{n}", f"invalid pattern: {e}")
    return patterns


def check_public(path, text, denylist):
    where = rel(path)
    for pattern in denylist:
        if pattern.search(where):
            add("error", where, f"file name matches denylisted term {pattern.pattern!r}")
    if text is None:
        return
    for i, line in enumerate(text.splitlines(), 1):
        for m in EMAIL.finditer(line):
            if m.group(1).lower() not in ALLOWED_EMAIL_DOMAINS:
                add("error", f"{where}:{i}", f"email address {m.group(0)}")
        for m in HOME_PATH.finditer(line):
            if m.group(1).lower() not in GENERIC_USERS:
                add("error", f"{where}:{i}", f"home directory with a user name: {m.group(0)}")
        for m in KOREAN_NAME_ACCOUNT.finditer(line):
            if m.group(2).lower() not in FILE_EXTENSIONS:
                add("error", f"{where}:{i}", f"looks like a person's name and account: {m.group(0)}")
        for m in URL.finditer(line):
            host = m.group(1).split(":")[0].lower()
            if host not in ALLOWED_URL_HOSTS and not host.startswith(("localhost", "127.0.0.1", "<", ".")):
                add("error", f"{where}:{i}", f"URL host {host} is not in the allowed list")
        for pattern in denylist:
            m = pattern.search(line)
            if m:
                add("error", f"{where}:{i}", f"denylisted term: {m.group(0)}")


def main():
    files = repo_files()
    texts = {p: read_text(p) for p in files}

    skill_dirs = load_skills()
    managed = {p: t for p, t in texts.items() if t is not None and (p == RULES or SKILLS in p.parents)}

    if RULES.is_file():
        rules_text = texts.get(RULES) or RULES.read_text(encoding="utf-8")
        rules_lines = len(rules_text.splitlines())
        print(f"{rel(RULES)}: {len(rules_text.encode())} bytes, {rules_lines} lines")
        if rules_lines > RULES_LINE_LIMIT:
            add("warn", rel(RULES), f"{rules_lines} lines > {RULES_LINE_LIMIT}")
        rules_headings = heading_names(rules_text)
    else:
        add("error", rel(RULES), "missing")
        rules_headings = set()

    descriptions = check_skill_frontmatter(skill_dirs, managed)
    check_links(skill_dirs, managed)
    check_cross_references(skill_dirs, managed, rules_headings)
    check_boundaries(descriptions)
    check_repeated_sentences({p: t for p, t in managed.items() if p.suffix == ".md"})

    for p, t in texts.items():
        if t is not None and p.suffix == ".md":
            check_prose(p, t)

    denylist = load_denylist()
    for p, t in texts.items():
        check_public(p, t, denylist)

    order = {"error": 0, "warn": 1, "info": 2}
    for kind, where, msg in sorted(findings, key=lambda x: (order[x[0]], x[1])):
        print(f"[{kind}] {where}: {msg}")
    counts = collections.Counter(kind for kind, _, _ in findings)
    print(f"{counts['error']} errors, {counts['warn']} warnings, {counts['info']} info")
    return 1 if counts["error"] else 0


if __name__ == "__main__":
    sys.exit(main())
