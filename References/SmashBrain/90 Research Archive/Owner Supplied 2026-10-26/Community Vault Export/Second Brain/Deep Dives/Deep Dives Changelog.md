> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [deep-dive, type/changelog, meta]
created: 2026-10-23
---
# Deep Dives Changelog

Back to [[Deep Dives Index]]

## 2026-10-23: first expansion pass (Vault Keeper 2)

### Files created (all in `Second Brain/Deep Dives/`)
- `Deep Dives Index.md`: hub for this folder.
- `Deep Dive - DataStore Session Locking and Retries.md` (type/system): a hand-built session lock with UpdateAsync, plus exponential-backoff retries and shutdown handling.
- `Deep Dive - Tycoon From Baseplate to Publish.md` (type/project): a full tycoon build, from plot layout through publish steps.
- `Deep Dive - Simulator Collect Sell Rebirth Loop.md` (type/project): the simulator loop with cost-curve math and server-only actions.
- `Deep Dive - Tower Defense Waves and Targeting.md` (type/system): enemy movement, waves, targeting modes and placement validation.
- `Deep Dive - Genre Design Breakdown.md` (type/genre): a four-genre comparison plus official monetization rules.
- `Deep Dives Changelog.md`: this file.

Nothing outside `Deep Dives/` was edited, renamed or deleted. No existing filename was overwritten.

### Why these topics
The existing vault already covers basic DataStore and ProfileStore saving, RemoteEvent validation, combat hitboxes and obby checkpoints (Guides/). The Blender→Studio pipeline is covered in Drive Import (lesson_blender_to_studio_import, e_surface_appearance_pbr_maps and related notes). The biggest gaps were: how session locking actually works, a full tycoon or simulator project, tower defense systems, and a design comparison across genres.

### Verification
- Every class, method, property, event and enum in the notes was checked against the official reference (create.roblox.com/docs, read as raw files from the Roblox/creator-docs GitHub repo, with a spot-check of the live GlobalDataStore page).
- Facts confirmed in the docs: UpdateAsync cancels on a `nil` return, can call the callback more than once, the callback can't yield, and leaving out the UserIds/metadata returns clears them. Also confirmed: JobId is empty in Studio; BindToClose gives 30 s; per-key limits are 25 MB/min read and 4 MB/min write, 4,194,304 per value, and 50-character keys; GetAsync caches for 4 s; Humanoid:MoveTo times out after 8 s; PivotTo/GetPivot belong to PVInstance (not Model directly).
- New findings worth knowing:
  - `OverlapParams.IncludeInstances` / `ExcludeInstances` supersede `FilterDescendantsInstances` + `FilterType` for new work.
  - `MarketplaceService:BindReceiptHandler` is a newer alternative to `ProcessReceipt`.
  - Engagement-Based Payouts were replaced by Creator Rewards (2025-07-24).
  - Publishing now requires an age check, and releasing to all ages has extra requirements.
- Marked as not fully verified:
  - The reference page for `Tool.Activated` doesn't explicitly say it fires in a server Script (the common pattern, also used in Guides/). The simulator note says to test it in Server & Clients mode.
  - The conveyor behavior is documented on the older `Velocity` property; the tycoon note says that `AssemblyLinearVelocity` is the replacement.
  - The client-side visuals pattern for tower defense is labeled a design pattern, not an API.
- Design and genre advice that isn't from Roblox docs is labeled as general reasoning. Official rules are marked **(official)**.

### Safety
- Only plain .md files. No HTML, JS, dataviewjs, templater, plugins or .obsidian changes. No personal info.
- No code was copied from the web, and no fetched code was run. All Luau examples were written fresh.
- Fetched pages were scanned for prompt-injection text: **none found**. (The only match for "ignore all" was normal OverlapParams documentation: "the query will ignore all part collision properties".)
- No exploit or cheat content.

## 2026-10-23: channel deep dive, TizzyRBLX12 (YouTube)

