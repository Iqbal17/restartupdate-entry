# Decision notes — Restart Required to Update: The Honest One-Line Popup

Goal: one plain-text line (≤199 characters) — the brutally honest version of the
"Restart Required to Install Updates" popup that lands mid-work, with 40 unsaved
tabs on the line. Judged pairwise on, in order: (1) on-subject honest restart
popup interrupting work, (2) instant laugh / wit, (3) painful realism,
(4) comedic timing — restart at the worst moment, (5) vivid specificity about
the interrupted work and the popup itself. Length for its own sake earns nothing.

## Candidates (four different comic mechanisms)

### A. The tab autopsy — honesty about what gets lost (165 chars)

> Restart required to install updates. Your 40 unsaved tabs will not be restored. We could restore them, we just enjoy watching you try to remember which one mattered.

### B. The lying snooze button — fake choice, exposed (139 chars)

> Restart required. [Restart now] [Remind me tomorrow] — note: 'tomorrow' now means in 10 minutes, during your presentation, with the mic on.

### C. The trivial update — the payload is nothing (153 chars)

> Restart required to install updates: we rounded one corner of the Settings icon. Your unsaved spreadsheet and 40 tabs have been deemed acceptable losses.

### D. The sadistic countdown — timing as cruelty (169 chars)

> Your PC will restart in 10:00 to install updates — timed for the exact second you finally typed the password right and found the tab you needed. Saving is for optimists.

## Scoring against the five judge criteria (1–5 each)

| Candidate | 1 On-subject | 2 Wit | 3 Painful realism | 4 Timing | 5 Specificity | Total |
|---|---|---|---|---|---|---|
| A. Tab autopsy | 5 | 4 | 4 | 2 | 4 | 19 |
| B. Lying snooze button | 5 | 5 | 5 | 5 | 3 | 23 |
| C. Trivial update | 5 | 4 | 4 | 2 | 5 | 20 |
| D. Sadistic countdown | 4 | 4 | 4 | 5 | 4 | 21 |

Reasoning per candidate:

- **A** is unmistakably the popup and the "we just enjoy watching" confession
  is properly brutal, but it never says *when* it strikes — no worst-moment
  timing, which is criterion 4. The tabs carry all the specificity alone.
- **B** is the only candidate built out of the popup's own furniture: the two
  buttons everyone has stared at. The joke is instant (the snooze option is a
  lie and the popup admits it), the realism hurts because everyone has clicked
  "Remind me tomorrow" and been ambushed anyway, and "during your presentation"
  nails the worst-moment timing. Weakness: specificity is thin — no unsaved
  work named, and the update itself is a blank.
- **C** has the sharpest single detail (one rounded icon corner vs. a whole
  spreadsheet) and "acceptable losses" is a great cold phrase, but like A it
  floats in time — nothing says it lands at the worst second.
- **D** has the best pure timing gag and two concrete micro-moments (password
  finally right, tab finally found), but it reads more like a narrator
  describing the popup than the popup speaking, and there are no buttons — it
  loses a point on-subject and the closing quip is softer than B's exposed lie.

## Winner: B, the lying snooze button

B wins because its mechanism *is* the popup: a fake choice, honestly labelled.
That scores on criteria 1–4 simultaneously, which none of the others do — A and
C have no timing, D has no popup voice. Its one gap is criterion 5, and that
gap is fixable without changing the mechanism: graft on C's trivial payload
(the rounded icon corner) and name the actual unsaved work that dies
(slides + the 40 tabs from the brief), then re-check that the line still reads
in one breath. That graft is the planned revision after the first local test;
the mic detail in B is the expendable part — funny, but it spends characters
without naming lost work.

## Revision after first local test

First version shipped candidate B verbatim (139 chars, verified locally).
Re-reading it against criterion 5 confirmed the predicted gap: the update
itself and the lost work were unnamed. Revised line grafts in C's payload
and the brief's 40 tabs, drops the mic detail, and tightens "during your
presentation" to "mid-presentation" so the timing hit lands earlier:

> Restart required to install updates. [Restart now] [Remind me tomorrow] — tomorrow is in 10 minutes, mid-presentation; your unsaved slides and 40 tabs die to round one icon corner.

180 characters, one line. The fake-choice mechanism, the exposed lie, and
the worst-moment timing are unchanged; specificity now names the slides,
the tabs, and exactly what the update buys. Two local runs produced
byte-identical entry.txt (same sha256).
