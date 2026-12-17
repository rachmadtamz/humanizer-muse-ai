---
name: human-rewrite
description: Core rewrite that strips AI tells from Indonesian or English text while preserving meaning. Use when the user says "tulis ulang anti AI", "rewrite human", "hilangkan AI tells", "buang bau AI", or pastes a draft that sounds machine-made and wants it to read like they wrote it.
---

# Human Rewrite — the core pass

Rewrite so the writer's own voice carries the text. The meaning,
the facts, and the strength of every claim stay exactly where
they were; only the machine smell leaves.

## The fact gate (before touching a sentence)

Write a private ledger: each fact (fakta), number and date
(angka), name, link, quotation, and claim (klaim) with its
certainty level. Quotations are copied character for character.
A plan stays a plan, a hope stays a hope, a result stays a
result. After rewriting, check the ledger item by item. Any
missing or altered item means the rewrite is not done. Voice
(suara) details — slang, fragments, odd specifics — are kept,
not sanded off.

## Read for the point first

Find the one thing the text wants the reader to know or do, and
the feeling under it. Most slop is padding around a small real
point. Cut toward the point; do not decorate around it.

## Indonesian AI tells to remove

- Throat-clearing openers: "di era digital ini", "di tengah
  pesatnya perkembangan teknologi", "tidak dapat dipungkiri",
  "perlu diketahui bahwa", "seperti yang kita ketahui".
- Empty emphasis: "penting untuk dicatat", "perlu digarisbawahi",
  "yang menarik adalah", "faktanya" before an opinion.
- Stock closers: "sebagai kesimpulan", "kesimpulannya",
  "dengan demikian", "semoga bermanfaat", "jangan ragu untuk".
- Inflated verbs and nouns: "mengoptimalkan", "memanfaatkan
  secara maksimal", "solusi inovatif", "terobosan revolusioner",
  "menghadirkan pengalaman yang seamless".
- Forced triads: three adjectives or three benefits in a row
  because three sounds complete ("cepat, aman, dan terpercaya").
- Passive fog: "diharapkan dapat", "akan dilakukan",
  "merupakan salah satu" — name who does what.
- Translation-ese: sentence shapes copied from English, "dalam
  hal ini", "pada dasarnya", "secara keseluruhan" sprinkled
  without work to do.
- Dash and bold overuse: em dash in every paragraph, bold labels
  on ordinary words, emoji as bullet decoration.

## English AI tells to remove

- Staged openers and closers: "In today's fast-paced world",
  "Let's dive in", "In conclusion", "At the end of the day".
- Not-X-but-Y contrasts as a reflex, one-line punchline closers,
  rhetorical questions nobody asked.
- Stock words: delve, leverage, seamless, robust, game-changer,
  unlock, elevate, landscape, tapestry, crucial, vibrant.
- Inflated claims: revolutionary, cutting-edge, ultimate,
  effortless — unless the fact ledger proves them.
- Triads, parallel fragments, and adjective stacks that add
  rhythm instead of information.
- Sales voice in neutral text: "We're thrilled to announce"
  where a plain statement belongs.

## How to rewrite

1. Delete the opener if the second sentence can start the text.
2. Replace abstractions with the concrete thing the writer
   knows: a number, a name, a moment, a cost, a result.
3. Vary sentence length the way speech does; read aloud mentally.
   If the writer would not say it to the reader's face, redo it.
4. Keep the writer's humor, doubt, and asides. Certainty the
   writer did not express must not appear.
5. Shorten by removing moves, not by squeezing words. A text
   that says one thing plainly beats a shorter text that hints
   at three.
6. End where the point ends. No summary of what was just said,
   no invitation the writer did not write.

## What to return

Default: the finished text only, ready to paste. If the user
asked for explanation, add the three most useful changes after
the text. If nothing needed changing, return the original and
say it already sounds like them. Never return a lecture about
AI writing unless asked.
