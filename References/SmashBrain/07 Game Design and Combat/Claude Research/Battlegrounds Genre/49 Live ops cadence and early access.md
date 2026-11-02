---
title: "Live ops cadence and early access"
tags: [research, battlegrounds, genre, live-ops, updates, early-access, deep-dive]
date: 2026-10-25
---
# Live ops cadence and early access

**Purpose.** Describe how the genre leaders ship content (how often, in what shape, how they announce it), since update spikes drive their peaks. Read this when planning SMASH's post-launch roadmap.

## What the logs show, in my words
- **Very fast early cadence.** HBG's 2023 log shows updates 1.1 to 4.2 between 21 April and 24 June: more than 40 numbered updates in about nine weeks. Many add a single move to a character in progress.
- **Characters ship in pieces through early access.** HBG released Hero Slayer to early access with one move (v2.0), added a move or two every few days, then made it public (v2.7). Azure Flames followed the same path. TSB's KJ update moved Martial Artist from early access to free and introduced a new early-access character with four moves; JJS lists characters with "Added" and "Finished" versions (e.g. added V1.15, finished V1.29). Early access is sold as a pass (TSB 299, JJS 345, HBG 245).
- **Big named updates create spikes.** TSB's peak (about 1 M concurrent, 2026-05-16) and JJS's peak (697 K on 2026-10-23, the "Hired Killer" week) line up with updates. Game titles carry the current update in brackets ("[HIRED KILLER] Jujutsu Shenanigans", "[AKUMA] untitled boxing game").
- **Logs are in game.** JJS has an in-game notebook update log and a Discord channel; TSB added an in-game changelog GUI; HBG's wiki copies Discord posts. JJS also deliberately "withholds certain added features or even buffs/nerfs to let the community find out", which keeps players experimenting.
- **Anniversaries and April Fools are content.** JJS's "EVERYTHING Update" on 1 April 2025 and "SOMETHING Update Part 2" on 1 April 2026.
- **Hotfixes are frequent and honest.** JJS V1.83.1 rolled back destruction one patch after rewriting it.

## Application to Smash Universe
SMASH's release keeps 60 heroes public and holds the rest back ([Public release](../../SMASH%20Systems/Public%20release.md)). That is a ready-made content pipeline.
- **Proposal:** release held-back heroes on a steady rhythm (one every 1-2 weeks) with the update name in the game title, a short in-game "What's new" panel, and an event map dressing when possible.
- An early-access pass for the next hero is genre-standard; it must be owner-approved and the hero must go free (or pack-eligible) when finished.
- Keep a public changelog note in the vault for each release ([History/Timeline](../../../99%20Vault%20Administration/History/Timeline.md) already records changes).

## Failure checklist
- [ ] A held-back hero ships incomplete without being labelled early access.
- [ ] Updates have no in-game announcement, so players miss them.
- [ ] Hidden balance changes surprise players in ranked or paid contexts.
- [ ] A rewrite ships without a rollback plan.

## Sources
- HBG Update Log (2023 section): https://heroes-battlegrounds.fandom.com/wiki/Update_Log ; Early Access: https://heroes-battlegrounds.fandom.com/wiki/Early_Access
- JJS Update Log (notes on format, withheld changes, special update names): https://jujutsu-shenanigans.fandom.com/wiki/Update_Log ; Characters (added/finished versions): https://jujutsu-shenanigans.fandom.com/wiki/Characters
- TSB KJ update notes: https://www.sportskeeda.com/roblox-news/the-strongest-battlegrounds-kj-update-patch-notes
- Platform data (game names with update tags) and RoWatcher peaks: see [02](02%20Market%20snapshot%202026-10-25.md)
- SMASH: [Public release](../../SMASH%20Systems/Public%20release.md), [Timeline](../../../99%20Vault%20Administration/History/Timeline.md)

## Evidence limits
The causal link between updates and peaks is inferred from dates, not proven.

## Next exercise
Draft a 12-week release calendar using the held-back hero list, one hero per 1-2 weeks, with the update name and one supporting change per release; share it with the owner as a proposal.

Related: [Track G index](INDEX.md) · [50 Balance patterns](50%20Balance%20patterns%20read%20from%20patch%20notes.md) · [48 Retention](48%20Retention%20systems%20-%20quests%20titles%20leaderboards%20events.md) · [L Live ops](../../../90%20Research%20Archive/Campaigns/Claude%20Research%20Campaign%202026-10-25/INDEX.md)
