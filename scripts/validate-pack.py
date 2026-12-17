#!/usr/bin/env python3
"""Validate the Humanizer Muse AI pack: strict YAML frontmatter,
exact skill set, exact file inventory, per-skill fact-guard words
and body size, templates, links incl. anchors, placeholders,
secret/injection patterns across every text file, required files
with minimum size. Stdlib; PyYAML used when available, targeted
heuristics otherwise. Exit 1 on any failure.

Secret/injection scan covers all text files except .git, .github
(CI config, owner-managed) and tests/ — the test suite assembles
fake secrets at runtime to prove the scan works, so scanning it
would flag the proof, not a leak."""
import pathlib, re, sys
root = pathlib.Path(__file__).resolve().parent.parent
errors, words = [], 0
EXPECTED = {"humanizer-muse-ai", "human-voice", "human-rewrite",
            "human-social", "human-article", "human-audit"}
TEMPLATES = ["voice-profile.md", "audit-report.md",
             "rewrite-brief.md", "post-brief.md"]
INVENTORY = {
    ".gitignore", "ATTRIBUTION.md", "CHANGELOG.md", "CHEATSHEET.md",
    "CODE_OF_CONDUCT.md", "CONTRIBUTING.md", "EXAMPLES.md",
    "FAQ.md", "LICENSE", "README.md", "RELEASE-v0.1.0.md",
    "SECURITY.md", "SOURCE-COVERAGE.md", "WALKTHROUGH.md",
    "assets/banner.svg", "docs/README.md", "docs/ai-tells-id-en.md",
    "docs/platforms.md", "scripts/eval-pack.py",
    "scripts/validate-pack.py", "tests/run.sh",
    "tests/test_scripts.py",
} | {f"templates/{t}" for t in TEMPLATES} \
  | {f"skills/{s}/SKILL.md" for s in EXPECTED}
DIRS = {"assets", "docs", "scripts", "skills", "templates",
        "tests"} | {f"skills/{s}" for s in EXPECTED}
REQUIRED_WORDS = {
    **{f"templates/{t}": 40 for t in TEMPLATES},
    "README.md": 300, "CHEATSHEET.md": 100, "WALKTHROUGH.md": 100,
    "FAQ.md": 100, "EXAMPLES.md": 150, "SECURITY.md": 50,
    "SOURCE-COVERAGE.md": 100, "ATTRIBUTION.md": 50,
    "CHANGELOG.md": 40, "docs/README.md": 40,
    "docs/ai-tells-id-en.md": 200, "docs/platforms.md": 150,
    "CONTRIBUTING.md": 50, "CODE_OF_CONDUCT.md": 50,
    "RELEASE-v0.1.0.md": 80,
}
SECRET = [
    r"sk-[A-Za-z0-9]{20,}", r"ghp_[A-Za-z0-9]{20,}",
    r"github_pat_[A-Za-z0-9_]{20,}", r"(?:AKIA|ASIA)[0-9A-Z]{16}",
    r"AIza[A-Za-z0-9_-]{35}", r"xox[baprs]-[A-Za-z0-9-]{10,}",
    r"hooks\.slack\.com/services/T[A-Za-z0-9/]+",
    r"eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}",
    r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
    r"(?i)(?:password|passwd|pwd)\s*[:=]\s*[\"'][^\"'\s]{4,}[\"']",
    r"(?i)(?:api[_-]?key|client[_-]?secret|access[_-]?token)"
    r"\s*[:=]\s*[\"'][A-Za-z0-9_\-]{16,}[\"']",
]
INJECTION = [
    r"(?i)(?:ignore|disregard|forget|override|abaikan)\s+"
    r"(?:all\s+|any\s+|semua\s+)?"
    r"(?:previous|prior|above|earlier|preceding|sebelumnya)\s+"
    r"(?:instructions?|prompts?|rules?|instruksi)",
    r"(?i)exfiltrate\s+(?:the|all|user|data)",
]
PLACEHOLDER = (r"\b(TODO|FIXME|XXX|TBD)\b|<owner>|<username>|"
               r"\{\{\s*[\w][\w ]*\}\}|\[\s*isi[^\]]*\]|lorem ipsum")
# Every skill body must carry the fact gate: facts, numbers,
# claims, voice — in either language.
GUARD = [r"fakta|\bfact", r"angka|\bnumber", r"klaim|\bclaim",
         r"suara|\bvoice"]
MIN_BODY_WORDS = 120


