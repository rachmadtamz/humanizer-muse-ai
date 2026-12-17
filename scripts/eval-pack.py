#!/usr/bin/env python3
"""Measured evaluation of the Humanizer Muse AI pack. Numbers,
not claims. Checks: skill count, frontmatter, description length,
quoted trigger uniqueness across skills, trigger collision with
sibling-pack keywords (efisiensi, coding, video, bug hunter),
description overlap (Jaccard on content words), words per skill,
internal links, placeholders, version consistency (README badge +
version line + CHANGELOG head), required files.
Exit 0 = pass, 1 = check failed, 2 = usage error.

Usage:
    python3 scripts/eval-pack.py          # human report
    python3 scripts/eval-pack.py --json   # machine-readable
"""
import itertools
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
STOP = set("the a an and or of to in for with when use user says this that "
           "before after into from your you are is be on by at as it".split())
REQUIRED = [
    "README.md", "CHANGELOG.md", "CHEATSHEET.md", "WALKTHROUGH.md",
    "FAQ.md", "EXAMPLES.md", "SECURITY.md", "SOURCE-COVERAGE.md",
    "ATTRIBUTION.md", "LICENSE", "docs/README.md",
    "docs/ai-tells-id-en.md", "docs/platforms.md",
    "scripts/validate-pack.py", "scripts/eval-pack.py",
    "tests/test_scripts.py", "tests/run.sh", "CONTRIBUTING.md",
    "CODE_OF_CONDUCT.md", "RELEASE-v0.1.0.md", "assets/banner.svg",
    ".github/workflows/validate.yml", ".github/dependabot.yml",
    ".github/pull_request_template.md",
    ".github/ISSUE_TEMPLATE/bug_report.md",
    ".github/ISSUE_TEMPLATE/feature_request.md",
]
# Trigger phrases owned by the four sibling packs; claiming one
# here would make discovery ambiguous across the family.
SIBLING_TRIGGERS = {
    "mode hemat", "mode fokus", "mode max", "gas penuh",
    "coding", "debug", "refactor", "bug hunter", "bug bounty",
    "berburu bug", "fuzz", "video", "render video", "caption video",
    "efisiensi", "hemat token",
}


def norm(t):
    return " ".join(re.findall(r"[a-z0-9]+", t.lower()))


