---
title: Leaderboards
tags: [leaderboards]
---
# Leaderboards

## For players
"Hall of Legends" boards in the lobby: TOP KNOCKOUTS, TOP WINS, TOP EARNERS.

## Where
- `ServerScriptService.Leaderboards187`.
- Fed by `ServerStorage.LeaderboardEvent187` (a server-only event; no remotes).
- Boards are any BasePart tagged `Leaderboard187` with the attribute `Stat` set to Knockouts, Wins or Earned.

## How it works
- `Economy.Reward` fires the event:
  - reason "Player knockout" adds 1 Knockout;
  - reason "Round winner" adds 1 Win;
  - every credited amount adds to Earned.
- Counts are batched per player and flushed with `IncrementAsync` (3 tries) to ordered DataStores `LB187_Knockouts`, `LB187_Wins` and `LB187_Earned`, keyed `u_<UserId>`.
- Display names are fetched with `GetNameFromUserIdAsync`; if that fails the board shows "Hero <id>".

## Known issues and history
- 187: added.
- The third board counts Credits earned (TOP EARNERS). It does not show the current balance.

Related: [Economy shop and skins](Economy%20shop%20and%20skins.md), [Data and persistence](../../09%20Physics%20and%20Networking/SMASH%20Production/Data%20and%20persistence.md), [Game overview](INDEX.md)
