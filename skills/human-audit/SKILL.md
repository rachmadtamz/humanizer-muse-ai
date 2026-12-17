---
name: human-audit
description: Measured slop audit with findings per pattern and a before-after fact check. Use when the user says "audit slop", "cek bau AI", "skor AI slop", "periksa pelestarian fakta", or wants to know how machine-made a text sounds without rewriting it yet, Indonesian or English.
---

# Human Audit — measure the smell, check the facts

Audit answers two questions with evidence: where does this text
sound machine-made, and did an edit preserve what the original
said? Audit reports; it does not rewrite unless asked next.

## The fact gate

The audit itself must be exact: quote each finding, count it,
and never invent a fact (fakta), number (angka), or claim
(klaim) while criticizing one. When comparing before and
after, list every number, name, date, quotation, and claim in
both versions and mark each as preserved, changed, or lost.
Voice (suara) markers removed by an edit count as findings too.

## Pattern checklist

Indonesian patterns: throat-clearing openers ("di era digital
ini", "tidak dapat dipungkiri"), empty emphasis ("penting
untuk dicatat"), stock closers ("sebagai kesimpulan", "semoga
bermanfaat"), inflated verbs ("mengoptimalkan secara maksimal"),
forced triads, passive fog ("diharapkan dapat"), translation-ese
("dalam hal ini", "pada dasarnya"), dash and bold overuse,
emoji decoration.

English patterns: staged openers ("In today's fast-paced
world", "Let's dive in"), not-X-but-Y reflex, one-line
punchline closers, stock words (delve, leverage, seamless,
robust, game-changer, unlock), inflated claims, triads,
adjective stacks, sales voice in neutral text.

Shared patterns: every paragraph the same length, transitions
that glue instead of turn, summary endings, engagement bait,
hashtag piles, certainty the writer never expressed, specific
details replaced by category words.

## Simple score

Count findings per 100 words, grouped by pattern. Report a
plain band, not false precision:

- **Clean** — under 1 finding per 100 words, no structural
  pattern. Ship it.
- **Light** — 1 to 3 per 100 words. A quick pass fixes it.
- **Noticeable** — 4 to 7 per 100 words, or one structural
  pattern throughout. Standard rewrite.
- **Heavy** — over 7 per 100 words, or facts padded with
  filler. Rewrite from the point, not sentence by sentence.

The score describes this text against these patterns. It is
not a detector verdict about who or what wrote it, and must
never be presented as one.

## Report shape

Use [templates/audit-report.md](../../templates/audit-report.md):
band and counts first, findings grouped with short quotations,
the three highest-impact fixes, then the fact-preservation
table when a before/after pair exists. End with the recommended
next route (`human-rewrite`, `human-social`, `human-article`,
or ship as-is) and the mode that fits.