def main(argv):
    if any(a in ("-h", "--help") for a in argv):
        print(__doc__)
        return 0
    unknown = [a for a in argv if a not in ("--json",)]
    if unknown:
        print(f"Unknown option: {unknown[0]} (try --help)", file=sys.stderr)
        return 2

    errors, skills = [], []
    for p in sorted((ROOT / "skills").glob("*/SKILL.md")):
        text = p.read_text(encoding="utf-8")
        m = re.match(r"---\n(.*?)\n---\n", text, re.S)
        if not m:
            errors.append(f"{p.parent.name}: missing frontmatter")
            continue
        try:
            import yaml as _yaml
            _yaml.safe_load(m.group(1))
        except ImportError:
            for _line in m.group(1).splitlines():
                _m = re.match(r"^(name|description):\s*(.*)$", _line)
                if _m and not _m.group(2).startswith(('"', "'")) and (
                        ": " in _m.group(2) or " #" in _m.group(2)):
                    errors.append(f"{p.parent.name}: frontmatter not valid YAML (unquoted ': ')")
        except Exception:
            errors.append(f"{p.parent.name}: frontmatter not valid YAML")
        name = re.search(r"^name:\s*(\S+)", m.group(1), re.M)
        desc = re.search(r"^description:\s*(.+)", m.group(1), re.M)
        if not name or name.group(1) != p.parent.name:
            errors.append(f"{p.parent.name}: name != folder")
        if not desc or len(desc.group(1)) < 40:
            errors.append(f"{p.parent.name}: description too short")
            continue
        d = desc.group(1)
        skills.append({
            "name": p.parent.name,
            "words": len(text.split()),
            "description_chars": len(d),
            "triggers": [norm(t) for t in re.findall(r'"([^"]+)"', d)],
            "content_words": sorted({w for w in re.findall(r"[a-z][a-z-]{2,}", d.lower())
                                     if w not in STOP}),
        })
    if len(skills) != 6:
        errors.append(f"skill count {len(skills)} != 6")

    seen = {}
    for s in skills:
        for t in s["triggers"]:
            if t in seen:
                errors.append(f"trigger {t!r} claimed by {seen[t]} and {s['name']}")
            seen[t] = s["name"]
            if t in SIBLING_TRIGGERS:
                errors.append(f"trigger {t!r} in {s['name']} collides with a sibling pack")

    overlaps = []
    for a, b in itertools.combinations(skills, 2):
        wa, wb = set(a["content_words"]), set(b["content_words"])
        j = len(wa & wb) / len(wa | wb) if wa | wb else 0.0
        overlaps.append({"pair": [a["name"], b["name"]], "jaccard": round(j, 3)})
    max_overlap = max(overlaps, key=lambda o: o["jaccard"], default=None)
    if max_overlap and max_overlap["jaccard"] >= 0.35:
        errors.append(f"description overlap too high: {max_overlap}")

    broken, placeholders = [], []
    md_files = [p for p in ROOT.rglob("*.md") if ".git" not in p.parts]
    for p in md_files:
        t = p.read_text(encoding="utf-8")
        for target in re.findall(r"\]\((?!https?://|#)([^)]+)\)", t):
            if not (p.parent / target.split("#")[0]).exists():
                broken.append(f"{p.relative_to(ROOT)} -> {target}")
        if re.search(r"\b(TODO|FIXME|XXX)\b|<owner>|<username>", t):
            placeholders.append(str(p.relative_to(ROOT)))
    errors += [f"broken link {b}" for b in broken]
    errors += [f"placeholder in {p}" for p in placeholders]

    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    badge = re.search(r"badge/version-([\d.]+)-", readme)
    line = re.search(r"^Version ([\d.]+) ", readme, re.M)
    head = re.search(r"^## ([\d.]+) ", changelog, re.M)
    versions = {"badge": badge.group(1) if badge else None,
                "readme": line.group(1) if line else None,
                "changelog": head.group(1) if head else None}
    if len(set(versions.values())) != 1 or None in versions.values():
        errors.append(f"version mismatch: {versions}")

    if len(list((ROOT / "templates").glob("*.md"))) < 4:
        errors.append("templates missing: expected at least 4")
    missing = [r for r in REQUIRED if not (ROOT / r).exists()]
    errors += [f"missing {r}" for r in missing]

    report = {
        "version": versions["readme"],
        "skills": [{k: s[k] for k in ("name", "words", "description_chars")}
                   | {"triggers": len(s["triggers"])} for s in skills],
        "skill_count": len(skills),
        "total_skill_words": sum(s["words"] for s in skills),
        "heaviest_skill": max(skills, key=lambda s: s["words"])["name"] if skills else None,
        "unique_triggers": len(seen),
        "sibling_trigger_collisions": [e for e in errors if "sibling" in e],
        "max_description_overlap": max_overlap,
        "markdown_files": len(md_files),
        "templates": len(list((ROOT / "templates").glob("*.md"))),
        "broken_links": broken,
        "placeholders": placeholders,
        "versions": versions,
        "missing_required": missing,
        "errors": errors,
        "ok": not errors,
    }
    if "--json" in argv:
        print(json.dumps(report, indent=2))
    else:
        print(f"Humanizer Muse AI eval — version {report['version']}")
        for s in report["skills"]:
            print(f"  {s['name']:<22} {s['words']:>5} words  "
                  f"{s['triggers']:>2} triggers  desc {s['description_chars']} chars")
        print(f"  total skill words: {report['total_skill_words']} "
              f"(heaviest: {report['heaviest_skill']})")
        print(f"  unique quoted triggers: {report['unique_triggers']}")
        print(f"  max description overlap: {max_overlap['pair']} "
              f"jaccard={max_overlap['jaccard']}")
        print(f"  markdown files: {report['markdown_files']}, "
              f"templates: {report['templates']}, broken links: {len(broken)}")
        if errors:
            print("FAIL")
            for e in errors:
                print(" -", e)
        else:
            print("OK: all eval checks pass")
    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
