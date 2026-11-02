---
title: "Definition of done per discipline"
tags: [research, claude-campaign, track-f, production, definition-of-done, qa]
date: 2026-10-25
---
# Definition of done per discipline

Related: [Track F index](INDEX.md) · [Pre-ship visual acceptance checklist](30%20Pre-ship%20visual%20acceptance%20checklist.md) · [Feature kickoff document](19%20Feature%20kickoff%20document.md) · [Studio operating contract](../../Studio%20Playbook/Studio%20operating%20contract.md)

## Purpose

To give "done" a fixed meaning per discipline, so a script that runs, or an asset that exists, is not reported as finished.

## Mechanism

The Scrum Guide defines the Definition of Done as a formal description of the quality the increment must meet. Work that does not meet it is not part of the increment and cannot be presented as done ([scrum.org theses](https://www.scrum.org/resources/blog/definition-done-theses)). Game teams often split done into **functional** (it works) and **experiential** (it feels right to players). Functional done is a prerequisite for judging experiential done. Asset guides add that each art category has its own done criteria (dimensions, topology, materials, naming, review criteria).

## Application to SMASH

| Discipline | Functional done | Experiential done |
| --- | --- | --- |
| Gameplay code | Server-validated, kill switch, backup, check run, multi-client where replicated | Owner plays it; counterplay readable |
| Animation | Exported, installed, plays in Play, no joint pops or foot slides beyond gates | Normal-speed clip matches the reference beats; owner approves the feel |
| VFX | Non-mesh, cleans up on cancel and death, no lingering | Readable at gameplay distance; primary element clear |
| Skin or model | Imported with the witness check, correct scale, dresses through the real path | Side-by-side with reference and approved method; owner approves |
| UI | All states built, works at phone and desktop sizes | No banned patterns; Figma match; owner approves |
| Map | Collision, spawns, barrier, performance measured | Routes are fun to fight on; owner approves |

The vault adds a third column that must always be reported: **recorded** (Timeline line, hero note, open issues).

"Done" in a handoff means both columns plus recorded. Otherwise use precise words: "installed, functional, experiential review pending".

## Failure checklist

- [ ] I reported "done" with only the functional column.
- [ ] Experiential done was self-judged and not owner-approved.
- [ ] Recording in the vault was skipped.

## Sources

- [secondary] scrum.org, "Definition of Done theses", https://www.scrum.org/resources/blog/definition-done-theses. Read via a search summary.
- [community lead] Functional vs experiential definition of done, https://publish.obsidian.md/cvainio/Permanent+Notes/%F0%9F%8C%B1+Functional+definition+of+done. Read via a search summary.
- [vault] Studio operating contract (independent gates). Read.

## Evidence limits

Scrum material is generic. The table is a SMASH adaptation.

## Next exercise

Re-label the last five Timeline entries using these words (functional, experiential, recorded) and see how many claimed more than they had.