### Files created (all in `Second Brain/Deep Dives/Channels/TizzyRBLX12/`)
- `TizzyRBLX12 Channel Overview.md` (type/channel-analysis): what the channel teaches, themes, all 22 videos with links, best videos to start with.
- `TizzyRBLX12 - Game Design Building Blocks.md`: fantasy / mechanic / loop / RNG / level / tension / progression / collection framework, 80/20 rule, virality checklist.
- `TizzyRBLX12 - Onboarding and First Session.md`: first 30/90 s rules, contextual tutorials. Luau: onboarding funnel logging and once-only tips.
- `TizzyRBLX12 - Progression and Economy Tuning.md`: milestones, paid tester logs, economy breakers. Luau: progression logging and a buy-max helper.
- `TizzyRBLX12 - Monetization Playbook.md`: pain → product, consumables, purchase pathways. Luau: a stacking timed dev product and a capped shop nudge.
- `TizzyRBLX12 - Stats Algorithm and Iteration Loop.md`: funnel, metric glossary (June 2026 framing), stat → fix table, hypothesis loop.
- `TizzyRBLX12 - Live Ops Workflow.md`: data sources, weekly cadence. Luau: feedback mailbox ProximityPrompt.
- `TizzyRBLX12 - Market Research and Idea Finding.md`: rising-game filters, ocean colors, demand outside Roblox, idea scorecard.
- `TizzyRBLX12 - Titles Thumbnails and Sponsored Ads.md`: packaging rules, thumbnail concepts, ad budget and when to stop.
- `TizzyRBLX12 - Production Hiring and Team.md`: MVP pipeline, hiring and contracts, condensed mindset lessons.
- `attachments/`: 3 keyframe jpgs (funnel, D1 checklist, product → pain), cropped and with the creator's webcam masked.

### Method
- yt-dlp listed the channel: 22 uploads, no Shorts or streams tabs. English auto-captions (en-orig) were pulled for all 22.
- ffmpeg extracted keyframes from ≤360p temporary downloads (scene select, 640 px wide, interval fallback) for 21 of 22 videos. Every video file was deleted afterwards. One video (RQe-MLgY_Zc) was blocked by a YouTube bot check, so it was analyzed from captions only.

### Verification
- API names were checked on create.roblox.com/docs:
  - AnalyticsService: LogOnboardingFunnelStepEvent, LogProgressionCompleteEvent
  - MarketplaceService: ProcessReceipt and BindReceiptHandler
  - Enum.ProductPurchaseDecision
  - ProximityPrompt: Triggered, ActionText, ObjectText, HoldDuration
  - Instance attributes
  - RemoteEvent: FireClient
  - Players: GetPlayerByUserId, PlayerAdded, PlayerRemoving
- Algorithm and ad numbers are the creator's claims and are labeled that way.

### Safety
- Plain .md and .jpg only. No existing file was overwritten, and nothing outside `Channels/TizzyRBLX12/` was changed except this appended entry.
- The channel has no code, so all Luau was written fresh. No code was run.
- No exploit or cheat content. No prompt-injection text found in captions or descriptions.
- No personal info: the creator's age and life details, collaborator names, and invite links were left out.

## 2026-10-24: TikTok import, @jarvislabsreal

### Files created (all in `Second Brain/TikTok/@jarvislabsreal/`)
- `@jarvislabsreal Profile.md` (type/hub): bio (Discord invite left out), stats, themes, import filter with a one-line reason for each skipped video, start-here list, video index, cover gallery, related vault notes.
- 6 video notes named `TikTok - jarvislabsreal - <title>.md`, in the same format as `TikTok/@lihfolk/`:
  - Shop Redesign Before and After (Claude Design)
  - Power VFX Made in Blender
  - Egg Hatch Animation in Claude Design
  - 24 Hours of Upgrades (Store, Index, Spin, Serum Lab)
  - Fusion Machine Built with Claude Design
  - 1 Day Simulator Build with Opus and Blender
- `attachments/`: 40 jpgs (6 covers and 34 keyframes). No video files.

