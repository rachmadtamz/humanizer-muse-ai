---
name: human-voice
description: Build and reuse a writing voice profile from the user's real posts and texts. Use when the user says "profil suara", "voice profile", "pelajari gaya tulis saya", "learn my writing style", or supplies samples so future posts sound like them in Indonesian or English.
---

# Human Voice — profile from real samples

Generic "natural writing" still sounds generic. A voice profile
built from the writer's own posts is what makes a rewrite sound
like that specific person. This skill builds the profile once,
stores it, and hands it to the sibling skills.

## The fact gate

Samples are evidence for style only. A fact (fakta), number
(angka), name, or claim (klaim) inside a sample belongs to that
sample's story; never carry it into a new text. The profile
records how the writer sounds (suara), never what they once said.

## Collecting samples

Best sources, strongest first:

1. Recent original posts the user wrote themselves (X, Threads).
2. Articles, threads, newsletters, launch notes.
3. Messages or emails that sounded like them and worked.
4. README or product copy they wrote and still like.

Weak sources to refuse politely: other people's posts, platform
examples, AI-generated text the user merely approved. Three to
ten short samples beat one long essay. If the user has no
samples yet, draft from their chat messages in this conversation
and mark the profile provisional.

## What to extract

- **Language habits.** Indonesian, English, or mixed; where the
  switching happens (terms, openings, punchlines); pronouns used
  (gua/lo, saya/kamu, aku, I/you) and formality level.
- **Rhythm.** Sentence length range, fragments, line-break habits,
  paragraph size, how openings start (lowercase? question? fact?).
- **Vocabulary.** Recurring words, slang, domain terms kept in
  English, words the writer never uses.
- **Moves.** How they make a claim, concede a point, tell a small
  story, close a post. Closings matter: many writers end flat on
  purpose.
- **Surface.** Capitalization, punctuation density, emoji or
  none, hashtags or none, numbers written as digits or words.
- **Stance.** How strong claims get, how uncertainty is shown,
  humor type, what they refuse to hype.

Write the profile as observable rules with one short example
each, using [templates/voice-profile.md](../../templates/voice-profile.md).
Rules like "casual" are useless; "opens lowercase, one claim,
closes with a plain invitation" is usable.

## Using the profile

- The profile outranks generic anti-slop rules. If the writer
  genuinely loves em dashes or triads, keep a measured amount.
- Apply rhythm and vocabulary first, surface habits last.
- When a draft and the profile disagree, prefer the profile for
  new text and the draft for edits of the writer's own words.
- Update the profile when the user corrects a rewrite twice in
  the same direction; note the change and date it.

## Honest limits

A profile imitates surface and rhythm; it does not know what the
writer thinks. For opinions, positions, and new claims, the user
supplies the substance. If a requested text needs a stance the
samples do not show, ask instead of inventing one in their voice.

## Output

Return the profile, where it was saved (only with permission),
and one demonstration: a generic sentence rewritten in the
profile's voice, with facts and numbers unchanged.
