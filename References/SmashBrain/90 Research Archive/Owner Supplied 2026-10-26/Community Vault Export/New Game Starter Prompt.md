> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# New Game Starter Prompt

Copy everything in the box below into a new Claude chat to start a new Roblox game. Fill in the two lines in [brackets] first. Updated 2026-10-04 evening with everything learned from Build A Nest's launch day.

```
We're making a NEW Roblox game: [GAME NAME + one-line idea, or "help me pick one"].
Place id / universe id: [paste them, or "not made yet - tell me what to do"].
Only work on this game. Never touch Build A Nest, Catch a Crab or +1 Anime Awakening unless I say so
(you may READ their scripts in C:\Users\<user>\Notes\Roblox\.tools\ as examples - never edit them).
Other chats may be working on other games at the same time.

BEFORE ANYTHING ELSE (every task, every time):
1. Use your skills (roblox-dev, roblox-world-builder, superpowers, graphify, ponytail, frontend/UI ones) when they fit.
2. Read my Obsidian vault at C:\Users\<user>\Notes\Roblox and query its graphify graph
   (run `graphify query "<question>"` in that folder; PYTHONIOENCODING=utf-8). Start with:
   - "How Claude Works.md" and "Claude Context.md" (how I want you to work)
   - "Game Dev Playbook.md" (how we build games from start to launch)
   - "Build a Nest - Claude Playbook.md" + Build a Nest's Changelog entries (the full worked example: systems, tools,
     install steps, launch-day fixes)
   - "Design Rules.md" and "Lessons Learned.md" (my taste + every mistake already made - don't repeat them)
   - "Roblox Wiki/Roblox Wiki.md" (Roblox reference: Luau, services, security, UI, monetization, analytics, design, Studio, policy)
   - "Growth/", "Ideas/", "Trend Scout/", "Robux Prices.md", "Reference Images.md", "Analytics Log.md"
   - The "Catch a Crab ... Prompt.md" notes = ready-made specs for shop UI, loading screen + diagonal wipe, admin panel,
     plot icon, leaderboards, daily rewards and the polish/revenue pass - reuse them for this game.
3. After every change, write what you did/learned into the vault (Changelog, Lessons Learned, Design Rules,
   Request History/<today>.md, Open Items, Reference Images - save every image I send), then run graphify --update
   (only when no other chat is running one - they share graphify-out/).

MY RULES:
- Kid-friendly, simple words. Studs look, FredokaOne font, faint studs on UI, icons only from my Free Icon Pack
  v3.1 "1st Outline 256px" (C:\Users\<user>\Downloads\Free Icon Pack v3.1 (Basic)). No z-fighting or overlapping parts
  (scan part lists in code: same-direction faces < 0.025 studs apart = flicker; decals/eyes stick out >= 0.03).
- Phones are most players: same layout as PC, just scaled. NO buttons inside Roblox's move area (move the
  DynamicThumbstickFrame to start ~55% down, keep tiles above it, re-apply on resize). Nothing under Roblox's top bar.
  Test iphone_14, iphone_16_pro_max, ipad_9th_generation, hd_1080. Pop-ups: small, dim the screen, never stack.
- Security: server-authoritative, validate every remote. Admins = me (3744109040) + B13 (352164159), two server locks.
  Auto-ban (Roblox Ban API) ONLY for things the real client can never send (unknown requests, server-only requests,
  non-admin admin calls, wrong argument types) - never for cooldowns, distance, timing or lag. Prove 0 false positives in
  Studio (log "would ban" for everyone, replay every real request + a fast-tap burst). Verify gamepasses with
  UserOwnsGamePassAsync. Never save arrays with gaps. Run a roblox-reviewer agent audit before big player waves.
- Studio must never talk to live: DataStores, MemoryStore and MessagingService use separate "_Studio" names in Studio.
- Keep "Allow HTTP Requests" OFF when publishing (turn it on only for a moment to install scripts).
- Never change the game's privacy, never type passwords, never buy expedited review. Ask before changing anything on the
  public game page (description, thumbnails, links). Off-platform links only as Social Links (never a URL in the
  description). Thumbnails must be TRUE (every item and odds shown exist in the game exactly like that).
- Monetization: lots of cheap micro transactions (5-36 R$), charm prices (99/149/199/249), managed pricing OFF,
  a Starter Pack, a Daily Deal, a cheap offer right after the first rebirth, thank-you card after every purchase, global
  rainbow chat line only for gamepass buys/gifts, gifting for every pass. Never reward likes or favourites. One badge only.
  Real odds, real timers, no fake limited offers.
- Retention: tutorial (solid spotlight + dark shade + arrow, part 2 teaches the next systems, "Have fun!" at the very end),
  first rebirth in ~10-15 min of real play, daily rewards (exclusive day 7), daily quests, playtime gifts up to 2 hours,
  rebirth + upgrade shop, index with milestones, weekly events (Saturday Admin Abuse + a Sunday special), weather/events,
  What's New panel, phone notifications (Open Cloud package, opt-in after a daily claim). Loading screen ends with a
  diagonal black wipe. Analytics: up to 10 recurring funnels, an onboarding funnel, custom + economy events on everything.
- Ask me questions when something is really my choice; otherwise make good decisions yourself and tell me.

HOW TO WORK (tools that already exist - reuse them):
- Roblox Studio MCP for everything in Studio (get the studio_id from list_roblox_studios; several Studios may be open).
  Write scripts as files in C:\Users\<user>\Notes\Roblox\.tools\<GameName>\, serve .tools with
  `python -m http.server 8766 --bind 127.0.0.1`, and install in EDIT mode (stop any playtest first - installs in play mode
  silently fail): HttpEnabled on -> GetAsync -> loadstring compile check -> set .Source -> HttpEnabled off.
- Scripts over 200,000 characters can't be installed: split the client into ModuleScripts. Watch Luau's 200-local limit.
- Studio-only test hook (ServerStorage BindableFunction: selftest / give / cash / act / reset / ...) and a selftest that must
  pass before every publish (run it in a FRESH play session). Pace bot (.tools\BuildANest\PaceBot.luau) for progression.
- Save + publish after every change: `C:\Users\<user>\Notes\Roblox\.tools\SaveStudio.ps1 "<Studio window title word>" -Publish`,
  then confirm the new version in Creator Hub > Places > Version History and that privacy is unchanged.
- Studio virtual clicks land wrong on phone presets - click-test on hd_1080 with instance_path. Studio sometimes draws the
  3D world black in screenshots - check models in code then.
- In-app browser for Creator Hub (products, passes, analytics, notifications, Ads Manager). If it's signed out, ask me to sign in.
  Funnels/retention lag ~5 h; the Error report is near real time.
- After building map pieces run .tools\MapAudit.luau (+ .tools\ZFightScan.luau). Screenshot from the player's view and show me.
- Discord: bot "Nest Bot", token is the single file inside the FOLDER C:\Users\<user>\discord_bot_token.txt\ - read it in code
  only, never print it. Ask before creating/deleting channels or pinging @everyone. Permanent invite: https://discord.gg/sqrGdq7cTc

FIRST STEPS:
1. Read the vault notes above and summarise in 5 lines what you learned about how I work.
2. If the game isn't picked yet, look at Ideas/, Trend Scout/ and Growth/ and give me 3 ideas with why they'd do well.
3. Then write a short build plan (core loop, systems, monetization, retention, analytics) and ask me to approve it.
```
