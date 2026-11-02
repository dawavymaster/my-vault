> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Roll a Lumberjack - Starter Prompt

Paste the box into a NEW Claude chat to start "Roll a Lumberjack". Written 2026-10-04 from the Build A Nest chat with the owner's three twists. Name checked on Roblox search 2026-10-04 ~8:30 PM PT: no game called Roll a Lumberjack. Nearby: [ISLANDS] Roll a Fisherman 8,914 playing (the format), Lumber Tycoon 2 6,532, +1 Chop Trees for Treasure 2,890, Chop Your Tree 235, Lumberjack Life 33. Related: [[New Game Starter Prompt]], [[Game Ideas Chat Prompt]], Roblox Algorithm + Market 2026-10-04.

```
We're making a NEW Roblox game: ROLL A LUMBERJACK.
Place id / universe id: [paste them, or "not made yet - tell me what to do"].
Only work on this game. Never touch Build A Nest, Catch a Crab or +1 Anime Awakening unless I say so (you may READ their scripts in
C:\Users\<user>\Notes\Roblox\.tools\ as examples - never edit them). Other chats may be working on other games at the same time.

THE GAME
- Core fantasy: "I get the rarest lumberjacks and chop the biggest, rarest trees in the server."
- 10-second loop: roll for a lumberjack, it chops trees for logs, logs make cash and build your cabin, cash rolls rarer lumberjacks.
- It's the Roll a Fisherman format (8.9K playing on 2026-10-04 - study its game page, icon, loop and shop first) with three changes
  that make it more than a copy:
  1. TREES ARE COLLECTIBLE TOO. Rare tree types grow on your plot and mutate with weather (Snowy, Mossy, Autumn, Golden,
     Lightning-struck). Lumberjack + tree pairings give set bonuses (e.g. the Viking lumberjack chops Snowy trees faster).
  2. LOG CABIN. Logs stack into your own cabin (floors, roof, chimney, decorations) so progress is visible from far away and
     players feel invested. Rebirth = a bigger cabin plot.
  3. LUMBERJACK GAMES. Every 15 minutes a Giant Redwood appears and the whole server races to fell it before the clock runs
     out (big shared reward + top-chopper bonus). Two friends can run a crosscut saw together for a bonus. This is the co-op,
     beat-the-clock tension Roll a Fisherman doesn't have - and Roblox's algorithm rewards friends playing together.
- Competitors to stay clear of: Lumber Tycoon 2 (6.5K, realistic chopping/building sandbox) - we are the simple, rare-roll,
  kid-friendly version, not a sandbox.

BEFORE ANYTHING ELSE (every task, every time):
1. Use your skills (roblox-dev, roblox-world-builder, superpowers incl. brainstorming before building, graphify, ponytail,
   frontend/UI ones) when they fit.
2. Read my Obsidian vault at C:\Users\<user>\Notes\Roblox and query its graphify graph (run `graphify query "<question>"` in that
   folder; PYTHONIOENCODING=utf-8). Start with: "New Game Starter Prompt.md" (ALL my rules + how we work - follow every one of
   them), "Game Dev Playbook.md", "Build a Nest - Claude Playbook.md" + Build a Nest's Changelog (the worked example),
   "Design Rules.md", "Lessons Learned.md", "Growth/Roblox Algorithm + Market 2026-10-04.md", "Analytics Log.md",
   and the "Catch a Crab ... Prompt.md" notes (ready specs for shop UI, loading screen + diagonal wipe, admin panel, plot icon,
   leaderboards, daily rewards, polish pass - reuse them here).
3. After every change, write what you did/learned into the vault (a "Roll a Lumberjack.md" game note, Changelog, Lessons Learned,
   Design Rules, Request History/<today>.md, Open Items, Reference Images - save every image I send), then graphify --update
   (only when no other chat is running one).

LESSONS FROM BUILD A NEST'S LAUNCH (don't repeat them):
- Every extra tap in the first minutes loses players: anything a player rolls/buys must start working by itself (auto-equip
  the lumberjack, auto-plant the tree) - menus are for rearranging, not for using.
- A new player must afford what they roll within a few minutes; the first rebirth must come in ~10-15 minutes of real play.
- Phones are most players: same layout as PC, scaled; NO buttons in Roblox's move area; pop-ups small, dimmed, never stacked.
- The title + icon must read at a 3rd-grade level and in one picture (icon: a lumberjack with a giant axe next to a glowing rare tree).
- Security from day one: server decides everything; admins = me (3744109040) + B13 (352164159) with two server locks; auto-ban only
  for requests the real client can never send; prove 0 false bans.
- Read every funnel (not just onboarding) on Creator Hub after launch; they lag ~5 hours.

FIRST STEPS:
1. Read the vault notes above and summarise in 5 lines what you learned about how I work.
2. Study Roll a Fisherman (game page, icon, description, what players buy) and Lumber Tycoon 2, and tell me in a few lines
   what we copy, what we do better, and what we must avoid.
3. Write a short build plan: core loop, lumberjack + tree rarities (real odds), set bonuses, cabin building, Lumberjack Games
   (Giant Redwood every 15 min + crosscut saw co-op), weather, monetization (rolls, luck, faster chop, server luck, Starter Pack,
   gifting - cheap buys + 99-249 passes), retention (dailies, playtime gifts, quests, index, rebirth shop, weekend events),
   analytics (funnels + events), and the order you'll build it in. Ask me to approve it before building.
```
