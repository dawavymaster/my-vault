> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Catch a Crab Leaderboard Prompt

Paste into the Catch a Crab chat. A copy of Build A Nest's in-world leaderboards (NestServer "leaderboards" block + the Hub boards in NestWorldBuilder), for crabs. Written 2026-10-04 from the Build A Nest chat. Related: [[Catch a Crab]], [[Build a Nest]], [[Catch a Crab Plot Icon Prompt]].

```
Make the Catch a Crab LEADERBOARDS - a copy of Build A Nest's.
Before starting: use your skills (roblox-dev data/persistence, roblox-world-builder), read the vault (Design Rules, Lessons Learned,
Catch a Crab, Roblox Wiki "Data and Saving" / OrderedDataStore notes, Reference Images "2026-09-26 ref 118" and
"BN - leaderboard title overlaps board") and run `graphify query "Build a Nest leaderboards"` in C:\Users\<user>\Notes\Roblox.
Reference to READ (never edit): .tools\BuildANest\NestServer.luau (the "leaderboards" block: LB_STATS, lbWrite, lbRefresh, lbDraw) and
the Hub leaderboard boards in .tools\NestWorldBuilder.luau.

WHAT THEY SHOW (3 boards, top 50 each - pick stats players care about; suggested):
- TOP CASH/S (green) - cash per second right now (owner picked this over "total cash made" in Build A Nest).
- TOP REBIRTHS (red).
- BIGGEST CATCH or MOST CRABS IN INDEX (gold) - one clear word in the title (a tester didn't understand "TOP NEST"; "TALLEST NEST" fixed it).
- Also Roblox's player list (top right) shows "Cash/s" as an IntValue in leaderstats (NUMBER, not text - text sorts "$9" above "$100").

DATA (server only):
- One OrderedDataStore per stat. Studio uses separate names ("CatchACrab_LBStudio_<Stat>"), live "CatchACrab_LB_<Stat>" - Studio must
  never write live boards.
- Write each player's values every 2 minutes (spaced 1 s apart per player) + when they leave; all in pcall with a warn on failure; integers
  only (store decimals as tenths).
- Read GetSortedAsync(false, 50) once a minute per server; display names in ONE batch with UserService:GetUserInfosByUserIdsAsync
  (100 ids per call) and cache them.
- Add the new stores to the GDPR/RTBF (right to be forgotten) templates on Creator Hub like Build A Nest's "BuildANest_LB_*".

LOOK (owner ref 118 - "2026-09-26 ref 118.webp"):
- Boards stand in the hub where every player walks past (Build A Nest: 3 at each end of the path, the side ones curved in toward the
  middle). Slate stud pillars with X-pattern caps, a header, a coloured "TOP 50 ..." title floating ABOVE the pillar tops (it overlapped
  the board once), all titles at the same height, sized in studs so they never overlap from an angle.
- SurfaceGui list (FixedSize canvas, LightInfluence 0, MaxDistance ~120): rows alternate two dark blues, "#1/#2/#3" in gold / silver /
  bronze, name (truncated, never wrapped), value right-aligned in green. "Loading..." first, "Be the first!" when empty. FredokaOne.
- Studs look, no z-fighting (run .tools\MapAudit.luau after building), screenshot from the player's approach angle.

DONE WHEN: selftest has a leaderboard check (write -> read back in Studio stores), boards fill in Studio with test data, look right on
iphone_14 / iphone_16_pro_max / ipad_9th_generation / hd_1080 (show me), installed in EDIT mode, HTTP off, saved + published with
SaveStudio.ps1 "Catch" -Publish, version checked on Creator Hub, vault Changelog / Lessons / Request History updated.
```
