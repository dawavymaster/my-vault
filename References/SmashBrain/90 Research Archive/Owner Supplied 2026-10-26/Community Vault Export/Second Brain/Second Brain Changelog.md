> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, meta, changelog]
---
# Second Brain Changelog

## 2026-10-25: Trove and Sera resolved
- Trove (roblox-ts): Sleitnick/rbxts-trove, found from the npm `repository` field. Note added.
- Sera: not a UI library. `@rbxts/sera` is serialization typings by loleris. The earlier "Sera UI library" entry was wrong. Corrected in the hub.
- GitHub API stayed rate-limited, so stats for both are unknown.

## 2026-10-25: art and docs batch
- Added rbx-dom (Roblox DOM and reflection data, 202 stars, MIT) and RBX Toolbox (Blender UGC export add-on, 100 stars, GPL-3.0, GUI only).
- Left out: expLODe (4 stars, work in progress), Roblox-API-Dump (1 star, last push 2025-05), creator-docs (already in Sources as Repo - Roblox creator-docs).

## 2026-10-25: category hubs
- Added 5 category hubs in `Tools/` (Luau Toolchain, Animation and Building, AI and MCP, Libraries, Testing and CI). Each hub links its tool notes (hub-and-spoke).
- Tool notes now link to their category hub under "See also", instead of to sibling tools.

## 2026-10-25: dev stack map
- Added [[Stack - Claude Roblox Dev Stack]]: the tool chain in project order (connect, setup, code, check, art). Linked from Second Brain Home.

## 2026-10-25: networking batch
- Added Zap (networking code generator, MIT). Its CLI command is unverified.
- Left out from the same search: InputContextHandler, ParallelPath, Pooler, LocalAudio, RX-Camera (too few stars, single author, or no license).

## 2026-10-25: one color per note
- Owner asked for every graph node in its own color. Replaced the folder color groups in `.obsidian/graph.json` with 2771 per-note groups (`path:` query per note, hue spread by golden angle). Earlier folder-group settings are in the session scratchpad.
- Caveat: colors beyond about 50 are hard to tell apart. Obsidian may be slower with this many groups.

## 2026-10-25: graph layout reverted
- Your screenshot showed one dense mass, not separate clusters. The cause was my layout tuning (lower repel, higher center pull). Restored centerStrength 0.5, repelStrength 12, linkStrength 0.8, linkDistance 120, nodeSizeMultiplier 1.2, lineSizeMultiplier 0.4, textFadeMultiplier -1.5, scale 0.0423 from the pre-tuning backup. Color groups unchanged.

## 2026-10-25: tools batch 4
- Verified 4 more tools with a Haiku agent: RbxUtil, Reflex, Hoarcekat (GUI only), rbxmk (CLI, command not run). Skipped duplicates already in the hub (rbxcloud, Argon, luau-lsp, luau).
- Tools folder: 56 notes.

## 2026-10-25: graph layout and cross-links
- Tuned graph layout in `.obsidian/graph.json` by judgment (not visually checked): centerStrength 0.6, repelStrength 9, linkStrength 0.6, linkDistance 90, nodeSizeMultiplier 1.3, lineSizeMultiplier 0.6, textFadeMultiplier -0.8. Backup of the earlier settings is in the session scratchpad.
- Added "See also" links between tool notes in the same category, so each category forms its own cluster.

## 2026-10-24: test runner pass
- Retried Lemur (API still rate-limited). Found it on GitHub at LPGhatguy/lemur: last update 2020, partial API. Added as reference only.
- Found Lest (lest-luau/lest, 12 stars, CLI) and Lute (luau-lang/lute, 355 stars, CLI) through search, and read their repo pages in the browser. Added notes with verdicts.
- Tools folder: 52 notes.

## 2026-10-24: library and testing pass
- Added 9 more tool notes (49 total in Tools/): @rbxts/trove (npm), luau-teardown, vide, vscode-rojo, luau-polyfill, run-in-roblox, jest-roblox-cli, place-ci-cd-demo. Each has a "Claude can use it?" verdict.
- Left out: Lemur (not found; API rate limit during the check, retry later), studio-run (0 stars, new, plugin permissions), and an unverified "ui.dev" library seen next to exploit-script PDFs.
- Trove (original Roblox repo) and Sera (UI library) were not found. Only ports and forks turned up.
- Graph color groups added for tools, YouTube and TikTok creators, and Creator Candidates.