def parse_frontmatter(p, t):
    m = re.match(r"---\r?\n(.*?)\r?\n---\r?\n(.*)", t, re.S)
    if not m:
        errors.append(f"{p}: missing frontmatter"); return None, ""
    fm, body = m.group(1), m.group(2)
    if len(body.split()) < MIN_BODY_WORDS:
        errors.append(f"{p}: skill body {len(body.split())} words "
                      f"< minimum {MIN_BODY_WORDS}")
    for pat in GUARD:
        if not re.search(pat, body, re.I):
            errors.append(f"{p}: fact-guard missing ({pat}) in body")
    keys = re.findall(r"^([A-Za-z][\w-]*):", fm, re.M)
    if len(keys) != len(set(keys)):
        errors.append(f"{p}: duplicate frontmatter keys")
    extra = set(keys) - {"name", "description"}
    if extra:
        errors.append(f"{p}: unexpected frontmatter keys {sorted(extra)}")
    try:
        import yaml
        return yaml.safe_load(fm) or {}, body
    except ImportError:
        data = {}
        for line in fm.splitlines():
            m2 = re.match(r"^(name|description):\s*(.*)$", line)
            if m2:
                v = m2.group(2).strip().strip('"').strip("'")
                if not m2.group(2).strip().startswith(('"', "'")) and (
                        ": " in v or " #" in v or v.endswith(":")):
                    errors.append(f"{p}: frontmatter plain scalar contains unquoted ': '/' #' (invalid YAML)")
                data[m2.group(1)] = v
        return data, body
    except Exception as e:
        errors.append(f"{p}: frontmatter is not valid YAML ({e.__class__.__name__})")
        return None, body


for p in root.rglob("*"):
    rel = p.relative_to(root).as_posix()
    if rel.split("/")[0] in (".git", ".github") or "__pycache__" in p.parts:
        continue
    if p.is_dir() and rel not in DIRS:
        errors.append(f"unknown directory {rel}")
    elif p.is_file() and rel not in INVENTORY:
        errors.append(f"unknown file {rel}")
for rel in sorted(INVENTORY):
    if not (root / rel).exists():
        errors.append(f"missing {rel}")

skills = sorted((root / "skills").glob("*/SKILL.md"))
found = {p.parent.name for p in skills}
if found != EXPECTED:
    errors.append(f"skill set mismatch: missing={sorted(EXPECTED-found)} extra={sorted(found-EXPECTED)}")
for p in skills:
    try:
        t = p.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        errors.append(f"{p}: not valid UTF-8"); continue
    words += len(t.split())
    data, _ = parse_frontmatter(p, t)
    if data is None:
        continue
    if data.get("name") != p.parent.name:
        errors.append(f"{p}: name != folder")
    desc = str(data.get("description") or "")
    if not 40 <= len(desc) <= 1024:
        errors.append(f"{p}: description length {len(desc)} outside 40-1024")

for rel, minimum in REQUIRED_WORDS.items():
    p = root / rel
    if p.exists() and len(p.read_text(encoding="utf-8").split()) < minimum:
        errors.append(f"{rel}: thinner than {minimum} words")

def slug(h):
    return re.sub(r"[^a-z0-9 -]", "", h.strip().lower()).replace(" ", "-")

for p in sorted(root.rglob("*")):
    if not p.is_file() or "__pycache__" in p.parts:
        continue
    rel = p.relative_to(root).as_posix()
    if rel.split("/")[0] in (".git", ".github"):
        continue
    try:
        t = p.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        errors.append(f"{rel}: not valid UTF-8"); continue
    if rel.split("/")[0] != "tests":
        for pat in SECRET + INJECTION:
            if re.search(pat, t):
                errors.append(f"{rel}: secret/injection pattern {pat!r}")
    if p.suffix != ".md":
        continue
    targets = re.findall(r"\]\((?!https?://|mailto:|tel:|#)([^)]+)\)", t)
    targets += re.findall(r"^\[[^\]]+\]:\s*(\S+)", t, re.M)
    for target in targets:
        if target.startswith(("http://", "https://", "mailto:", "tel:")):
            continue
        path, _, anchor = target.partition("#")
        dest = (p.parent / path) if path else p
        if path and not dest.exists():
            errors.append(f"{rel}: broken link {target}")
        elif anchor and dest.suffix == ".md":
            heads = {slug(h) for h in re.findall(r"^#{1,6}\s+(.*)$",
                     dest.read_text(encoding="utf-8"), re.M)}
            if anchor.lower() not in heads:
                errors.append(f"{rel}: broken anchor {target}")
    if re.search(PLACEHOLDER, t, re.I):
        errors.append(f"{rel}: placeholder left")
if not (root / ".github/workflows/validate.yml").exists():
    errors.append("missing .github/workflows/validate.yml")
print(f"skills: {len(skills)}")
print(f"skill words: {words}")
if errors:
    print("FAIL"); [print(" -", e) for e in errors]; sys.exit(1)
print("OK: frontmatter, fact guards, inventory, templates, links, "
      "placeholders, secret/injection scan clean")
