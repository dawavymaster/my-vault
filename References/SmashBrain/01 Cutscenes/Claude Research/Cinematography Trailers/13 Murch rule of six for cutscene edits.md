---
title: "Murch rule of six for cutscene edits"
tags: [research, cinematography, editing, murch, claude-campaign, track-j]
date: 2026-10-25
---

# Murch rule of six for cutscene edits

**Purpose:** give Claude a ranked test for "is this a good cut?", so edit decisions in a cutscene ledger can be justified rather than arbitrary.

## Mechanism (own words)

Editor Walter Murch (in *In the Blink of an Eye*) ranks what an ideal cut should satisfy. Secondary sources consistently report the order and his rough weights:

| Rank | Criterion | Commonly cited weight | Question for a SMASH cut |
|---|---|---|---|
| 1 | Emotion | 51% | Does the cut deliver the feeling of this beat: dread, power, relief? |
| 2 | Story | 23% | Does it move the action forward (new information, new state)? |
| 3 | Rhythm | 10% | Does it land on the beat of the action or music, at a satisfying length? |
| 4 | Eye trace | 7% | Is the viewer's eye already where the new shot's subject is? |
| 5 | 2D plane of the screen | 5% | Are screen direction and left/right placement consistent (the axis)? |
| 6 | 3D space of action | 4% | Is physical continuity correct (positions, props, damage)? |

Murch's operational point: if you can't satisfy all six, give up the bottom ones first. A cut that nails emotion and story can survive a small continuity flaw. A perfectly continuous cut with no emotional purpose is a bad cut. The exact percentages come from secondary summaries, and the UT Austin and No Film School pages repeat them. The book was not read here.

## Application to Smash Universe

Translate this into a **cut ledger column**. Every cut in a SMASH director module gets a one-line justification naming its top criterion:

```
cut 07 @ 12.40s  | emotion: hero's resolve → threat   | rhythm: on drum hit 3 | eye: fist exits R, victim enters R
```

Then apply SMASH's specific inversion. For **gameplay readability** (who hit whom, where they are), criteria 5 and 6 matter more than in a feature film, because players need to come out of the cutscene oriented. So:
- inside the remote "spectacle" portion, follow Murch's order;
- in the first and last 2 seconds, which connect to gameplay, raise axis and space to top priority (notes 03 and 30).

## Failure checklist
- [ ] Cuts made only for rhythm ("cut every beat") with no emotional or story change.
- [ ] A continuity-perfect sequence that feels flat.
- [ ] Eye trace ignored, so the viewer hunts for the subject after each cut.
- [ ] Entry and exit shots break axis or space, so players are disoriented at handback.
- [ ] No written reason per cut (makes review impossible).

## Sources (what was read)
- UT Austin RTF 318 wiki, "Murch's Rule of Six": https://wikis.utexas.edu/display/rtf318/Murch%27s+Rule+of+Six (secondary course page).
- No Film School, "6 rules for good cutting according to Walter Murch": https://nofilmschool.com/2016/11/6-rules-good-cutting-according-oscar-winning-editor-walter-murch (secondary).
- Artlist, "Eye trace and rule of six": https://artlist.io/blog/eye-trace-and-rule-of-six-editing/ (secondary).

## Evidence limits
The weights come from secondary sources. The SMASH inversion for entry and exit shots is an original proposal.

## Next exercise
Annotate an existing SMASH ultimate's cuts with the ledger column. Any cut that can't be justified by criteria 1 to 3 is a candidate for removal.

Related: [Cutting on action](07%20Cutting%20on%20action%20with%20an%20overlap%20rule.md) · [Shot timing driven by information](../../Development%20Studies/Cinematography/Shot%20timing%20driven%20by%20information%20rather%20than%20duration.md) · [Landing the super back on the fight line](30%20Landing%20the%20super%20back%20on%20the%20fight%20line.md) · [INDEX](INDEX.md)
