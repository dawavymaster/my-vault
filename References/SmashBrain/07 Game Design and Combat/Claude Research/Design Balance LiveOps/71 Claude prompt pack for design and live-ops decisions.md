---
title: "Claude prompt pack for design and live-ops decisions"
tags: [research, prompts, design, balance, liveops, monetization]
date: 2026-10-25
status: prompt-pack-implementation-false
---
# Claude prompt pack for design and live-ops decisions

**Purpose.** Ready prompts the owner (or a coordinating Claude) can paste to get grounded design, balance, monetisation and live-ops decisions for Smash Universe. Each prompt names what to read, what to produce, and when to refuse.

## Shared preamble (put at the top of any prompt below)
```
You are working on Smash Universe (Roblox, blocky R6 heroes, M1 strings, X/C/V abilities, Q dash, G cinematic ultimate, six-slot FFA with bots).
Before answering, read: SmashBrain/INDEX.md, 99 Vault Administration/Rules/INDEX.md, 99 Vault Administration/Rules/Owner preferences.md, and the Track L notes named in this prompt.
Fixed rules you must not break: only G knocks down or long-stuns; M1 hitstun 0.3 s; parry stun 0.35 s; X/C/V pull/grab freeze cap 0.35 s (Spider-Man X punch is the approved exception); 1.1 s pause after a full M1 string; no endless lock when attackers alternate; non-mesh VFX except Green Lantern constructs; lantern-style skins; Theme089/Inked Steel UI.
Label every claim as: OFFICIAL (Roblox or studio doc), MEASURED (SMASH data you were given), COMMUNITY LEAD, or PROPOSAL.
Do not change Studio, publish, or edit scripts unless the owner explicitly authorised it in this request. Record proposals, not changes.
End with: what you checked, what you could not check, and the next concrete step.
```

## P1. Hero balance review
```
Task: review hero <HERO> for balance.
Read Track L notes 01, 02, 03, 04, 09, 18, 19, 20, 21, 27.
Inputs I give you: <moves table rows> and <results rows by band> (may be empty).
Produce:
1. Moves ledger table (startup, on-hit and on-block advantage in seconds, whiff cost, reward, counter, counter-to-counter, intent sentence).
2. Rule check against the fixed rules above.
3. If results exist: win rate vs 1/lobby size, placement, KO share, 95% half-width, flags (LOW DATA, STRONG, WEAK, FRUSTRATING, RARITY SKEW).
4. Verdict: no change / buff / nerf / readability fix, with the smallest change and the reason players will read in patch notes.
Refuse to recommend number changes on LOW DATA rows; propose a data plan instead.
```

## P2. New hero kit design check
```
Task: check the proposed kit for new hero <HERO> before it is built.
Read Track L 08, 16, 17, 28, 29 and the hero's vault note.
Produce: family; colour mix (blue/red/green); design-space axes each ability uses; duplicates of existing heroes; Yomi layers for its strongest threat; a launch plan (free trial window, bot gauntlet pass criteria, first balance minor date).
Flag any ability that adds control beyond the caps, or any power justified by rarity.
```

## P3. Monetisation offer review
```
Task: review this offer: <describe offer, price, contents, where shown>.
Read Track L 29, 51, 52, 53, 54, 57, 58, 59, 60, 61.
Produce a table: rule -> pass/fail -> evidence. Must cover: product type; combat neutrality; paid random item status (direct or via Credits); numeric odds before purchase; ArePaidRandomItemsRestricted path; dynamic price display; any timer honesty; any dark pattern from note 60.
If any fail, propose the closest compliant alternative. Never design hidden odds changes, fake scarcity, Robux contest prizes or paid combat power.
```

## P4. Paid random item compliance audit (read-only)
```
Task: audit the Character Pack and Mega Pack flows (read-only; no edits).
Read Track L 51 and 52, 07 Game Design and Combat/SMASH Systems/Daily shop and character packs.md, Game/Admin tools.md.
If Studio read access is authorised, read Shop192, the pack UI script and Economy.OpenPack192.
Tick the 7-item checklist in note 51 with line references or screenshots. List every entry point into the roll. Report pack-luck behaviour for public players.
Output failures as proposed lines for History/Open issues.md. Do not fix anything.
```

