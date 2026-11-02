---
title: "Postmortems and the owner-rejection log"
tags: [research, claude-campaign, track-f, production, postmortem, learning]
date: 2026-10-25
---
# Postmortems and the owner-rejection log

Related: [Track F index](INDEX.md) · [Session failure case studies](00%20Session%20failure%20case%20studies%202026-10-25.md) · [Pre-mortem for visual tasks](27%20Pre-mortem%20for%20visual%20tasks.md) · [Timeline](../../../99%20Vault%20Administration/History/Timeline.md) · [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)

## Purpose

To turn every owner rejection into a durable, retrievable lesson that changes a checklist, prompt or tool, so the same mistake is not made twice.

## Mechanism

- **Game postmortems.** Gamasutra/Game Developer published a long-running "what went right / what went wrong" series. Washburn and colleagues (ICSE 2016) coded 155 of them to extract best practices and pitfalls. Only the abstract was read here. A Game Developer feature reviewing past postmortems highlights recurring causes: mismatched views of progress between design and engineering discovered late, overstretched people without leads, weak management structure, and communication failing under pressure. It also warns about repeating mistakes the studio has made before.
- **Blameless format.** Describe what happened, the root causes and the countermeasures, not who to blame. A good postmortem ends in a changed process.
- **Anthropic's evaluation advice:** use failed cases as regression fixtures. The operating contract already says this.

## Application to SMASH: rejection log format

Add an entry to the relevant hero or system note (and a one-line pointer in the Timeline) for each rejection:

```markdown
### Rejection {date}: {asset}
Owner words: "..." (verbatim)
What shipped: path + capture
Root cause(s): reference not opened / misread / rule letter vs intent / defaults / pipeline gotcha / no check
Countermeasure: which checklist, prompt or tool changed (link)
Regression fixture: the image or clip to re-check next time
```

Case 4 shows why this matters. The import gotcha had been recorded on 2026-10-11 and was still not retrieved on 2026-10-25. A lesson that stays as prose in a workflow note is not enough. It has to become a checklist item or a tool default ([Agent workflow patterns](11%20Agent%20workflow%20patterns.md), on poka-yoke).

## Failure checklist

- [ ] The rejection was recorded as a preference and the cause was not analysed.
- [ ] The countermeasure changed nothing executable (no checklist, prompt or tool).
- [ ] The same root cause appears twice in the log.
- [ ] Owner words were paraphrased.

## Sources

- [primary, abstract only] Washburn et al., "What went right and what went wrong: an analysis of 155 postmortems from game development", ICSE 2016, https://www.microsoft.com/en-us/research/?p=238008. Abstract read. The PDF could not be text-extracted.
- [secondary] Game Developer, "What went wrong? Learning from past postmortems", https://www.gamedeveloper.com/pc/feature-what-went-wrong-learning-from-past-postmortems-. Read via a fetched summary.
- [official] Anthropic multi-agent research system (small eval sets, end-state evaluation), https://www.anthropic.com/engineering/multi-agent-research-system. Read via summary.

## Evidence limits

The paper's frequency results were not obtained. Its categories are known only from secondary mentions.

## Next exercise

Write rejection-log entries for the four 2026-10-24/25 cases in the Spider-Man, skins, UI and import notes, each with a regression fixture image.
