> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Catch a Crab Admin Panel Prompt

Paste into the Catch a Crab chat. A copy of Build A Nest's admin panel (NestServer "ADMIN PANEL" block + NestClient `name == "Admin"` window), for crabs. Written 2026-10-04 from the Build A Nest chat. Related: [[Catch a Crab]], [[Build a Nest]], [[Catch a Crab Shop UI Prompt]], [[Catch a Crab Loading Screen Prompt]].

```
Make the Catch a Crab ADMIN PANEL - a copy of Build A Nest's, for crabs.
Before starting: use your skills (roblox-dev security/architecture, roblox-ui), read the vault (Design Rules, Lessons Learned,
Catch a Crab, Systems) and run `graphify query "Build a Nest admin panel security"` in C:\Users\<user>\Notes\Roblox.
Reference to READ (never edit): .tools\BuildANest\NestServer.luau (the "ADMIN PANEL" do-block, handlers.Admin, SERVER_ADMINS) and
.tools\BuildANest\NestClient.luau (refreshPanel `name == "Admin"`, the ADMIN tile, the admin message feed, the Admin Abuse panel).

SECURITY FIRST (owner: "no players except me and B13 have absolutely ZERO way of getting the admin panel. I dont want hackers"):
- Admins: owner 3744109040 + B13 352164159 only. TWO locks on the server for every admin action: C.IsAdmin(userId) from CrabConfig AND a
  server-only SERVER_ADMINS table inside CrabServer. Both must say yes. The client panel is only a view - it never decides anything.
- Non-admins: the ADMIN button/window is never even created for them. Any admin remote call from a non-admin = ignored + logged as the
  custom event "AdminDenied". Validate every argument (types, known ids, clamp minutes/amounts).
- Every typed text (global messages) goes through TextService:FilterStringAsync (PublicChat) before anyone sees it.
- Selftest checks: "non-admins can't use ANY admin command" (call every command with a fake non-admin, nothing changes) and
  "admins: owner + B13 only".

WHAT IT DOES (every action reaches EVERY server):
- MessagingService topic + a MemoryStore HashMap for timed events (so servers that start later still get them).
  In Studio use "CrabAdmin_Studio" for BOTH (Studio must never switch events on for real players), live "CrabAdmin".
- Commands: Message (owner chat line rising up the screen with the admin's avatar + "Name: text"; B13 shows as "B13" with their avatar),
  2x Luck / 3x Luck "ADMIN ABUSE" / 2x Cash for N minutes (1-120), Cash Rain (N minutes of each player's own cash), Tide weather now
  (Low Tide / Storm / Full Moon / Rainbow), free crab/item for everyone (pick from a list), STOP (ends every admin event everywhere;
  paid boosts keep their own timers). Log "AdminAction" custom events.
- Weekly Admin Abuse (like Build A Nest's Saturday 18:00-19:00 UTC): automatic 3x Luck + cash rains, a countdown "SIGN UP FOR ADMIN ABUSE"
  style tile, and the Discord bot posts reminders (ask the owner before pinging @everyone).

LOOK (match the game, owner: "make this match the style of our game"):
- ADMIN tile top-left next to the NEXT GOAL bar (crown icon from the Free Icon Pack v3.1 "1st Outline 256px"), only for admins.
- Shop-style window: studded header, sections "~ MESSAGE ~", "~ EVENTS ~", "~ WEATHER ~", "~ FREE ITEM FOR EVERYONE ~" with icon cards and
  big buttons, minute pickers (- / +), a red STOP ALL button. Same swipe-safe tapConnect buttons, readable on phones (test iphone_14,
  iphone_16_pro_max, ipad_9th_generation, hd_1080). No rainbow chat lines for admin events (chat only for gamepass buys/gifts).

DONE WHEN: selftest passes (incl. the two security checks), tested in Studio as admin AND as a fake non-admin, screenshots on 4 devices
(show me), installed in EDIT mode, HTTP off, saved + published with SaveStudio.ps1 "Catch" -Publish, version checked on Creator Hub,
vault Changelog / Lessons / Design Rules / Request History updated.
```
