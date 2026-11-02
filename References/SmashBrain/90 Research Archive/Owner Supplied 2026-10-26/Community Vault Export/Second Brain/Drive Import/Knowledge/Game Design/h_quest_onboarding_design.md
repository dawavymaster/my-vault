> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-game-design
source: "Google Drive folder 'aihivemind' (brain/game_design), imported 2026-10-23, scrubbed"
---
# Quests, Dailies and Onboarding (FTUE)
Skills: [[skill_game_design]] (+ [[skill_ui_gui]], [[skill_hud_design]])
Source: `roblox-docs/game-design/introduction-to-quest-design/*`, `onboarding/*`, `onboarding-techniques/*`, `season-pass-design/*`
- Three quest types, each serves different goals: Quests (story, long goals, tutorials, unlocks), Achievements (mastery, collection, show-off rarity %), Dailies (session reason to return, resource drops).
- Show rarity on badges/achievements ("1.5% insane", "0.2% impossible") - rare badges become bragging goals.
- Quest panel layout: title, short "why" text, reward amount, next step with an Abandon button. One current segment at a time ("talk to Henry").
- Limited-time quest broadcast in chat/top banner ("complete 1,000 floors for a special mount") drives event playtime.
- FTUE funnel: Tap Play -> start first-time experience -> finish FTUE -> return. Measure each step; biggest drop = fix first.
- Teach controls in context with icons (WASD Move, click Pass/Shoot, Space Tackle, Shift Sprint) and a celebratory end beat.
- Timed hints: if the player idles ~X seconds without doing the target action, pulse/glow the button (yellow outline) instead of a wall of text.
- Daily missions UI: icon, two-line task text (room for translation), x/y progress bar, Claim button, lock icon for premium rows, refresh countdown.
- Season pass grid: free row + premium row with locks, tiers 1-10, final big reward boxed, timer "season ends in".
- HSP: onboarding = walk to ranger station, highlight flashlight key with timed hint; dailies = "survive 1 night", "find 3 notes".
Related: [[h_virtual_economy_balancing]] · [[h_live_ops_events_updates]] · [[horror_ui_style]]
Linked from: [[h_edu_particle_beam_recipes]] · [[h_round_based_arena_loop]]
