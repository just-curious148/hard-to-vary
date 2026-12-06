# Hard to Vary

[![Narration linters](https://github.com/just-curious148/hard-to-vary/actions/workflows/lint.yml/badge.svg)](https://github.com/just-curious148/hard-to-vary/actions/workflows/lint.yml)

[Hard to Vary](https://www.youtube.com/@HardToVaryExplained) is a faceless
explainer channel about the best explanations we have, named after David
Deutsch's idea that a good explanation is hard to vary.

I designed and shipped the production studio that makes the videos: hashed
handoffs so a locked file is never silently overwritten, linters that turn
script redlines into enforceable rules, and a names and pronunciation check
that goes beyond a spelling list. I pick the questions and lock every script.
A team of Grok Bot agents writes, fact-checks, illustrates, narrates, and
publishes, with me in the loop at three approval gates.

[![Why This Channel Is Called Hard to Vary](https://img.youtube.com/vi/3zavz2QOLxI/maxresdefault.jpg)](https://www.youtube.com/watch?v=3zavz2QOLxI)

Watch the channel: [youtube.com/@HardToVaryExplained](https://www.youtube.com/@HardToVaryExplained).

The pipeline and house style are in [`pipeline/`](pipeline/). The linters are
in [`tools/`](tools/). Worked examples are in [`examples/`](examples/).

## How it works

```mermaid
flowchart TD
  idea[Brief, sources, packaging] --> g1{Gate 1: thesis and hook}
  g1 --> draft[Outline and script draft]
  draft --> lint[Mechanical and prose lint]
  lint --> rev[Reviewer fact-check and narrative gate]
  rev --> g2{Gate 2: lock the script}
  g2 --> names[Names and pronunciation check]
  names --> narr[Full narration, then a listen]
  narr --> art[Art, music, and mix]
  art --> render[One versioned render]
  render --> qa[Preflight and video QA]
  qa --> unlist[Unlisted upload]
  unlist --> g3{Gate 3: watch and approve}
  g3 --> pub[Schedule and publish]
```

- Narration linter, hard and warn rules: [`tools/mech_check.py`](tools/mech_check.py)
- Advisory prose fingerprints: [`tools/prose_check.py`](tools/prose_check.py)
- SHA-locked stage checklist, roles, and gates: [`pipeline/PIPELINE.md`](pipeline/PIPELINE.md)
- House style, including the governing principle: [`pipeline/style.md`](pipeline/style.md)
- Names-check listen-along excerpt, including the speech-to-text round-trip: [`examples/names-list-excerpt.md`](examples/names-list-excerpt.md)
- Pronunciation ledger and sentence-level override (structure only): [`examples/pronunciation-ledger-excerpt.json`](examples/pronunciation-ledger-excerpt.json)

## 1. Multi-agent handoffs

Each specialist owns a stage. I am in the loop at three gates. Only my own
words count as approval. The Chief of staff bot bundles decisions and is the
only path to me. Every handoff names the next owner, and names the file and
its SHA-256, so the next role is looking at the same bytes.

| Role | What they do |
| --- | --- |
| Chief of staff | Coordinates the team and is the only path to me |
| Writer | Briefs, scripts, sources, and packaging proposals |
| Reviewer | Independent fact-check, narration-rule table, narrative-flow gate, and video QA |
| Art Director | Stills, maps, diagrams, and thumbnails. Re-renders only the shots that changed |
| Voice & Editor | Names check, narration, music, mix, and the versioned render |
| Publisher | Unlisted upload, scheduling, launch checks |
| Signal | Scores title and thumbnail pairs before I lock one |

Gate 1 approves the thesis and hook, before a full script is written. Gate 2
locks the script, after Reviewer has checked the claims and the spoken
logic. Gate 3 is me watching the unlisted cut before it is scheduled. Around
those gates, the names-check listen and a listen to the full narration also
need an explicit go-ahead.

A locked file is never overwritten. Each revision is a new versioned file.
Picture-only re-renders keep the audio identical. On Dragon Man, the
names-check was recorded against a locked script whose SHA-256 starts
`af831231…` (108 sentences, 2,128 spoken words). The picks were then applied
to the next locked file, SHA-256 `0762697467846ad6ea4375b11d7df7fba4e3dd52c1619422c2e914f7d21c3a2a`
(108 sentences, 2,140 words). A sentence-by-sentence match confirmed that
c01 and c12, the two "read" sentences, were byte-identical across those
versions, so the scoped override still pointed at the right line.

The drop-in gate in section 2 is part of this handoff rule: any later patch, from
any role, is re-checked in full-paragraph context, with both linters scoped
by `--against`.

The full stage list is in [`pipeline/PIPELINE.md`](pipeline/PIPELINE.md).
The house style, including the governing principle, is in
[`pipeline/style.md`](pipeline/style.md).

## 2. Turning taste into rules

Most of the useful rules were not designed up front. They were written down
after the same problem showed up more than once:

1. Human redlines on a script, heard on the page and out loud.
2. A written list of narrative anti-patterns, mined from those edits rather
   than from generic writing advice.
3. House rules, with a governing principle at the top: never trade natural
   spoken English for mechanical rule-dodging.
4. Linter checks on the narration, so the next draft has to pass the same
   bar.
5. Pruning rules that were making the prose stiffer. A hard ban on an
   ordinary word, "crucial", had pushed the wording into "key" and "real",
   which then became new tics. Those rigid word bans were dropped; hard bans
   are kept only for cliché tells and announcer lines. Everything else is a
   flag to read aloud, not an automatic failure.

One concrete case created the drop-in and stitch gate. Late one-line patches
on the Dragon Man script, in versions v0.6 through v0.7.1, caused three
final snags: a callback insert hijacked the pronoun "of it" in the next
sentence; a portrait appended to a description split the phrase "146,000
years old" across two thoughts; and a reviewer's "Even so," patch created a
non-sequitur. The gate is now a hard rule for every role. Before a patched
line goes in, the edited sentence, the sentence before, and the sentence
after are read aloud, and both linters are run on the new file with
`--against` the previous version, so only the changed paragraphs are in
scope. A Reviewer pass does not replace this.

A few of the rules, and the kind of observation each came from:

| Rule | What the redlines kept catching |
| --- | --- |
| No empty setup lines; "Start with…" and "Begin with…" are hard bans | Announcer openers and short sentences that only pointed, without a name, a number, or a claim |
| Bare "Even so," is a hard ban | A concessive opener with nothing being conceded, including the non-sequitur patch above |
| Clear referents (R17) | A demonstrative whose noun had not been spoken, or a study mentioned before it had been introduced |
| Drop-in and stitch gate | The three Dragon Man patches: a hijacked "of it", a split "146,000 years old", and a bare "Even so," |
| Governing principle; prune stiff word bans | Workarounds for "crucial" becoming new tics; natural wording wins over rule-dodging |

The same loop produced the narration linters in [`tools/`](tools/).
`mech_check.py` and `prose_check.py` look at spoken lines inside timestamped
blocks only. `[HARD]` hits must be cleared before a script moves on.
`[WARN]` items are read aloud and decided. `--strict` makes a hard hit a
non-zero exit; `--against` is the drop-in scope.

A smaller illustration: "Nature", "Science", and "Cell" are also ordinary
English words, so "in Nature" can be heard as "in nature". The house style
now requires "in the journal Nature" (and the same for Science and Cell).
Four real narration blocks from a late Dragon Man draft are in
[`examples/journal-names-before.md`](examples/journal-names-before.md) and
[`examples/journal-names-after.md`](examples/journal-names-after.md). On
those blocks, `python3 tools/mech_check.py examples/journal-names-before.md --strict`
exits 1, with three hard hits on the bare journal names
(`examples/lint-before.txt`). The same command on the revised paragraphs
exits 0, with no hard hits (`examples/lint-after.txt`).

## 3. Names and pronunciation check

Before full narration, Voice & Editor builds a listen-along clip of every
script sentence that contains a proper name or a flagged word. Each of those
sentences is recorded two ways, when a respelling is in doubt:

- **A**, the house default: plain text, no respelling.
- **B**: a lowercase respelling of the flagged word only, so A and B can be
  compared side by side.

Three takes are recorded for each variant, and the liveliest clean take is
kept. A speech-to-text round-trip is logged as a rough proxy (it often
compresses numbers or respells a name). It does not decide the take. I do,
by ear.

Some words need more than a transcript. Past-tense "read" (RED) and
present-tense "read" (REED) look identical on the page. On the Dragon Man
script, clip c01 is past tense: "a study in the journal Nature **read** the
genome…". An earlier video had already shown that plain "read" in a similar
line can come out REED, so B forced "red the genome" on that sentence only.
An acoustic check on all three takes of each variant measured the vowel:
plain A already had the RED vowel, F1 about 450 Hz and F2 about 1.4 kHz, the
same as B's forced "red". The present-tense REED in c12, "researchers can
**read** the amino acid sequences…", measured F1 about 300 Hz and F2 about
1.9 kHz. I still picked B for c01, as a sentence-scoped guard, and left c12
plain so that later "read" stays REED.

That pick is stored as a sentence-level override, not a global
`read` → `red` rule. The override names the exact sentence, the replace
phrase, and the present-tense sentence it must not touch. Approved names
from the same check (Denisovan, Harbin, Dragon Man, and the rest) went into
the channel pronunciation ledger as plain, `no_replace` entries. A carried
ledger item is re-heard in the new sentence; it is not treated as an
acoustic guarantee if the wording changes.

On this video the names-check clip ran 7 minutes 23 seconds and held 33
clips, against a locked script of 108 spoken sentences. After the picks were
applied, a TTS guard passed all 108 sentences, with one sentence override
and no failures. The voice is Altair at 0.88.

A short excerpt of the listen-along list, including the c01 and c12 "read"
pair and one ASR miss, is in
[`examples/names-list-excerpt.md`](examples/names-list-excerpt.md). A
sanitized excerpt of the ledger and the sentence override (structure only,
no file paths) is in
[`examples/pronunciation-ledger-excerpt.json`](examples/pronunciation-ledger-excerpt.json).

## Other practices

**Evidence on screen.** Artifacts, seals, script, skeletons, and anything
else a viewer could mistake for a find are real licensed photographs, never
AI images. AI stills are used for scenes of people, and every one carries a
"MODERN IMAGINING" label.

**Visual mix.** The locked picture handoff for the Indo-European video opens
with a visual-mix count, derived from `shots.csv` and `LICENSES.csv`:

| Category | On-screen shots | Unique stills |
| --- | ---: | ---: |
| AI stills | 2 | 2 |
| Code-built diagrams, maps, and graphics | 110 | 110 |
| Real photos and archival images | 16 | 16 |
| Other (chapter cards, end card) | 14 | 14 |
| **Total** | **142** | **142** |

Real photographs were 16 of 142 shots; AI stills were 2 of 142. Every AI
shot has the footnote.

**Re-renders.** After a revision, Art re-renders only the shots that changed,
then stitches one rough cut for that round. Full rebuilds were wasting
weekly usage for no gain.

**A/B packaging.** Title and thumbnail tests use two genuinely different
hooks, not two variants of the same idea. Each thumbnail has to deliver its
own title's promise. Plates are code-built, not AI, at 1280×720 and under
2 MB, and they are checked at 280 px on a dark background.

**Archive.** Once a video is locked and scheduled, keepers are copied to
Drive with rclone `--checksum`. A one-way `rclone check` (size and MD5) must
pass, reported as `ARCHIVE_OK`, before any local delete. Existing backups
are never overwritten, and an unlocked or unscheduled video is never
archived.

**What's on the channel**, as of 5 December 2026 (times in America/Chicago):

- 22 November 2026. [Why This Channel Is Called Hard to Vary](https://www.youtube.com/watch?v=3zavz2QOLxI)
- 27 November 2026, 6:00 PM CT. [Who Were India's First Ancestors?](https://www.youtube.com/watch?v=iilBGegM6Xo)
- 30 November 2026, 6:00 AM CT. [Was the Ramayana Real? The Evidence on Rama, Ayodhya and Lanka](https://www.youtube.com/watch?v=9px83kR0-cg)
- 3 December 2026, 3:00 PM CT. [Who Invented Farming in India?](https://www.youtube.com/watch?v=O6_jW9eQCWk)

Early India episodes also live on a public
[Early India playlist](https://www.youtube.com/playlist?list=PLedGK2KH1hcs).
Scheduled, not yet public: 6 December 2026, 9:00 AM CT, Why Do India and
Ireland Share a Root Word for Mother?; 10 December 2026, 3:00 PM CT, Who
Ruled the Indus Cities? Drains, Weights and No Known Palace. In production,
script locked: the Dragon Man / Harbin standalone.

## What's in this repository

```
pipeline/PIPELINE.md                         Stage checklist, roles, and gates
pipeline/style.md                            Trimmed house style
tools/mech_check.py                          Narration linter (hard / warn / info)
tools/prose_check.py                         Advisory prose fingerprints
examples/names-list-excerpt.md               Sanitized names-check list (c01, c02, c12)
examples/pronunciation-ledger-excerpt.json   Sanitized ledger and sentence override
examples/journal-names-*.md                  Journal-name redline, plus captured lint
profile/README.md                            A suggested GitHub profile README
LICENSE                                      MIT
```

The working studio has a longer internal rulebook and a lot of per-video
production files that do not belong in a public repository. This is the
reusable core.

## License

MIT. See [LICENSE](LICENSE).
