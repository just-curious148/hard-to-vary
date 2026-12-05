# Hard to Vary production pipeline

This is a public, trimmed copy of the studio's working pipeline. It describes
how a video goes from an idea to a published episode. Internal paths,
credentials, and private notes have been removed.

The house style in `style.md` wins if the two files ever disagree. A locked
script is never overwritten: each revision is a new versioned file, and every
handoff names the path and a SHA-256 so the next role is looking at the same
bytes.

Only the channel owner's own words count as approval. The Chief of staff bot
bundles decisions and is the only path to those approvals. Handoffs between
bots are one-to-one, with a path and a hash.

## Roles

| Role | What they own |
| --- | --- |
| Chief of staff | Coordinates the team, bundles decisions, and is the only path to the owner |
| Writer | Brief, outline, script, sources, packaging proposals |
| Reviewer | Independent fact-check, narration-rule table, narrative-flow gate, video QA |
| Art Director | Stills, maps, diagrams, thumbnails. Re-renders only the shots that changed |
| Voice & Editor | Names and pronunciation check, narration, music bed, mix, versioned render |
| Publisher | Unlisted upload, schedule, launch checks, later analytics |
| Signal | Scores title and thumbnail pairs before the owner picks a lock |

## Stages and gates

```mermaid
flowchart TD
  idea[1. Brief, sources, packaging] --> g1{Gate 1: thesis and hook}
  g1 --> outline[2. Outline and script draft]
  outline --> lint[3. Mechanical and prose lint]
  lint --> gemini[4. Advisory model review]
  gemini --> rev[5. Reviewer fact-check and narrative gate]
  rev --> g2{Gate 2: lock the script}
  g2 --> names[6. Names and pronunciation check]
  names --> narr[7. Full narration, then a listen]
  narr --> art[8. Art, music, and mix]
  art --> render[9. One versioned render]
  render --> qa[10. Preflight and video QA]
  qa --> unlist[11. Unlisted upload]
  unlist --> g3{Gate 3: watch and approve}
  g3 --> pub[12. Schedule, publish, archive]
```

The numbered stages below are the working checklist, collapsed a little for
this public copy.

### Before the first human gate

1. **Brief, source plan, and packaging proposal (Writer).** A brief, a
   credibility table for the main sources, and three or four title-and-thumbnail
   pairs, each with the true claim it makes and a source row.
2. **Advisory model review of the pitch (Writer).** Used as a second pair of
   eyes, not as an approval.
3. **Gate 1: thesis and hook.** The owner approves the question, the hook, and
   the packaging direction before a full script is written.

### Script

4. **Outline (Writer).** Hook and payoff beats, one evolving thesis graphic
   with four to six states (the last state is the payoff), and viewer-facing
   chapter titles.
5. **Script draft (Writer).** A new versioned file. Sources get a credibility
   clause at first mention. A pronunciation list is started for later.
6. **Mechanical and prose passes (Writer).** `mech_check.py` and
   `prose_check.py` run on narration only. Every `[HARD]` hit is cleared.
   `[WARN]` items are read aloud and decided, never treated as automatic
   failures.
7. **Advisory model review of the script (Writer).** Again advisory.
8. **Packaging scores (Signal).** Title and thumbnail pairs are scored, then
   the owner locks a pair (or later, an A/B pair).
9. **Reviewer fact-check, rule table, and narrative-flow gate (Reviewer).**
   Claims are checked against published research. Floating referents, empty
   setup lines, and unclear spoken logic are a fail until fixed.
10. **Apply fixes (Writer).** Every drop-in line or stitch edit, from any role,
    gets a full-paragraph ear check and both linters against the previous
    version. A Reviewer pass does not replace this gate.
11. **Gate 2: lock the script.** The owner approves the narration. After this,
    wording changes go in a new versioned file.

### Voice, picture, and mix

12. **Names and pronunciation check (Voice & Editor).** A short clip covers
    every sentence that contains a proper name, with a plain take and a
    respelling take. The owner picks take A or B. Choices are written to a
    pronunciation ledger and used for the full read.
13. **Full narration (Voice & Editor), then a listen (owner).** Full narration
    waits for an explicit go-ahead after the names check and any read-aloud
    passes the owner wants to do.
14. **Retime, chapters, and cue sync (Writer).** Picture cues are synced to the
    locked narration clock. Cue-only syncs are kept in a separate file so the
    locked narration stays byte-identical.
15. **Music bed and mix (Voice & Editor).**
16. **Art (Art Director).** Stills, the evolving graphic, maps, cards, and the
    thumbnail. Real licensed photographs for artifacts, seals, script,
    skeletons, and anything a viewer could mistake for evidence. AI stills are
    allowed for scenes of people, and every one is labelled. After a revision,
    only the shots that changed are re-rendered, then one rough cut is stitched
    for that round.
17. **Single render in a new versioned folder (Voice & Editor).** Picture-only
    re-renders keep the audio identical. Locked renders are never overwritten.

### Quality, publish, and archive

18. **Preflight (Voice & Editor).** A protocol check must pass before Reviewer,
    upload, or the owner's watch link. A fail blocks all three.
19. **Reviewer video pass.** Fact and style issues in the picture, plus a
    first-full-render viewer pass. Reviewer re-checks only changed spans and
    seams on later rounds.
20. **Unlisted upload (Publisher).** Nothing goes public or scheduled without
    the next gate.
21. **Gate 3: the owner watches the cut.**
22. **Schedule and publish (Publisher).** A pinned comment carries a short
    video-specific lead and a standard disclosure of how the video was made.
    The end screen sits in the music tail. Public videos in a series go on the
    public series playlist only after they air.
23. **Archive (Chief of staff).** Once a video is locked and scheduled, keepers
    are archived and expendable intermediates are dropped, without waiting for
    the publish time.
24. **Launch checks and later analytics (Publisher).** Read-only checks after
    publish, then a later look at how the video is doing.

## Drop-in and stitch gate

Any later edit to a script, by any role, is checked before it goes in:

1. Read the edited line, the line before, and the line after aloud.
2. Run both linters on the new file with `--against` the previous version.
   Clear every `[HARD]` hit in the changed paragraphs. Read each `[WARN]` once
   and decide.
3. Log the paragraph, the ear check, and the lint result.

A changed paragraph is re-checked in full, not just the changed words.