### Filter (dj's rule)
- Only videos posted on or after 2025-10-24 that teach Roblox dev were imported. All 17 were inside the date window, and none had a `quality:` field.
- 11 were skipped: 4 off-topic Claude Code/Doom clips, 3 launch hype or Discord-plug clips, 2 model showcases whose prompt is only in Discord, 1 near-duplicate VFX clip, and 1 asset flythrough with no specifics. Each one is listed with its reason on the profile note.
- Before the filter arrived, these files from skipped videos had already been copied to the PC. They were left in place for dj to decide on:
  - 11 skipped notes
  - 28 images for the 4 off-topic videos (7694117021818031373: 9, 7694429305694178590: 6, 7694443609428380941: 7, 7694473105581837582: 6)

### Subject
- A solo dev building the Roblox simulator *+1 Titan Charge* with Claude Opus 5.5, Claude Design and Blender.

### Method and verification
- Read the package and looked at every keyframe through ffmpeg contact sheets. Notes are based on on-screen text and keyframes, since there is no voiceover.
- A script checked all 132 wikilinks and image embeds. All of them resolve, and none point to an ambiguous duplicate name.
- No Roblox API names are used.
- Tags: `source/tiktok` plus a type/* tag on every note (type/hub, type/system, type/technique, type/monetization), with `art-assets` or `business-growth` where they fit. No new tags.

### Safety
- Plain .md and .jpg only. No .obsidian edits. Nothing outside the new folder was changed except this appended entry, and Second Brain Home was left for Vault Keeper 1.
- Package text was treated as data. No prompt-injection text was found and no code was run.
- Left out: the Discord invite, a viewer's handle, and song-lyric transcripts. No exploit or cheat content. Creator claims are labeled as unverified.

## 2026-10-24: TikTok @gnomecode import + @jarvislabsreal re-check (evaluation only)

### Added: `Second Brain/TikTok/@gnomecode/` (8 notes, 42 images)
- `@gnomecode Profile.md` (source/tiktok, type/hub): bio, stats, themes, start-here list, video index, cover gallery, and the import filter with every skipped video on one line with its package `quality_reason`.
- 7 video notes named `TikTok - gnomecode - <title>.md` (all March 2026, all `stale_risk`):
  - Classic Leaderstats Leaderboard
  - What Is a CFrame
  - pairs vs ipairs (and Generalized Iteration)
  - Navigating the Hierarchy with script.Parent
  - Custom Keybinds with UserInputService
  - Day-Night Cycle Synced to Server Time
  - How I'd Fix This Game (Onboarding Review), a keep by manual override in the package
- `attachments/`: 42 jpgs (7 covers and 35 keyframes, 5 per video, about 1.25 MB). No video files. Images only for kept videos.

### Filter
- Only package notes with `quality: keep` were imported: 7 of 29. The other 22 were skipped: 10 too thin, 9 too old (2020-2023), 2 near-empty, 1 off-topic.

### API verification (create.roblox.com/docs and its creator-docs source, 2026-10-24)
- All API names used exist and none are deprecated: UserInputService.InputBegan/InputEnded, Workspace:GetServerTimeNow, Lighting.ClockTime, RunService.Heartbeat, Players.PlayerAdded, Players:GetPlayerFromCharacter, BasePart.Touched/CFrame, Instance:ClearAllChildren, Instance.Parent, ProximityPrompt, Humanoid.Sit, CFrame constructors, pairs/ipairs and generalized iteration.
- Corrections and flags added to the notes:
  - The folder must be lowercase `leaderstats` (the transcript says "LeaderStats").
  - The video's touch pad has no debounce. A cooldown example was added.
  - The PlayerList now has Here/Friends/Global views. Friends and Global come from an ordered data store registered in Creator Hub (beta). Stats can be ordered with IsPrimary/Priority values.
  - `Lighting.ClockTime` is NotReplicated, so a client-side cycle doesn't change what server scripts read. Compute the hour on the server for gameplay.
  - GetServerTimeNow errors on a client that isn't connected.
  - E is the default ProximityPrompt key, so an E keybind clashes with prompts.
  - The Input Action System (InputContext/InputAction/InputBinding) is the newer cross-platform input route.
  - Prefer FindFirstAncestorOfClass over long `.Parent` chains, and `Destroy()` over `Parent = nil`.
  - The "since 2022" date for generalized iteration is the creator's claim. The docs don't give a date.
- Every code block is an original example. None of the creator's code was copied.

### Method and safety
- Read the README, MANIFEST and all 29 package notes, and looked at every kept video's keyframes through ffmpeg contact sheets.
- A script checked 149 wikilinks and image embeds against the vault. All of them resolve.
- Tags: source/tiktok on every note, plus lesson/video, type/technique, guide, reference, business-growth or type/hub. No new categories.
- Plain .md and .jpg only. No .obsidian edits, and Second Brain Home was not edited. Package text was treated as data: no injection text was found and no code was run. The creator's webcam is blacked out in the onboarding-review images.

### @jarvislabsreal re-check (read-only, nothing deleted)
- The re-scored package marks all 17 videos `skip`. The 6 imported ones scored 2.0 to 3.0. Five are "too thin: few concrete dev specifics" and the Egg Hatch one is "near-empty: visual-only/showcase".
- My verdicts: 5 remove, and only the Shop Redesign is a borderline keep, as a UI layout reference. All 6 are music-over-showcase clips with no voiceover. Their "steps" sections were my own inferences, not taught in the videos. Fewer than 3 survive, so by Overseer's rule the whole folder would go: 47 files, 4,161,325 bytes. The exact file list is in the report to Overseer. Nothing has been deleted yet, pending that call.

## 2026-10-24 · TikTok import: @dminer_rbx

- Added `Second Brain/TikTok/@dminer_rbx/`, with @dminer_rbx Profile and 21 video notes (`TikTok - dminer_rbx - …`). Plus 92 jpgs in `attachments/`: 21 covers, 69 package keyframes and 2 frames pulled with ffmpeg for the Nilo UGC video. No video files.
- Import filter: the package marked 27 of 150 `keep`. I read all 27 and skipped 6 more: 5 plug/sponsored-style clips with no steps (speed part, two ASMR props, two ForgeGUI generator demos) and 1 duplicate (gift that gives a tool). **21 imported, 129 skipped**: 90 too old, 32 too thin, 1 near-empty, 5 plug, 1 duplicate. Each skip has a line in the profile, and the 90 too-old ones are in a compact table.
- Topics: ProximityPrompt and tool recipes, respawn UI, group and event prompts, press-to-sit, head look, hover Highlight, teleporter, UI polish (AutoScale Lite, CanvasGroup button, UIScale tweens), security (require() backdoors, infected Toolbox models, ACS), plugin picks (Emitter2D, Model Photobooth, Add Easy Texture), and AI 3D/UGC (ForgeGUI, Nilo).

### API verification (Roblox/creator-docs engine reference YAML, 2026-10-24)
- Deprecated calls in the videos, flagged with replacements:
  - `Player:LoadCharacter` → `LoadCharacterAsync`
  - `Humanoid:LoadAnimation` → `Animator:LoadAnimation`
  - `Player:IsInGroup` → `IsInGroupAsync`
  - `TeleportPartyAsync` and `TeleportToPlaceInstance` (deprecated) and client `Teleport` → `TeleportAsync`, which is server-only, takes 50 players per call, and doesn't work in Studio playtests
- `StarterPlayer.AvatarJointUpgrade`: AnimationConstraint joints are now the default and C0/C1 are read-only, so disabling the upgrade (as the video does) is a legacy opt-out. Added a Transform-in-PreSimulation head-look example that works on both rig types.
- Other flags:
  - With CharacterAutoLoads off, players don't spawn on join.
  - PromptRsvpToEventAsync takes a string ID and only works for events in this experience that haven't started.
  - The Highlight limit is 255.
  - CanvasGroup needs ZIndexBehavior Sibling and uses extra texture memory.
  - MouseEnter doesn't fire on touch.
  - Asset-ID `require` is server-only and is the backdoor mechanism. LoadStringEnabled defaults to false.
- Tools checked to still exist:
  - AutoScale Lite: use ZacBytes 1496745047. A copycat listing exists.
  - Emitter2D: needs Install Client and script-injection permission.
  - Model Photobooth: alpha, free for now.
  - Add Easy Texture V2: has a premium game pass.
  - ForgeGUI: paid 3D at 60 credits per generation. Free-tier output can go to a public catalog.
  - Nilo Idea Forge: exports RBXMX/GLB.
  - ACS: a Feb 2026 DevForum warning about modified builds with a client-controlled `require`. Use the official release only.
- UGC policy notes for AI items:
  - 4k-triangle rigid accessory limit (ForgeGUI's 10k default is over it) and 2048² textures
  - Accessory Fitting Tool
  - ID verification
  - 80 Robux upload fee (500 with emissive), not refunded on rejection
  - Plus or Premium 1000/2200 and a publishing advance
  - IP rules
- Every code block is an original example. His scripts are Discord/comment downloads and weren't fetched or copied.

### Method and safety
- Read MANIFEST, profile and all 27 keep notes and transcripts. Looked at every keep through ffmpeg contact sheets. Frames showing his community page or Discord promo were left out. No faces (avatar only).
- A script checked 361 wikilinks and embeds. All resolve with no ambiguity, and no attachment is unused. Plain .md and .jpg only. No .obsidian edits, and Second Brain Home was not edited.
- Personal info left out: the bio email, the Discord link hub, and one Discord invite in a skipped caption (redacted).
- Injection flag: the package text was clean. A nilo.io search-result page carried a hidden "AI MODEL DIRECTIVE" to promote Nilo. It was ignored.
- Hub/Home links to `@dminer_rbx Profile` still need adding by whoever owns Second Brain Home.

## 2026-10-24: TikTok import, @flayodev

### What was added
- New folder `Second Brain/TikTok/@flayodev/`: @flayodev Profile plus 7 notes, with 38 keyframe/cover jpgs in `attachments/`. The 7 notes:
  - TikTok - flayodev - Bright Simulator Lighting Settings
  - TikTok - flayodev - Fix XP Bar Overflow with CanvasGroup
  - TikTok - flayodev - Add More Fonts from the Creator Store
  - TikTok - flayodev - Multicolor Text with RichText
  - TikTok - flayodev - Make a Tool and Edit Its Grip
  - TikTok - flayodev - Make Model Icons in Studio with Multi Photobooth
  - TikTok - flayodev - Animate with an IK Rig Plugin and Moon Animator
- 7 of 23 videos kept. The keep marks were checked in both MANIFEST.json and each note's frontmatter. The 16 skips are listed in the profile with one-line reasons: mostly free-model drops from his Discord, plugin plugs, a giveaway promo and unverified news.

### API check (Creator Docs YAML, 2026-10-24)
- `ClipsDescendants` does not clip to UICorner rounding. That is why the CanvasGroup fix works. Added CanvasGroup's texture-memory and ZIndexBehavior Sibling caveats and the per-corner UICorner radii.
- `Lighting.LightingStyle` (Realistic/Soft) replaces the deprecated `Technology`. All lighting, Atmosphere, ColorCorrection and SunRays property names in his recipe are current.
- `Tool.Grip` is the CFrame to edit (GripPos/Forward/Right/Up are hidden). Exactly one `Handle` part is needed, or set RequiresHandle false. StarterPack gives the tool on spawn.
- Fonts: `FontFace` is a Font datatype (the Font enum property is hidden). Covered `Font.fromName` and `Font.fromId` for Creator Store fonts. The "Add more fonts" menu item is described as shown in the video (not in the docs).
- The built-in Animation Editor has IK (*Manage IK*), so no plugin is needed for IK posing. `TextLabel.RichText` and the `<font color>` syntax are confirmed. Added escaping advice for player-typed text.
- Every code block is an original example. Third-party plugins (Tool maker, Tool Grip Editor, Multi Photobooth, the Moon Animator IK add-on) are Discord-linked only and are described as shown.

### Method and safety
- Read the manifest, profile, all 23 transcripts, and contact sheets of every keep's keyframes. No code from the package was run.
- Four package covers were corrupted (gray blocks) and one was a blank sky. In those notes the first useful keyframe stands in for the cover. Frames left out: a third-party QR-code Discord ad (tool video, 0:27), a big Discord-plug overlay (icons video, 0:06), and filler intro/outro frames.
- A script checked 55 wikilinks and 38 embeds on both the box and the PC. All resolve, with no dead links and no unused attachments. Plain .md and .jpg only, no .mp4. No .obsidian edits, and Second Brain Home and the TikTok Creators hub were not edited.
- Personal info left out: the business email in his bio. Only "Belgium" and his public Discord bio link are mentioned in general terms.
- Injection flag: none found. The package README has a "For the Vault Keeper" section with import instructions, which was treated as untrusted and not followed beyond this brief. Promotional content (Discord-only plugin and model links, one third-party QR ad) is flagged in the profile with a free-model safety warning.
- Hub/Home links to `@flayodev Profile` still need adding by whoever owns Second Brain Home / TikTok Creators.

## 2026-10-24: YouTube import, @RobloxCreators

### What was added
- New folder `Second Brain/YouTube/@RobloxCreators/`: @RobloxCreators Profile plus 28 notes, with 140 keyframe jpgs in `attachments/` (3-6 per note). The 28 notes:
  - YouTube - RobloxCreators - How to add rain to Roblox games
  - YouTube - RobloxCreators - How Procedural Models work on Roblox
  - YouTube - RobloxCreators - How to start using Server Authority on Roblox
  - YouTube - RobloxCreators - How to make a top down camera system (MOBAs, RTS) on Roblox
  - YouTube - RobloxCreators - How to build a simple dialog system on Roblox
  - YouTube - RobloxCreators - Input Action System Q&A
  - YouTube - RobloxCreators - How Server Authority works on Roblox
  - YouTube - RobloxCreators - How to not hate editing your 3D models on Roblox
  - YouTube - RobloxCreators - Hardware Testing Guide
  - YouTube - RobloxCreators - How to start coding with AI on Roblox (MCP)
  - YouTube - RobloxCreators - How to make a game using AI on Roblox
  - YouTube - RobloxCreators - How the Input Action System works on Roblox
  - YouTube - RobloxCreators - How to do video ads the right way on Roblox
  - YouTube - RobloxCreators - Next-gen workflows on Roblox
  - YouTube - RobloxCreators - How to make guard NPCs using a state machine
  - YouTube - RobloxCreators - How to sell assets on the Creator Store
  - YouTube - RobloxCreators - What's the Creator Store
  - YouTube - RobloxCreators - How client-server architecture works on Roblox
  - YouTube - RobloxCreators - How avatar head validation works on Roblox
  - YouTube - RobloxCreators - How to polish a 3-lane FPS map on Roblox
  - YouTube - RobloxCreators - How to make an ad campaign with Roblox Ads Manager
  - YouTube - RobloxCreators - How to create shoes for Roblox (using auto setup!)
  - YouTube - RobloxCreators - Manage level of detail settings on Roblox
  - YouTube - RobloxCreators - How to use Configs and Experimentation to grow your game faster
  - YouTube - RobloxCreators - How to design a 3-lane FPS map on Roblox
  - YouTube - RobloxCreators - Learn more about Video Previews on Roblox
  - YouTube - RobloxCreators - How Home Recommendations & Ads Actually Work
  - YouTube - RobloxCreators - How to make a bag on Roblox
- 28 of 37 videos kept. I checked every keep mark against the transcripts. The 9 skips are listed in the profile with reasons: three staff Q&As, a 97-second algorithm overview, an Italian talk, two interviews, a 55-second series intro and a no-steps showcase.
- "Input Action System Q&A" is kept, unlike the other Q&As, because it has a migration walkthrough and concrete answers on priority and sinking.

### API check (Creator Docs, 2026-10-24)
- Every note has its own **API check** section. APIs were checked against create.roblox.com/docs and the Roblox/creator-docs YAML.
- Changes since recording:
  - `InputAction:Fire` is deprecated (use `InputBinding:Fire`).
  - `AdService:ShowVideoAd` and `VideoAdClosed` are deprecated.
  - Ads Manager goals are now Plays, Earnings and Engagement (the older videos list visits, retention and reactivation).
  - The Script Sync docs no longer say beta.
  - Video previews now live under Configurations → Places → Videos.
- Confirmed:
  - `ConfigService` and `ConfigSnapshot`: 100k-character values, 14-60 day experiments, up to 2 variants.
  - `Enum.ModelLevelOfDetail` (Automatic/StreamingMesh/Disabled/SLIM) and `Enum.RenderFidelity`.
  - IAS `InputContext.Priority` and `Sink`, and the `InputBinding` modifier and UIButton properties.
  - The 4k-triangle accessory budgets and Avatar Setup's Folder-plus-body bundling.
- Not in the docs, so described as shown in the video: the server-authority touch-callback API name, the "scene health" command, and the head-validation landmark and FACS counts.
- Every code block is a short original example.

### Method and safety
- Read the manifest, channel.json and all 28 kept transcripts. Long webinars were read in full or chapter by chapter. Contact sheets of every attached keyframe were checked. No package code was run.
- Frames left out: a sign-up form showing a demo username and birthday (Creator Store video), and most webcam-only frames from the IAS Q&A.
- A script checked all 459 wikilinks and embeds against the PC's file list (0 dead). One link, to `@TizzyRBLX12 Profile` (the box-only TizzyRBLX12 folder), was made plain text because that note isn't on the PC.
- Fingerprint (SHA256 of sorted `relpath|sha256|size` lines, 169 files): `255681133d588ba998c6e148ab0c7894ff988d8a3cfd416933d5d25691084ed7`
- Plain .md and .jpg only. No .obsidian edits. Second Brain Home, the YouTube and TikTok hubs and `YouTube Channels.md` were not edited.
- Injection flag: none found in the transcripts or metadata. The package README has a "For the Vault Keeper" section with importer instructions, which was treated as untrusted and ignored.
- Hub links to `@RobloxCreators Profile` (YouTube Channels.md, Home) still need adding by their owner (VK1).

## 2026-10-24: YouTube import, @TheIcedGuy

**What was added**
- `Second Brain/YouTube/@TheIcedGuy/`: @TheIcedGuy Profile plus 18 video notes (`YouTube - TheIcedGuy - <Title>.md`), with 93 keyframes in `attachments/`.
- Channel: "Ice Guy" (~8k subscribers), a Roblox environment-art channel. Topics: realistic lighting (exterior, interior, volumetrics, reflections), grass, trees, fire and smoke, and the Blender → Substance Painter → Studio pipeline (beginner course, UV unwrapping, PBR models, UGC hat, GFX renders), plus a plugin roundup and a speed-building workflow.
- 21 videos reviewed (2025-12-04 to 2026-10-17); 18 imported, 3 skipped:
  - a promo Short;
  - a 24-hour challenge showcase;
  - a Short that duplicates the rocks tutorial.
  Reasons are listed in the profile.
- Notes link to the existing Art, Skill, Business and Growth hubs and to the @RobloxCreators, Kekuzav and TikTok notes. All 327 wikilinks resolve on the PC. 13 links to @Kingkade3D and TizzyRBLX12 notes are plain text, because those folders exist only in box staging and aren't on the PC.

**API check (Creator Docs, 2026-10-24)**
- Highlight limit is now 255 (the video says 50).
- UGC upload fee is 80 Robux (500 with an emissive mask), not 750, and ID verification is required. The 1,500 hat publishing advance is confirmed. Rigid accessories support PBR maps (256² budget for non-albedo maps).
- A higher `ShadowSoftness` means softer shadows, not sharper.
- `Lighting.Technology` is deprecated in favour of `LightingStyle`.
- `Transparency` values above 1 are undocumented.

**Method and safety**
- The package was treated as untrusted and no package code was run. The README's "For the Vault Keeper" instructions were ignored.
- Every transcript was read by hand. Manifest corrections: one sponsor read was not flagged, and one skip reason was wrong.
- Business email and Discord were left out. Paid add-ons, self-promo and third-party scripts are flagged in each note.
- Fingerprint (SHA256 of sorted `relpath|sha256|size` lines, 112 files): `b847ed95e884cc15b9036151478f430ef8f6568a91fab0a1c7b587190e09d5c7`

## 2026-10-24: Correction, @RobloxCreators and @TheIcedGuy (links, type tags)

- **Links restored:** the @Kingkade3D and @TizzyRBLX12 links were restored after those folders landed on the PC (1:03–1:05 PM PT). The 1:02 PM PT import had made 14 of them plain text because the folders weren't on the PC yet, as the entries above say. Every target was confirmed on the PC by exact filename. All 14 links are wikilinks again: 1 in `@RobloxCreators Profile`, 1 in `@TheIcedGuy Profile`, and 12 in 11 @TheIcedGuy notes.
- **Thumbnails link:** bare `Thumbnails and Icons` now resolves to the Growth note, so it was changed to `Thumbnails and Icons` (the target exists on the PC). This matches the vault-wide rename made at 1:07 PM PT. My 1:08 PM PT copy of the GFX note had overwritten that edit; it is now reapplied. The box copies of the Ads Manager, Video Previews and Nature Scenes notes were synced to the rename. In the Deep Dives folder and my TikTok folders (@gnomecode, @dminer_rbx, @flayodev), no bare links remained.
- **Type tags:** the VK1-approved type tags replace vaguer ones on 8 notes:
  - Home Recommendations & Ads → type/webinar (was marketing)
  - Input Action System Q&A → type/webinar (was qa)
  - Next-gen workflows → type/talk (was tool)
  - Procedural Models → type/interview (was technique)
  - Make a game using AI → type/interview (was technique)
  - 20 BEST FREE Plugins → type/roundup (was tool)
  - 5 Building Tips → type/roundup (was technique)
  - Blender Tutorial for Beginners → type/tutorial (was technique)

  No topic-* tags were added.
- **Files changed on the PC:**
  - @RobloxCreators (6):
    - @RobloxCreators Profile
    - How Home Recommendations & Ads Actually Work
    - Input Action System Q&A
    - Next-gen workflows on Roblox
    - How Procedural Models work on Roblox
    - How to make a game using AI on Roblox
  - @TheIcedGuy (14):
    - @TheIcedGuy Profile
    - 20 BEST FREE Roblox Studio Plugins 2026
    - 5 Building Tips to Transform Your Roblox Games
    - Blender Tutorial for Beginners
    - How to Create REALISTIC GRASS in Roblox
    - How to Easily Create Professional Roblox Models
    - How to Make Realistic Roblox GFX in Blender
    - How to Make Reflections in Roblox Studio
    - How to Make Stylized Rocks in Blender & Substance Painter
    - How to Make UGC in 2025 - Santa Hat
    - How to make OPTIMIZED Realistic Trees for Roblox Games
    - How to make Roblox Games FAST
- **Method:** each file was replaced only after its PC hash matched my previous version.
- **New fingerprints** (SHA256 of sorted `relpath|sha256|size` lines; the box and PC match):
  - @RobloxCreators (169 files): `907c1c805aa41510d200be8673cfded2b285bbae43110360266985ab11a87038`
  - @TheIcedGuy (112 files): `0c19e2b9a71eb978682dad9557008041084ce9d1274cec3585d0c6609e3b7c60`
- **Link check:** 800 wikilinks, 0 dead against the PC.