## 2026-10-24: tool viability pass
- Checked every tool note against its README or docs (Haiku agents, no installs or downloaded code run). Added a "Claude can use it?" verdict to each note. Five CLI tools are confirmed; several are store-only or need a Studio or Blender click.
- Added 12 Roblox library notes (Charm, Iris, Janitor, ProfileService and others). Two names had no repo (Trove, Sera) and were left out.
- Fixed 35 broken wikilinks in Second Brain: 33 retargeted, 2 unlinked. None unresolved now.

## 2026-10-24: tools and repos pass
- Added [[Tools Hub]] and 29 tool notes in `Tools/`: 14 Luau toolchain, 8 animation and building, 7 Roblox MCP and Open Cloud. Stars, last push, license and status were read from the GitHub API by research agents on 2026-10-24.
- Left out: repos that auto-install plugins silently, repos with no license, and repos with almost no stars. Reasons are listed in the hub.
- Skipped an unofficial free copy of Moon Animator from GitHub (no license, not published by Roblox).
- Added a graph color group for `Second Brain/Tools`.

## 2026-10-24: creator search (unverified leads only)
- Searched for Roblox AI-vibecoding creators (YouTube and TikTok). Added [[Creator Candidates 2026-10-24]]: 11 YouTube and 8 TikTok leads.
- Not verified: no upload date was confirmed for any YouTube video, and no TikTok post was opened. No new profile notes were written.
- Flagged a `loadstring` script on a TikTok discover page as unsafe. Not run.
- Linked from [[Second Brain Home]].
- Dated the candidates with yt-dlp (metadata only). Verdicts added to [[Creator Candidates 2026-10-24]].
- Profiles for 4 kept creators: @SyphoDev, @mrwonderhow24 (YouTube), @tephra_dev, @officialtwinplayz (TikTok). Kept to coding-relevant content only (no view or date tables).
- Three @SyphoDev video notes written from captions (animation pipeline, horror and creature-game workflows, HTTP/API safety warnings).
- @mrwonderhow24 captions not pulled (YouTube HTTP 429). Retry later.
- Nothing deleted. Leftover files moved to scratch quarantine only.

## 2026-10-23: quality pass
Asked for: "double check everything, make sure it's actually useful, and add more."

### What was checked
- All 48 uploads: YouTube auto-captions read in full for 46, plus 1 duplicate and 1 compilation pointer. ffmpeg scene-detection keyframes (360p, at most 4 per video) were pulled for the visual videos (21 frames). The videos were deleted afterward.
- The creator's claims about Roblox features were compared with create.roblox.com/docs and Roblox Help: discovery signals, Ads Manager, Beta Mode, icon and thumbnail specs, thumbnail personalization, publishing and audience requirements, the paid random items policy, PolicyService, SocialService:PromptGameInvite, AvatarEditorService:PromptSetFavorite, and the younger-audience messaging guidance. Unverified numbers are labeled in each note.
- Captions were treated as untrusted: no prompt-injection text found. All new wikilinks resolve. No existing file was overwritten (copied with no-clobber).
- Every API name in the new notes was compared with the official Roblox creator docs (create.roblox.com/docs, read as raw Markdown/YAML from the Roblox/creator-docs repo): raycasting, pathfinding, beams, trails, input (mobile and Input Action System), and the class pages for CollectionService, ContextActionService, UserInputService, Humanoid, Path, Trail, Beam, GlobalDataStore, WorldRoot, RunService and the services in the cheat sheet.
- Deprecated APIs are flagged in the notes (`BadgeService:AwardBadge` → `AwardBadgeAsync`; `CollectionService:GetCollection` / `ItemAdded` are not tags).
- All new wikilinks point to existing notes. No existing filename was overwritten.
- Fetched docs were scanned for prompt-injection text: none found.
- All 105 notes from the first build: every API name and claim was compared with the official Roblox creator docs (create.roblox.com/docs, read from the Roblox/creator-docs repo) and with each source repo's README.
- Every video timestamp was checked against the video's captions. The old approximate `~M:00` times were replaced with exact caption times.
- Every wikilink: no unresolved links, no orphan notes, no name clashes with my existing vault.
- Safety scan (no scripts, HTML, iframes, plugin code or tracking links; only .md and .jpg files).

