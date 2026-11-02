---
title: "Turning player feedback into decisions"
tags: [research, community, feedback, analytics, design]
date: 2026-10-25
status: research-complete-implementation-false
---
# Turning player feedback into decisions

**Purpose.** Use player feedback well: find the problem behind each request, weigh it against data, and avoid being steered by a loud minority.

## Mechanism
- **Roblox LiveOps essentials**: developers hold the vision, but players are a good source of insight; even more important than a suggestion is the **reasoning behind it**, because the underlying gap can often be filled in a better way.
- **Roblox Feedback dashboard** (Audience > Feedback): upvote/downvote trends over time (useful for spotting an update that triggered downvotes), and individual comments with rating, device type and platform; comments pass a text filter; CSV export. Ratings update daily; players can change votes.
- **Roblox Analytics insights**: AI-generated weekly and monthly reports (1,000+ DAU) and player feedback summaries (20+ comments). Roblox warns that AI reports can be wrong and feedback must be weighed against judgment.
- **Schreiber (Game Balance Concepts Level 8)**: raters are not a representative sample; opinions polarise; usage patterns often tell more than ratings. His trivia-bot story: the vocal minority was split, and only login and match data showed the feature helped.
- **Ed Boon**: let the meta settle before acting on "overpowered" cries ([10](10%20Perceived%20power%20versus%20measured%20power.md)).

## Application to Smash Universe
Triage loop (weekly, 30 minutes):
1. Collect: Roblox Feedback comments (export), Discord #feedback and #bug-reports, post-round "unfair" votes.
2. Tag each item: bug, balance, UX, content request, monetisation complaint.
3. For each cluster, write the **underlying need** ("I can't escape grabs" -> control loss; "add more heroes" -> novelty or a favourite missing).
4. Check data: does the cluster match a metric (placement, bounce, platform split)?
5. Decide: fix now, add to calendar, or decline with a public reason.
6. Close the loop: mention "you asked, we changed" in patch notes.
Owner preferences outrank player requests on taste (art direction, rules in [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)); player data informs, the owner decides.

## Failure checklist
- [ ] A single Discord thread drives a balance change.
- [ ] Feedback from mobile players under-represented (check device field).
- [ ] AI feedback summaries treated as fact.
- [ ] Requests implemented literally when the underlying need had a simpler fix.
- [ ] No public reply when a popular request is declined.

## Sources
- Roblox, LiveOps essentials (listening to players): https://create.roblox.com/docs/production/game-design/liveops-essentials. Read.
- Roblox, Feedback dashboard: https://create.roblox.com/docs/production/analytics/feedback. Read in full.
- Roblox, Analytics insights (AI reports; thresholds; accuracy warning): https://create.roblox.com/docs/production/analytics/insights. Read in full.
- Ian Schreiber, Game Balance Concepts Level 8: https://gamebalanceconcepts.wordpress.com/2010/08/25/level-8-metrics-and-statistics/. Read.
- EventHubs, Ed Boon: https://eventhubs.com/news/2018/sep/12/somebody-will-play-and-will-do-really-well-character-and-first-thing-everyone-says-ah-overpowered-ed-boon-talks-balance-and-more (lead).
- Local: [Owner feedback log](../../../99%20Vault%20Administration/History/Owner%20feedback%20log.md), [Give an external playtest a question and an exit contract](../../Studio%20Mastery/Player%20Experience%20and%20Production/28%20Give%20an%20external%20playtest%20a%20question%20and%20an%20exit%20contract.md).

## Evidence limits
SMASH's Feedback dashboard contents were not viewed.

## Next exercise
Export the last 30 days of Roblox feedback comments (owner action) and run the triage tags on them as a first pass.

Related: [Track L index](INDEX.md) · [67 Discord](67%20Discord%20community%20management%20for%20a%20Roblox%20game.md) · [10 Perceived power](10%20Perceived%20power%20versus%20measured%20power.md) · [26 Patch notes](26%20Patch%20notes%20that%20explain%20intent.md)
