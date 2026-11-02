---
title: "Bug triage rubric"
tags: [research, claude-campaign, track-f, production, qa, bugs]
date: 2026-10-25
---
# Bug triage rubric

Related: [Track F index](INDEX.md) · [Playtest protocol](21%20Playtest%20protocol.md) · [Postmortems and the rejection log](23%20Postmortems%20and%20the%20rejection%20log.md) · [Open issues](../../../99%20Vault%20Administration/History/Open%20issues.md)

## Purpose

To rank SMASH defects consistently so the most harmful are fixed first, and so `99 Vault Administration/History/Open issues.md` stays an actionable list instead of a long memory dump.

## Mechanism

Common industry practice (vendor and community guides, labelled as leads):
- **Two axes.** *Severity* is the impact on the player (crash, data loss, broken progression, cosmetic). *Priority* is the urgency to fix (release-blocking, next update, backlog). They are judged separately, and severity follows player impact, not how hard the fix looks.
- **Top tier.** Crashes and data loss (no workaround, session or save destroyed) are the only class that should halt a release.
- **About four levels** is the usual compromise. Fewer forces too many bugs into one bucket, more causes classification paralysis. Label names vary, so define your own and apply them consistently.

## Application to SMASH

| Severity | Definition (SMASH) | Example |
| --- | --- | --- |
| S1 Critical | Data loss, crash, purchase or reward failure, exploit, rule breach the owner forbade (non-G control denial) | Duplicate reward grant |
| S2 Major | A hero or move unusable or clearly broken; map hole; mirrored or invisible asset | Shield faces inward |
| S3 Moderate | Visible quality defect the owner would reject | AI-look border on one screen |
| S4 Minor | Polish | Slight foot slide in an idle |

**Priority:** P0 fix before any publish · P1 this session · P2 next pass · P3 backlog.

Each issue line in Open issues gets: `S2/P1 · symptom · repro · stage seen (Edit, Play) · owner-reported? · link`. **Owner-reported visual issues start at P1 at the least.** He found them, so they slipped past every internal check, and that also deserves a rejection-log entry.

## Failure checklist

- [ ] An issue has no repro or no stage noted.
- [ ] Severity was set by fix difficulty.
- [ ] Open issues contains resolved items (remove them when done, per CLAUDE.md).
- [ ] Owner-reported issues were triaged below internal ones.

## Sources

- [community lead] bugnet.io, "Bug severity classification for game developers", https://bugnet.io/blog/bug-severity-classification-for-game-developers. Read via a search summary (vendor blog).
- [community lead] marker.io, "Bug severity vs priority", https://marker.io/blog/bug-severity-vs-priority. Read via a search summary.

## Evidence limits

No authoritative standard (ISTQB or platform certification) was read. The rubric is a SMASH adaptation of common conventions.

## Next exercise

Triage the current Open issues file with this rubric and report the S1/S2 items to the owner as a short list.