## P5. Event design
```
Task: design a <N>-day themed event called <NAME>.
Read Track L 43, 62, 63, 64, 66.
Produce: theme and map variant; event currency earn table (per action); EV per average hour; event shop (4-6 items with costs) so the top item needs most of the event; end-of-event conversion; KPIs with comparison week; Roblox event page fields; comms plan (announcement under 60 characters, Discord post).
Reject Credits as the event reward, Robux sales of event currency, or random items bought with currency.
```

## P6. Twelve-week live-ops plan
```
Task: fill the next 12 weeks of the live-ops calendar.
Read Track L 25, 56, 62, 65, 66 and Game/Public release.md.
Inputs: held-back heroes/maps/modes the owner wants next, known holidays.
Produce the calendar table (one headline per week), mark weeks 1-4 Committed and 5-12 Pencilled, and list owner decisions needed.
```

## P7. Patch notes writer
```
Task: write player-facing patch notes for these changes: <list>.
Read Track L 26.
Produce: a 60-character update announcement; headline; New; Balance (one line per hero with a reason in plain words and real seconds/damage); Fixes (specific); Known issues.
No URLs or invite codes in any in-game text. Then draft the dated 99 Vault Administration/History/Timeline.md line.
```

## P8. Onboarding and first-session audit
```
Task: audit the first five minutes for a brand-new player.
Read Track L 30, 31, 34, 37, 42.
Inputs: a timed walkthrough or recording notes (if none, say what must be recorded).
Produce: timeline vs the target table in note 30; the biggest drop-off risk; up to three changes ranked by expected effect on first-play bounce and D1; funnel steps to log.
```

## P9. Feedback triage
```
Task: triage this feedback export: <paste>.
Read Track L 10 and 68.
Produce: clusters with counts; the underlying need for each; matching metric to check; decision (fix now / calendar / decline with reason). Never change balance from a single thread; owner taste rules outrank requests.
```

## P10. Discovery assets review
```
Task: review the game page (icon, thumbnails, video, title, description, genre).
Read Track L 36, 37, 38, 39, 50.
Produce a pass/fail table against Roblox specs (16:9 1920x1080, nothing essential at the bottom, 2-5 personalised thumbnails, authentic video, accurate genre Action > Battlegrounds & Fighting, no giveaway wording, no external links) and IP exposure notes.
```

## Reviewer prompt (use on any output above)
```
Check the answer for: claims without an evidence label; any break of the fixed rules; any recommendation on LOW DATA; any monetisation item failing note 60; any claim that something was tested when it was only proposed; missing next step. List defects; do not rewrite unless asked.
```

## Failure checklist (for using the pack)
- [ ] Preamble skipped, so fixed rules are forgotten.
- [ ] Prompts run without data, and the answer pretends it has some.
- [ ] Output treated as an implemented change.
- [ ] Reviewer prompt never run.
- [ ] Vault not updated after a decision.

## Sources
This pack routes to the Track L notes; their sources are listed in each note. Prompt structure follows the vault's Track F guidance on explicit instructions, evidence states and verification-first prompting: [F 05 Hallucination control](../../../14%20Studio%20Production/Claude%20Research/Prompting%20Review%20Studio%20Production/05%20Hallucination%20control%20and%20evidence%20states.md), [F 12 Verification-first prompting](../../../14%20Studio%20Production/Claude%20Research/Prompting%20Review%20Studio%20Production/12%20Verification-first%20prompting.md), [F 34 Master prompt pack](../../../14%20Studio%20Production/Claude%20Research/Prompting%20Review%20Studio%20Production/34%20Master%20prompt%20pack.md).

## Evidence limits
The prompts have not been trial-run on real SMASH data. Output quality depends on the inputs supplied.

## Next exercise
Run P1 on Spider-Man with whatever move data can be read, then run the reviewer prompt on the result and fix the pack where it failed.

Related: [Track L index](INDEX.md) · [27 Spreadsheet](27%20Balance%20spreadsheet%20template.md) · [66 Calendar](66%20Live-ops%20calendar%20template.md) · [60 Dark patterns](60%20Dark%20patterns%20to%20refuse.md)
