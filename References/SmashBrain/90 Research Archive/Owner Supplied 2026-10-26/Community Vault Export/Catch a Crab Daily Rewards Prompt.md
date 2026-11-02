> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Catch a Crab Daily Rewards Prompt

Paste into the Catch a Crab chat. A copy of Build A Nest's 7-day daily rewards (NestConfig `C.Daily`, NestServer `handlers.Daily`, NestClient Daily window + DAILY tile), for crabs. Written 2026-10-04 from the Build A Nest chat. Related: [[Catch a Crab]], [[Build a Nest]], [[Catch a Crab Leaderboard Prompt]].

```
Make the Catch a Crab DAILY REWARDS - a copy of Build A Nest's 7-day login streak.
Before starting: use your skills, read the vault (Design Rules, Lessons Learned, Catch a Crab, Roblox Wiki "Daily Login Rewards",
Growth "Getting Players" 4b) and run `graphify query "Build a Nest daily rewards streak"` in C:\Users\<user>\Notes\Roblox.
Reference to READ (never edit): .tools\BuildANest\NestConfig.luau (C.Daily, C.RewardCash, C.RewardText), NestServer.luau
(handlers.Daily, giveReward, the DailyReady attribute), NestClient.luau (refreshPanel "Daily", the DAILY tile + red "!" badge, the
auto-open after loading, the notification opt-in after a claim).

REWARDS (CrabConfig C.Daily, 7 days, then it loops):
- Day 1 cash, Day 2 2x Cash boost 15 min, Day 3 cash, Day 4 a crab, Day 5 cash, Day 6 2x Cash 30 min, Day 7 an EXCLUSIVE crab you can't
  catch anywhere else (Build A Nest: the Golden Chick) - show Day 7 from day 1 so players have a goal.
- Cash = minutes of the player's OWN cash per second with a floor (Build A Nest: 10 / 20 / 40 min, floors $500 / $2K / $8K), so it stays
  worth it at any stage. VIP pass = 2x every non-crab reward ("(VIP: 2x!)" in the header).

STREAK RULES (server only, real UTC days - no fake timers):
- today = os.time() // 86400. Claimed today -> "Come back tomorrow for the next reward!". Claimed yesterday -> day + 1, otherwise back to
  Day 1. Save {Day, Last} in the profile; set player attributes DailyReady + DailyDay for the client. Cooldown on the remote.
- Log a custom event "DailyReward" (day number) and economy events for the cash.

LOOK + FLOW (owner feedback from Build A Nest):
- DAILY tile in the top-right reward row (calendar icon "31" from the Free Icon Pack v3.1 "1st Outline 256px") with the red icon-pack "!"
  when a reward is ready (also when a daily quest is ready).
- Window "Daily Rewards": "Come back every day for better rewards! (VIP: 2x!)", 7 big cards in a row (cash = green, boosts = orange,
  crab = blue, Day 7 = gold with a moving shine + its name in gold), today's card outlined, big green "CLAIM DAY N!" button; after claiming
  a real countdown "Next reward in 6h 14m". Cards + icons fill the window; readable on phones (same layout, just scaled).
- Opens by itself once per join when a reward is ready - but only after the loading screen, never during the tutorial (new players get
  ~20 s of calm after it), and never on top of another open window.
- After a claim: reward message + sound, then Roblox's "turn on notifications?" prompt (ExperienceNotificationService CanPromptOptInAsync /
  PromptOptIn, 2.5 s later) + the "your daily reward is ready" notification the next day (copy Build A Nest's DAILY REMINDER block:
  Open Cloud package, MemoryStore sorted map, live only, never in Studio). Notification string made on Creator Hub > Engagement > Notifications.

DONE WHEN: selftest checks (streak +1, reset after a missed day, no double claim same day, VIP 2x), tested on iphone_14 /
iphone_16_pro_max / ipad_9th_generation / hd_1080 (show me), installed in EDIT mode, HTTP off, saved + published with SaveStudio.ps1
"Catch" -Publish, version checked on Creator Hub, vault Changelog / Lessons / Request History updated.
```
