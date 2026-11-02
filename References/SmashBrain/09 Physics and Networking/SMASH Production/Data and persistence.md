---
title: Data and persistence
tags: [data, datastore]
date: 2026-10-11
---
# Data and persistence

## DataStores (all writes are server-only)

| Store | Type | Key | Script | Saves |
|---|---|---|---|---|
| `SmashUniverseProfiles_083` (`_Studio` in Studio) | DataStore | `Player_<UserId>` | UniverseRounds (Economy) | Schema 1, Credits, Owned skins, Equipped skin per hero, TotalEarned, RoundsPlayed, CreatedAt, UpdatedAt, Session lease, LastWriteToken |
| `SmashCampaign162` (`_Studio` in Studio) | DataStore | per player (format in CampaignProgress162) | CampaignProgress162 | heroes (level, xp, points, ranks, unlocked), selected hero, completed levels, result receipts, revision |
| `LB187_Knockouts`, `LB187_Wins`, `LB187_Earned` | OrderedDataStore | `u_<UserId>` | Leaderboards187 | running totals |

## Safety design (Economy)
- Session lease of 180s stops two servers writing the same profile; a busy lease is retried briefly.
- Autosave every 55s plus up to 12s of jitter.
- Writes use `UpdateAsync` with a write token so retries do not double-apply.
- If the lease is lost, writes stop (`ProfileStatus = SessionLost`).
- Invalid records are refused rather than overwritten.
- Retired skin ids stay owned.
- Studio uses separate stores, so tests never touch live data.

## Quest profiles (2026-10-11)

[Daily and weekly quests](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Daily%20and%20weekly%20quests.md) adds Quests to the existing Economy profile: version, Daily/Weekly period keys, objective definitions/progress/claimed flags, weekly bonus flag and megaPacks inventory. Claims and pack consumption share the existing lock/session lease/UpdateAsync writer. Progress uses the existing autosave and leave-save. Completed unclaimed rewards settle at rollover; saved packs persist across periods.

Related: [Economy shop and skins](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Economy%20shop%20and%20skins.md), [Leaderboards](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Leaderboards.md), [Campaign](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Campaign.md), [Game overview](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/INDEX.md)
