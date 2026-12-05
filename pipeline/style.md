# Hard to Vary house style (public trim)

This is a trimmed public copy of the studio's house style. It keeps the rules
that shape what a viewer hears and sees. Internal process notes, credentials,
and private paths have been removed. If this file and `PIPELINE.md` disagree,
this file wins.

Hard to Vary is an evidence-first explainer channel. The name comes from
David Deutsch's idea that a good explanation is hard to vary: if you change
the details, it stops explaining what it set out to explain.

## Governing principle for narration

Never trade natural spoken English for mechanical rule-dodging. Every rule
below exists to make narration clearer and more natural to hear, not to be
satisfied by whatever wording happens to avoid it. If dodging a rule gives a
stiffer, odder, or vaguer line than the thing it avoids, keep the natural
wording and log the call.

This was written down after a hard ban on an ordinary word, "crucial", pushed
writers into "key" and "real", which then became new tics. Hard bans are kept
only for cliché tells and announcer lines. Everything else is a flag to read
aloud, not a failure.

## Script and narration

- Plan for about 109 words per minute with house gaps. About 2,700 words is a
  ceiling, not a target. Dense, no padding.
- No episode numbers in narration, on screen, or on thumbnails.
- No colons or em dashes in narration. Cue lines are exempt.
- No announcer scaffolding ("by the end of this video", "here's the thing",
  "in this video") and no empty setup lines that only point, without a name,
  a number, or a claim.
- Chapter titles are viewer-facing: they name the topic, and a curiosity hook
  is allowed. No riddles that hide the subject. Internal labels like Hook,
  Payoff, Subscribe, and Sign-off are never published as chapters.
- Every cited study or scientist gets a short credibility clause at first
  mention, backed by a row in the sources file.
- One returning, evolving graphic per video, in four to six states. Its final
  state is the payoff.
- Closing order: a hard-to-vary close of about 65 to 85 words (no Deutsch in
  the close), a tease, a spoken signpost, an episode-specific subscribe line,
  then the sign-off: "Hard to Vary. Exploring the best explanations we have."

### Clear spoken logic (R2)

Every sentence either carries a fact or claim, or links two ideas in words a
listener can follow. Cut empty setup lines. Never compress a real claim into
shorthand. A short factual sentence is fine when it makes complete sense heard
alone. Connectors that do real logical work are welcome. A concessive opener
must name what it concedes. Bare "Even so," is banned.

### Clear referents (R17)

Every "this", "that", "these", "those", "it", "they", and "their" points at
something the listener has just heard. When two models or objects compete,
give each a distinct, fixed label and hold it for the whole script. Check:
read the paragraph with the one before it. Can a first-time listener say what
each pronoun and noun points to?

### Plain spoken wording (R18)

Put the researcher or study and its verb first. Name the specific thing in
plain words: no vague stand-in noun, no insider lab shorthand, no compressed
phrase that only gestures at the claim. There is no hard length cap. A
sentence of 35 or more spoken words is a soft flag: read it aloud once and
look for nested clauses.

### Journal names (R19)

Spoken, "in Nature" can be heard as "in nature", "in Cell" as "in cell", and
"in Science" as "in science". Write "in the journal Nature" or "a Nature
study", and the same for Cell and Science. This is mandatory for those three
titles. Unambiguous names (PNAS, The Innovation, Nature Communications) do
not need "the journal". Cue lines are exempt. The linter treats a bare
"in Nature", "in Cell", or "in Science" as a hard fail. A worked example is
in `examples/journal-names-redline.md`.

### Linters and the drop-in gate

`tools/mech_check.py` and `tools/prose_check.py` check narration only, inside
timestamped blocks. `[HARD]` must be zero before a script moves on. `[WARN]`
is a read-aloud flag, never an automatic failure. Use `--strict` for a
non-zero exit on hard hits, and `--against <previous version>` to scope a
check to changed paragraphs.

Every drop-in sentence or stitch edit, from any role, is checked before it
goes in: a full-paragraph ear check (the line, the line before, and the line
after), then both linters against the previous version. A Reviewer pass does
not replace this gate.

## Images and evidence

- Never generate artifacts, seals, script, skeletons, or anything a viewer
  could mistake for evidence with AI. Those are real, license-logged
  photographs (Creative Commons, public domain, or museum open access).
- AI stills may show people and scenes. Every AI still carries a
  "MODERN IMAGINING" footnote. Period detail is checked and regenerated per
  shot if it is wrong.
- No AI faces or portraits of Rama, Sita, Ravana, or Hanuman, no deity
  portraits, and no film or television stills. Use channel-made silhouettes
  where a figure must appear.
- At most two labels per beat. Source credits sit in a small caption, not in
  the main label.
- Maps and diagrams are built in house, not generated as evidence. When a
  script revises an assumption, reuse and update the same map or graphic
  rather than inventing a new one each beat.
- After a revision, re-render only the shots that changed and stitch one
  rough cut for that round. Do not rebuild the whole film.

## Voice

- Pronunciation starts from plain text. A respelling is used only when a
  plain take comes out wrong, and it is scoped to that sentence.
- Before full narration, a names-check clip covers every sentence that
  contains a proper name, with two takes. The owner picks the take. The
  choices are written to a pronunciation ledger.
- A locked narration is not rewritten in place. Picture-only re-renders keep
  the audio identical.

## Packaging and publish

- Every word of a title and of the thumbnail text must map to a source row.
  Framing that implies a conspiracy or a hidden truth is rejected.
- Public videos carry a pinned comment with a short lead and a disclosure of
  how the video was made: the owner chooses the question and checks the
  claims; AI helps with drafting, narration, and illustrated scenes, which
  are artistic reconstructions, not evidence; photographs, maps, and
  artifacts are real and credited.
- The end screen sits in the music tail, 15 seconds or less.

## How the rules are kept

The working studio keeps a longer rulebook and a stage checklist in sync.
New standing rules update both in the same edit. This public copy is the
stable core of those rules, not the full internal changelog.