### Fixed (errors corrected)
- Repo - CameraService: `SetCameraView("Third Person")` was wrong. The README uses `"ThirdPerson"`. Added the real API (CreateNewCameraView, Shake(intensity, duration), Tilt, ChangeFOV, LockCameraPanning) and a correct usage snippet.
- Repo - ProfileStore: the snippet skipped the **nil check** on `StartSessionAsync` (a failed load would crash or wipe data), `AddUserId`, the `OnSessionEnd` kick and `EndSession`. Rewritten, and the full pattern now lives in Guide - ProfileStore Save System.
- Repo - react-lua: `Text = n` passed a number to a string property. Now `tostring(n)`.
- Repo - EasyMath: the pathfinding snippet ignored failure. Now it uses `pcall`, checks `path.Status == Enum.PathStatus.Success` and handles Jump waypoints.
- Repo - sentinelcore roblox-skills: the remote-validation snippet errored if the character or root part was missing. Now guarded.
- Repo - gue-hub (user): removed a claim about a "commissions plan" that isn't in my vault.
- Archived status added: Repo - JamieFristrom dungeonlife, Repo - place-ci-cd-demo, Repo - Rbx2Source (Knit was already marked).
- List - awesome-roblox (Wingsky6) and [[SKIPPED-SOURCES]]: the old note said the repo was "empty". It has an 8 KB README; only the file tree was empty.
- Video - Nisky Roblox Animation in Blender (Advanced 2026): removed tips that weren't in the video (Cycles F-curve modifier, Alt+G/Alt+R) and replaced them with what the video actually shows: Graph Editor Shift+E > Make Cyclic, OBJ export of the avatar and accessories, Duplicate Collection for a second rig, and the auto-keying warning.
- Video - SmartyRBX Ultimate Blender Modeling Guide: Shift+N is now marked as a tip, not something from the video.
- All 16 BrawlDev lesson notes: exact timestamps, steps rewritten from the captions (e.g. #18 Final Game now matches the real build: Touched/Duration value objects, gates found by name, countdown loop), plus correct leaderstats ordering facts (IsPrimary / Priority) from the official docs.

### Deleted
- `Repo - EndingsModule (unavailable)`: an empty placeholder (repo 404). It's still listed in [[SKIPPED-SOURCES]].

### Added
- How-to guides, each with steps, real API names, a complete Luau example and gotchas, checked against the official docs:
- Guide - ProfileStore Save System
- Guide - DataStore Save System
- Guide - Game Passes and Developer Products Shop
- Guide - Round System
- Guide - Leaderstats and Leaderboards
- Guide - Tools and Combat Hitboxes
- Guide - RemoteEvent Security and Server Validation
- Guide - Tweening UI
- Guide - ProximityPrompts
- Guide - Pet Follow System
- Guide - Obby Checkpoint System
- Quick references:
- Reference - Roblox Services Cheat Sheet
- Reference - Luau Quick Reference
- Reference - Common Bugs and Fixes
- Reference - Performance Checklist
- Every skill hub got a "How-to guides and references" section, and 15 hubs got new concrete how-to key ideas.
- [[Second Brain Home]]: new Guides and Quick references sections and a graph-color legend.
- Consistent type tags on every note (`skill-hub`, `lesson/video`, `source/repo`, `source/gist`, `source/list`, `source/dataset`, `guide`, `meta`) and graph view color groups.

### Counts
- Added: 50 notes (48 videos + 1 channel list + 1 guide) and 21 images. Edited: Home, Changelog, SECURITY-NOTES, SKIPPED-SOURCES and 4 skill hubs. Deleted: 0. Other passes running at the same time added other folders (Deep Dives, Business and Growth); `Second Brain` now has 221 notes, not counting `Drive Import`.
- Notes before: 119. Added: 8 (7 guides + 1 reference). Edited: Home, Changelog, SECURITY-NOTES and 14 skill hubs. Deleted: 0. Notes now: 127 (not counting the separate `Drive Import` folder, which appeared during this pass at 23:18 PT and was not touched).
## 2026-10-23: Rasdevblox channel pass
Asked for: analyze the whole @rasdevblox YouTube channel (ffmpeg plus captions) and add the useful parts to the vault.
- Notes before: 105. Rewritten: 17 video notes + 24 hubs + Home + SKIPPED-SOURCES. Fixed source notes: 10. Deleted: 1. Added: 15 (14 guides/references + this changelog). Notes now: 119.
## 2026-10-23: expansion pass
Asked for: one more pass to fill gaps with new guides, checked against the official docs.

Back to [[Second Brain Home]]

## 2026-10-23: TikTok @lihfolk import (Vault Keeper)
### Added
- 48 video notes: `Lessons/Video - Rasdevblox ...`
- Channel - Rasdevblox (Sources/Lists): every video grouped by theme
- Guide - Growing a Roblox Game (Rasdevblox Playbook): a step-by-step checklist with a "What was verified" section
- 21 keyframe images in `attachments/` (`ras_*.jpg`)
- How-to guides:
- Guide - Raycasting and Projectiles
- Guide - Custom Sprint and Stamina
- Guide - NPC Pathfinding Patrol and Chase
- Guide - Daily Rewards with DataStore
- Guide - Mobile and Console Input
- Guide - Beam and Trail VFX
- Guide - CollectionService Tags
- Second Brain/TikTok/@lihfolk/: @lihfolk Profile plus 16 video notes (caption, timestamped transcript, keyframes, steps), 134 .jpg (118 keyframes + 16 covers). Tagged source/tiktok. .mp4 skipped.
- Flagged in notes: unvetted third-party Claude plugins (read before installing), two videos encouraging multiple ChatGPT accounts (warning only, ToS), GUI-copying advice reframed as style reference. Bio email left out. No prompt injection found.
### Changed
- [[Second Brain Home]]: guide link, a "Growing a game" learning path, and a Video lessons entry and a Lists entry for the channel.
- Hubs: Skill - Game Design (Video lessons), Skill - Monetization (How-to guides and references), Skill - Logo and Graphic Design (Video lessons), Skill - UI and GUI (How-to guides and references).
- [[SECURITY-NOTES]] and [[SKIPPED-SOURCES]]: this pass's findings.
- [[Second Brain Home]]: new notes added to How-to guides and Quick references.
- Skill hubs got backlinks in "How-to guides and references": Skill - Scripting (Luau), Skill - Networking and Client-Server, Skill - Security and Anti-Exploit, Skill - Player Movement and Character Controllers, Skill - UI and GUI, Skill - Performance, Skill - Data Saving, Skill - Game Design, Skill - Monetization, Skill - Animation, Skill - Map Building, Skill - Studio Basics.
- Skill - NPCs and AI and Skill - VFX and Particles had no "How-to guides and references" section; it was added.
- [[SECURITY-NOTES]]: added this pass's findings.
- .obsidian/graph.json: 16 tag color groups added ahead of existing groups (backup: graph.json.bak-20261023-vk1). New snippet .obsidian/snippets/vault-colors.css (off until enabled).


## 2026-10-24: full color coverage (Vault Keeper 1)
- graph.json had reverted to dj's original 20 groups at 12:07 AM (likely Obsidian saving its in-memory copy). Rebuilt: 16 Second Brain tag/folder groups first, dj's 20 groups kept unchanged, 15 new groups for untagged notes outside Second Brain (Roblox Wiki/Current Engine, UFO for Eggs, each game's notes by filename, research, playtests/checks/audits, Claude and prompts, Hub, launch/market research, daily and misc core notes). 51 unique colors; a scan of all 2,181 notes found none uncolored. No notes outside Second Brain were edited. Backup: .obsidian/graph.json.bak-20261024-vk1.


## 2026-10-24: @lihfolk quality cleanup (Vault Keeper 1)
- Per dj's quality rule (recent and genuinely teaches Roblox dev), removed 4 notes from TikTok/@lihfolk: FedEx Orientation Vlog, Music Clip, ChatGPT Free Trial News, Join the Discord Promo, plus their 13 images. Profile index updated. Moved (not deleted) to .tools/removed-lihfolk-20261024. @lihfolk now has 13 notes.
- vault-colors.css: added the Second Brain/TikTok folder color (#69C9D0).


## 2026-10-24: TikTok @jakeinatx import + TikTok Creators hub (Vault Keeper 1)
- Added Second Brain/TikTok/@jakeinatx/: @jakeinatx Profile + 11 video notes (growth, onboarding, ads, revenue split, starting out), 92 .jpg. 13 of 24 downloaded posts skipped under the quality rule (lifestyle, promos, memes). Transcripts re-done locally for completeness; creator's first name redacted. His numbers are marked as unverified claims.
- Added TikTok Creators hub linking every creator profile.


## 2026-10-24: removed @roblox_studio_tutorial (Vault Keeper 1)
- dj approved removing @roblox_studio_tutorial (all videos older than 12 months) to save storage. Its folder was deleted by Vault Keeper 4; its entries were removed from TikTok Creators and Second Brain Home. The .tools backup of the removed @lihfolk notes was deleted to free space (source package still on the bot's computer).


## 2026-10-24: @andythropic import, @jakeinatx reconcile, TikTok Creators rebuild (Vault Keeper 1)
- Added Second Brain/TikTok/@andythropic/: @andythropic Profile + 3 video notes (Claude Code + Rojo workflow, not one-shotting the game, Sponsored Ads budget to front page), 27 .jpg in attachments/. The rest of the 55 posts were skits or campus content and were skipped.
- @jakeinatx reconciled against a full 53-video re-pull: now 5 notes (discovery/engagement/revenue, bounce rate and onboarding, ads budget, top 1 percent, remove these 5 things). Removed 6 notes plus their 48 images for being thin or generic advice: Dos and Donts of Roblox Dev, Engaged Players Requirement Cut to 250, How to Start Making Roblox Games, Roblox Revenue Split Explained, Supdoggy Advice (Start Small), Your First Games Will Fail (Ship More). Kept notes and the profile were replaced with v2 (business-growth tag, quality field, skipped list for the other 48 videos). Backup is in .tools/jakeinatx-backup-20261024.
- Rebuilt the TikTok Creators table from the folders on disk. @jarvislabsreal and @ash.robloxdev were left out because they are being removed. Home: the @jakeinatx line now says 5, an @andythropic line was added, and the @jarvislabsreal line was removed after Vault Keeper 2 deleted that folder.- Hub refreshed again after other keepers' syncs landed. It now lists 9 creators: @._zgoat 6, @andythropic 3, @cuhfilme 6, @dminer_rbx 21, @gnomecode 7, @jakeinatx 5, @lihfolk 12, @machv10 9, @whyitsjohnny 24.

- 2026-10-24 (Vault Keeper 1): deleted .tools\jakeinatx-backup-20261024 to free space per dj. The originals are still kept off the PC.


## 2026-10-24: @pr0_devv import (Vault Keeper 1)
- Added Second Brain/TikTok/@pr0_devv/: @pr0_devv Profile + 15 video notes (RemoteEvents, server authority, Input Action sprint, run animation, tool idle/walk animations, custom walk via Animate, retro constant easing, Bezier VFX, NPC pathfinding fix, tool welds and Grip, weapon spawner, face the mouse, owner welcome message, 2 beginner-series snippets), 88 .jpg keyframes (metadata stripped) in attachments/. Each note has steps, Creator Hub API names, gotchas and an original Luau example.
- Skipped 16 of 31 downloaded posts: 15 the package marked skip (quizzes, silent showcases, devlogs, kit promos, 1 older than 12 months), plus the Beginner Series Episode 1 trailer, which the package marked keep but has no steps. All listed on the profile.
- TikTok Creators rebuilt from disk: 12 creators (@._zgoat 6, @andythropic 3, @cuhfilme 6, @dminer_rbx 21, @gnomecode 7, @jakeinatx 5, @killedblox 4, @lihfolk 12, @machv10 9, @pr0_devv 15, @uglyydev 5, @whyitsjohnny 24). @flayodev is not on disk yet. Home: added the @pr0_devv line under TikTok sources.- 2026-10-24 (Vault Keeper 1): added @flayodev (VK2, 7 notes) to Second Brain Home and the TikTok Creators hub (13 creators).


## 2026-10-24 · Vault Keeper 1 · YouTube import (stewiepfing, Twist_VFX, ArTheDev, iamLudius)

- @stewiepfing Profile: 22 video notes (32 in package; 8 Short teasers, 1 thin news Short and 1 community showcase skipped).
- @Twist_VFX Profile: 6 video notes (6 in package, none skipped).
- @ArTheDev Profile: 7 video notes (9 in package; 2 motivation talks with no steps skipped).
- @iamLudius Profile: 4 video notes (7 in package; 1 career talk skipped, 2 rejected on re-check: server-UI opinion piece, animation story without a fix).
- Copied 226 files into Second Brain/YouTube without overwriting; 0 already existed and were left alone.
- Keyframes metadata-stripped in each channel attachments folder; no video files. Original Luau examples; API names checked against Creator Hub docs.
- YouTube Channels created or missing rows inserted; YouTube sources lines added to [[Second Brain Home]]; YouTube folder colour rule in vault-colors.css (backup vault-colors.css.bak-20261024-yt). graph.json untouched.
- No prompt injection found.


## 2026-10-24: YouTube hub refresh and Thumbnails and Icons rename (Vault Keeper 1)
- YouTube Channels refreshed from disk after the other keepers' installs landed: 13 channel rows. The @TizzyRBLX12 row now links both its profile and the deep dive. The Coming soon line was removed because every listed channel is now on disk.
- Thumbnails and Icons duplicate: Growth/Thumbnails and Icons.md is dj's own note (created 2026-10-01, before the agents) and was not touched. The Second Brain copy was renamed to Thumbnails and Icons (Second Brain) (same content, original backed up in .tools/backup-thumbnails-20261024) and the 33 links in 32 Second Brain notes that meant it now point to it, with the alias "Thumbnails and Icons". Bare Thumbnails and Icons links outside Second Brain now resolve only to dj's note.
