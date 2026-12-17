# Humanizer Muse AI

![Humanizer Muse AI — 6 skills: voice, rewrite, social, article, audit](assets/banner.svg)

![version](https://img.shields.io/badge/version-0.1.0-blue)
![skills](https://img.shields.io/badge/skills-6-green)
![license](https://img.shields.io/badge/license-MIT-lightgrey)
![for Muse](https://img.shields.io/badge/for-muse.ai-purple)

*Six skills for Muse that make text read like the person
behind it: voice profile, rewrite, social posts, long-form,
and a measured slop audit. Indonesian and English, social-first,
facts untouched.*

Version 0.1.0 — see [CHANGELOG.md](CHANGELOG.md).

## 60 seconds

**What:** the anti-AI-slop layer for [Muse](https://muse.ai).
It rewrites machine-sounding text so it reads like its writer,
in Indonesian or English, with a hard fact gate: numbers, names,
dates, quotations, and claims survive every edit unchanged.
**For whom:** anyone posting or publishing with Muse's help —
especially X and social creators in niches like AI agents and
crypto, where invented details and template voice both hurt.
**Difference:** bilingual from the start, including Indonesian
AI tells ("di era digital ini", "tidak dapat dipungkiri",
"sebagai kesimpulan", forced triads, passive fog), a voice
profile built from your real posts, platform-native shapes,
and an audit that counts patterns instead of vibes. Distilled
from blader/humanizer, ECC brand-voice, content-engine, and
article-writing, rewritten fresh for Muse. See
[SOURCE-COVERAGE.md](SOURCE-COVERAGE.md) and
[ATTRIBUTION.md](ATTRIBUTION.md).

**Install — copy this to Muse:**

> Install this skill pack: https://github.com/rachmadtamz/humanizer-muse-ai
> Then verify all 6 skills are active: humanizer-muse-ai,
> human-voice, human-rewrite, human-social, human-article,
> human-audit.

> Instal paket skill ini: https://github.com/rachmadtamz/humanizer-muse-ai
> Lalu verifikasi 6 skill aktif: humanizer-muse-ai, human-voice,
> human-rewrite, human-social, human-article, human-audit.

**After installing, say this (standard activation)** — installing
only puts the skills in place; this prompt verifies them first,
then sets the standing rule:

> Activate this pack: run its validator + eval and report the
> results as they are. Verify all 6 skills are active and list
> them. Standing rule: every public text I ask you to write or
> edit — posts, captions, threads, articles — passes the
> humanizer first, in my voice, Indonesian or English, with
> facts, numbers, names, and claims unchanged. No engagement
> bait, no invented details. Pick depth automatically: quick
> for posts, standard for articles, deep only for important
> pieces or when I say "mode deep" / "gas penuh". Do not run
> any other script without my permission.

**Installing the whole family (all five packs)? Use this one
prompt instead** — it installs and activates everything:

> Install and activate all five Muse skill packs: https://github.com/rachmadtamz/efisiensi-muse-ai https://github.com/rachmadtamz/coding-muse-ai https://github.com/rachmadtamz/video-muse-ai https://github.com/rachmadtamz/bug-hunter-muse-ai https://github.com/rachmadtamz/humanizer-muse-ai Run each pack's validator and eval where provided and report the results as they are. Turn on lean mode + focus mode and save them as my standing preference. Verify all 39 skills are active (6 efisiensi + 9 coding + 9 video + 9 hunter + 6 humanizer) and list them. Pick depth automatically; max only for large or high-value work or when I say "mode max" / "gas penuh". For bug hunting, always start from the scope gate. Every public text passes the humanizer in my voice with facts unchanged. Do not offer choices and do not run any other script without my permission. Report each pack's version, validator/eval results, and the full skill list.

> Instal dan aktifkan kelima paket skill Muse: https://github.com/rachmadtamz/efisiensi-muse-ai https://github.com/rachmadtamz/coding-muse-ai https://github.com/rachmadtamz/video-muse-ai https://github.com/rachmadtamz/bug-hunter-muse-ai https://github.com/rachmadtamz/humanizer-muse-ai Jalankan validator dan eval tiap paket bila tersedia, laporkan hasilnya apa adanya. Nyalakan mode hemat + mode fokus dan simpan sebagai preferensi tetap saya. Verifikasi 39 skill aktif (6 efisiensi + 9 coding + 9 video + 9 hunter + 6 humanizer) dan sebutkan daftarnya. Pakai kedalaman otomatis; mode max hanya untuk tugas besar/bernilai tinggi atau saat saya bilang "mode max" / "gas penuh". Untuk berburu bug, selalu mulai dari gerbang scope. Setiap teks publik melewati humanizer dengan suara saya dan fakta tidak berubah. Jangan beri pilihan dan jangan jalankan script lain tanpa izin saya. Laporkan versi tiap paket, hasil validator/eval, dan daftar lengkap skill.

Target platform: Meta's [Muse](https://muse.ai) personal agent.

**First try:** "Humanizer: tulis ulang post ini biar nggak
berbau AI." · [Cheat sheet](CHEATSHEET.md) ·
[Walkthrough](WALKTHROUGH.md) · [Examples](EXAMPLES.md) ·
[FAQ](FAQ.md) · [Docs index](docs/README.md) ·
[Bahasa Indonesia](#bahasa-indonesia)

## The six skills

| Skill | Job | Distilled from |
|---|---|---|
| `humanizer-muse-ai` | Router: language, format, mode, fact gate | — (new) |
| `human-voice` | Voice profile from your real posts | ECC brand-voice |
| `human-rewrite` | Core rewrite, ID + EN tells removed | blader/humanizer |
| `human-social` | X, Threads, IG, TikTok shapes, one claim | ECC content-engine |
| `human-article` | Articles, newsletters, long threads | ECC article-writing |
| `human-audit` | Pattern counts, score band, fact check | — (new) |

## Quickstart — say this, expect that

| You say | Skill | Muse does |
|---|---|---|
| "Humanizer, buang bau AI dari teks ini." | router → rewrite | Finished text, facts intact |
| "Pelajari gaya tulis saya dari post ini." | voice | Profile you can reuse |
| "Buat post X soal airdrop ini, jangan seperti AI." | social | One claim, your voice, ready to paste |
| "Artikel ini terlalu generik, perbaiki." | article | Point of view restored |
| "Audit slop teks ini, skornya berapa?" | audit | Counts per pattern, band, top fixes |
| "Mode deep: post launch ini harus sempurna." | deep | Voice profile, audit before/after |

## Modes

- `quick` — short text, worst tells fixed, light touch.
- `standard` — full pass plus fact check against the original.
- `deep` — voice profile, candidate openings, audit before and
  after, fact ledger compared line by line.

## The fact gate

Every skill carries the same gate: facts, numbers, dates,
names, links, quotations, and claims with their certainty
survive unchanged. Missing detail means simplify or ask, never
invent. In crypto and airdrop posts this is safety, not style:
a made-up deadline or eligibility rule can cost a reader money.

## The five-pack family

One owner per function, no overlap. Install any subset;
together they are 39 skills.

| You need | Pack | Skills |
|---|---|---|
| Output style, focus, memory | [efisiensi-muse-ai](https://github.com/rachmadtamz/efisiensi-muse-ai) | 6 |
| Building software, the fix | [coding-muse-ai](https://github.com/rachmadtamz/coding-muse-ai) | 9 |
| Any kind of video | [video-muse-ai](https://github.com/rachmadtamz/video-muse-ai) | 9 |
| Bug hunting and bounty | [bug-hunter-muse-ai](https://github.com/rachmadtamz/bug-hunter-muse-ai) | 9 |
| Public text that sounds human | [humanizer-muse-ai](https://github.com/rachmadtamz/humanizer-muse-ai) (this pack) | 6 |

Efisiensi owns how Muse reports to you; humanizer owns how
your public text sounds. Video owns production; scripts and
captions can pass through here for wording.

## Update

> Update this pack to the latest version from https://github.com/rachmadtamz/humanizer-muse-ai, run its validator/eval, and report the version before and after.

## Tools included

- `scripts/validate-pack.py` — strict YAML frontmatter, exact
  skill set, fact guards, templates, links and anchors,
  placeholders, secret scan.
- `scripts/eval-pack.py` — trigger uniqueness, sibling-pack
  trigger collisions, description overlap, version consistency.
- `tests/` — validator/eval tests including deliberate-failure
  cases. Run everything: `bash tests/run.sh`
- `templates/` — voice profile, audit report, rewrite brief,
  post brief.
- [docs/ai-tells-id-en.md](docs/ai-tells-id-en.md),
  [docs/platforms.md](docs/platforms.md),
  [EXAMPLES.md](EXAMPLES.md), [CHEATSHEET.md](CHEATSHEET.md),
  [WALKTHROUGH.md](WALKTHROUGH.md), [FAQ.md](FAQ.md),
  [SECURITY.md](SECURITY.md), [CONTRIBUTING.md](CONTRIBUTING.md),
  [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md),
  [SOURCE-COVERAGE.md](SOURCE-COVERAGE.md),
  [ATTRIBUTION.md](ATTRIBUTION.md).

## Honest limits

v0.1.0 is locally validated (validator, eval, tests) but not yet
proven on another person's Muse or against real audience
response. The audit score counts patterns in a text; it is not
a detector and cannot prove who wrote something. A voice
profile imitates rhythm and vocabulary, not opinions — the
writer still supplies the substance. No pack can make a post
good if the underlying claim is empty.

---

## Bahasa Indonesia

Humanizer Muse AI adalah lapisan anti AI slop untuk
[Muse](https://muse.ai): menulis ulang teks berbau AI agar
terdengar seperti penulisnya, dwibahasa Indonesia dan Inggris,
dengan gerbang fakta yang keras — angka, nama, tanggal,
kutipan, dan klaim tidak berubah. Enam skill: profil suara dari
post aslimu, tulis ulang inti, post sosial (X, Threads,
Instagram, TikTok), artikel panjang, dan audit slop terukur.
Cocok untuk kreator niche AI agent dan crypto, di mana detail
karangan dan suara template sama-sama merugikan.

**Instalasi satu langkah** — kirim ke Muse:

> Instal paket skill ini: https://github.com/rachmadtamz/humanizer-muse-ai
> Lalu verifikasi 6 skill aktif: humanizer-muse-ai, human-voice,
> human-rewrite, human-social, human-article, human-audit.

**Setelah instalasi, katakan ini (aktivasi baku)**:

> Aktifkan paket ini: jalankan validator dan eval-nya, laporkan
> hasilnya apa adanya. Verifikasi 6 skill aktif, sebutkan
> daftarnya. Aturan tetap: setiap teks publik yang saya minta
> tulis atau edit — post, caption, thread, artikel — melewati
> humanizer dulu, dengan suara saya, Indonesia atau Inggris,
> fakta, angka, nama, dan klaim tidak berubah. Tanpa engagement
> bait, tanpa detail karangan. Kedalaman otomatis: quick untuk
> post, standard untuk artikel, deep hanya untuk teks penting
> atau saat saya bilang "mode deep" / "gas penuh". Jangan
> jalankan script lain tanpa izin saya.

Contoh sebelum-sesudah ada di [EXAMPLES.md](EXAMPLES.md),
katalog pola di [docs/ai-tells-id-en.md](docs/ai-tells-id-en.md),
dan batas jujurnya: skor audit menghitung pola, bukan vonis
detektor; profil suara meniru ritme, bukan pendapat.
