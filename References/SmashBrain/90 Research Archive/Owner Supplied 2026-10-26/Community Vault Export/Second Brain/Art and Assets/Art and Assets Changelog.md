> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, art-assets, meta, changelog]
created: 2026-10-23
---
# Art and Assets Changelog

Back to [[Art and Assets Home]]

## 2026-10-23 (Oct 23, 2026): first pass
**Created (all new, no existing notes changed):**
- Art and Assets Home
- Art - Blender to Roblox Export Workflow
- Art - UV Unwrapping and PBR Texturing
- Art - Rigging and Animation for Roblox
- Art - VFX and Particle Recipes
- Art - UI and GUI Design
- Art - Icons Thumbnails and Logos
- Art - Color Theory for Games
- Art - Map Environment and Interior Design
- Art - Lighting and Post-Processing
- Art - Asset Optimization
- Art and Assets Changelog

**How it was checked:** docs pages were read as raw Markdown from the official Roblox creator-docs repo (the source of create.roblox.com/docs; the URLs in each note point to the live pages) and from docs.blender.org (Blender 5.2 LTS manual). Nothing was installed or run. YouTube was skipped this pass.

**Sources used (create.roblox.com/docs/...):** art/modeling/specifications, art/modeling/export-requirements, art/blender, art/modeling/texture-specifications, art/modeling/surface-appearance, art/modeling/rigging, art/modeling/rig-a-simple-mesh, parts/meshes, animation/editor, animation/using, effects/particle-emitters, effects/beams, effects/trails, ui/on-screen-containers, ui/position-and-size, ui/size-modifiers, ui/list-flex-layouts, production/game-design/ui-ux-design, production/publishing/experience-icons, production/publishing/thumbnails, environment/lighting, environment/atmosphere, environment/post-processing-effects, effects/light-sources, performance-optimization/improve, tutorials/curriculums/environmental-art/greybox-your-environment, tutorials/curriculums/environmental-art/assemble-an-asset-library, plus API reference pages for Lighting, Technology, ParticleEmitter, UIAspectRatioConstraint, MeshPart, PointLight, ColorCorrectionEffect.
**Blender:** docs.blender.org/manual/en/latest/files/import_export/fbx_legacy.html, .../files/import_export/fbx.html, .../modeling/meshes/editing/uv.html, .../scene_layout/scene/properties.html

**Open questions found while checking:**
- The Texture specifications page gives both a 4096² limit and a 1024² limit. The notes say to keep PBR maps at 1024² or less.
- `Lighting.Technology` (including Future) is deprecated in favor of `LightingStyle` + `PrioritizeLightingQuality`.
- FBX axis: Roblox says Z Forward / Y Up, while the Blender manual's example for Y-up apps is -Z Forward / Y Up. Test on a cube.
- The Blender 5.2 manual puts the FBX export options on the "FBX (Legacy)" page. "FBX Unit Scale" is only described in the Roblox docs.
- No official logo size rules were found. Color theory rules of thumb (60-30-10, harmonies) are common practice, not Roblox rules.

**Safety:** no prompt-injection text found in any fetched page. No exploit content. Plain Markdown only. No HTML, scripts, plugins or .obsidian changes.

## 2026-10-24 - TikTok import: @cuhfilme

Imported the @cuhfilme TikTok package into `Second Brain/TikTok/@cuhfilme/`, using the same layout as @lihfolk Profile: one profile note, one note per video, and images in `attachments/`.

- **Profile:** @cuhfilme Profile (tags: source/tiktok, type/channel-analysis)
- **Videos (7, tags: source/tiktok, lesson/video):**
  - TikTok - cuhfilme - Claude Imports Assets On Its Own (Open Cloud API Key) (art-assets)
  - TikTok - cuhfilme - Train Claude to Make Good UI (art-assets)
  - TikTok - cuhfilme - Set Up an Obsidian Vault for Claude (art-assets)
  - TikTok - cuhfilme - Link Claude Code to Roblox Studio (MCP)
  - TikTok - cuhfilme - Claude Opus Makes a Whole Game in One Prompt (removed later the same day; see the quality-filter entry below)
  - TikTok - cuhfilme - Connect Claude to Blender and Make Good Models (art-assets)
  - TikTok - cuhfilme - How to Make a Roblox Game in One Prompt (Setup) (art-assets)
- **Images:** 42 jpg (7 covers at 540px, plus 35 keyframes: 5 per video, resized to 640px). No video files.
- **Skipped:** keyframes showing a Roblox friends list or the creator's account name in an app; package logs, info.json, transcript JSON and the mp4 files.
- **Safety:** no prompt-injection text was found in the package (captions, transcripts, descriptions, keyframes). No exploit content. Nothing was run. Warnings were added for Open Cloud API keys, letting an AI drive Blender, and an unvetted Codex-sharing plugin.

## 2026-10-24 - Home link for @cuhfilme

- Added one line to Second Brain Home under "TikTok sources", right after the @lihfolk Profile line, linking @cuhfilme Profile. No other Home lines were changed.

## 2026-10-24 - Quality filter (dj's rule) applied to @cuhfilme

Rule: keep a video only if it was posted on or after 2025-10-24 and teaches concrete Roblox dev steps, code, tools, settings or a workflow.

- **Removed:** "Claude Opus Makes a Whole Game in One Prompt" (2026-10-03), a showcase with no steps. The note and its 6 images were deleted. It is now listed under "Skipped videos" in @cuhfilme Profile, and links to it were removed from the profile, TikTok - cuhfilme - Train Claude to Make Good UI and TikTok - cuhfilme - How to Make a Roblox Game in One Prompt (Setup).
- **Kept (6):** the API key, UI, Obsidian vault, Studio MCP, Blender and one-prompt setup videos.
- **Now:** 7 notes (profile plus 6 videos) and 36 jpg. The Home line now says 6 TikToks.

## 2026-10-24 - TikTok import: @ash.robloxdev

Imported the @ash.robloxdev TikTok package into `Second Brain/TikTok/@ash.robloxdev/` with the same layout as @cuhfilme, and applied dj's quality rule.

- **Profile:** @ash.robloxdev Profile (tags: source/tiktok, type/channel-analysis). It lists the 19 skipped videos, one line each.
- **Videos (3 of 22, tags: source/tiktok, lesson/video):**
  - TikTok - ash.robloxdev - How to Download and Connect ForgeGUI (Part 1)
  - TikTok - ash.robloxdev - How to Install ForgeGUI in Studio (Part 2)
  - TikTok - ash.robloxdev - Draw a Monster and Turn It Into a 3D Asset (art-assets)
- **Images:** 16 jpg (3 covers at 540px, plus 13 keyframes resized to 640px). No video files or JSON.
- **Skipped:** 19 videos: ForgeGUI promo skits with no real steps, RoSandbox promos, and Pet Simulator 99 clips. Keyframes showing viewers' comment usernames or a phone notification were left out, and one cover had a comment box blurred.
- **Flags:** almost every post is tagged #forgeguipartner (paid partner content), and ForgeGUI is an unvetted third-party plugin, so each note carries a warning. "HACK777" in one skipped video is a Pet Simulator 99 redeem code, not exploit content. No prompt-injection text was found. Nothing was run.
- Linked from Second Brain Home (one new line after the @cuhfilme line).

## 2026-10-24 - @machv10: 4 more video notes (staged on the box, not yet on the PC)

Added notes to Vault Keeper 4's `Second Brain/TikTok/@machv10/` folder, using its layout and the [creator] placeholder. Reviewed 10 candidates (2026-07-09 to 2026-08-12) under dj's quality rule. The package marked all 10 `quality: keep`, but I judged each one myself.

- **Added (4, tags: source/tiktok, lesson/video, plus business-growth or art-assets where marked):**
  - TikTok - machv10 - Leaking the Front Page Method (Analytics Metrics) (business-growth)
  - TikTok - machv10 - The Secret to Making Roblox Hits (Session Time, D1, Qualified Play-Through) (business-growth)
  - TikTok - machv10 - Where to Find 3D Designers for Your Roblox Game (business-growth, art-assets)
  - TikTok - machv10 - Why AI Devs Fail
- **Images:** 24 jpg (4 covers plus 20 keyframes at 640px; 5 per video). On two videos, the commenter's name in the reply bubble is blurred on every image, and commenter handles in captions are replaced with @[commenter].
- **Skipped (6):** motivation, hype and story clips, plus one repeat of metrics already covered. They are appended to the Skipped list in @machv10 Profile, along with one line noting the added notes. Nothing else in the profile was changed.
- **Safety:** no prompt-injection text was found in the 10 package notes. Nothing was run. Revenue claims are not verified.
- **Pending:** these must be pushed to the PC; see `.vk3-pending-sync.txt` at the vault root.

- 2026-10-24: Removed the @ash.robloxdev import (3 notes + profile, 16 images) at dj's request; all three kept videos depended on the paid ForgeGUI plugin.

## 2026-10-24 - TikTok import: @uglyydev

Imported the @uglyydev TikTok package into `Second Brain/TikTok/@uglyydev/` using the @machv10 / @cuhfilme layout, and applied dj's quality rule after reading every keep video's transcript and keyframes myself.

- **Profile:** @uglyydev Profile (tags: source/tiktok, type/channel-analysis). It lists the 12 skipped videos, one line each.
- **Videos (5 of 17, tags: source/tiktok, lesson/video, art-assets):**
  - TikTok - uglyydev - Icon Shake Effect with TweenService
  - TikTok - uglyydev - Shine Light Effect on UI Frames (UIGradient)
  - TikTok - uglyydev - Finding and Making 3D Icons for UI (Photopea and Asset Manager)
  - TikTok - uglyydev - Overhead Titles with BillboardGui
  - TikTok - uglyydev - Stud Textures on UI Frames (Tiled ImageLabel)
- **Images:** 29 jpg (5 covers at 540px plus 24 keyframes at 576px, never upscaled past 640). No video files or JSON.
- **Skipped (12):** two plugin listicles, an AutoScale plugin plug, a death-screen "download my .rbxm" video, a cut-off open/close tutorial, and seven showcase/promo clips with no steps.
- **Doc checks (create.roblox.com engine reference):** the shake script's global `wait()` is deprecated, so use `task.wait()`. The titles script only handles the first character and loses the title after respawn (use CharacterAdded). BillboardGui `Size` scale = studs, offset = pixels. UIGradient Transparency envelopes are ignored. GuiObject.Rotation doesn't work with ClipsDescendants. ImageLabel TileSize only applies with ScaleType Tile.
- **Privacy and safety:** a real person's face on one cover was blurred. Frames showing Discord member handles, the creator's Roblox username, or browser history were left out. Discord/Linktree templates and scripts were not followed or run. No prompt-injection text was found.
- Linked from Second Brain Home (one new line at the end of "TikTok sources"). The TikTok Creators hub is left to Vault Keeper 1.

## 2026-10-24
- Added 80 keyframes (640px jpg, 4 per video) for the @TizzyRBLX12 YouTube notes in Second Brain/YouTube/@TizzyRBLX12/attachments/. See @TizzyRBLX12 Profile.

## 2026-10-24 (Oct 24, 2026): YouTube batch 2
**Created (all new, no existing notes changed):**
- @DatBoiEle Profile + 7 video notes in Second Brain/YouTube/@DatBoiEle/ (29 keyframes, 640px jpg): stylized textures and materials, Blender foliage and trees, Substance Painter, flipbook and Beam VFX, scrolling-texture "shaders", Moon Animator cinematics. 8 uploads skipped (Short, challenges, devlogs, off-topic, and a sponsored CGTrader "maps" video).
- @NiskyRoblox Profile + 6 video notes in Second Brain/YouTube/@NiskyRoblox/ (28 keyframes, 640px jpg): Moon Animator 2, Blender animation for R6 rigs, Eclipse Animator. 4 challenge/showcase uploads skipped. The advanced Blender guide links to the existing Video - Nisky Roblox Animation in Blender (Advanced 2026) instead of repeating it.

**How it was checked:** every kept transcript was read; facts were checked against create.roblox.com/docs (SurfaceAppearance and AlphaMode, texture size limits, ParticleEmitter flipbooks, Texture offsets, MaterialVariant, Lighting incl. Technology deprecated for LightingStyle/PrioritizeLightingQuality, Camera.FieldOfView, Animation Editor, FBX animation import, AnimationPriority, IK) and docs.blender.org / Blender release notes (F-Curve modifiers, Stepped Interpolation, Pose Library, Auto Smooth removed in 4.1, Sapling Tree Gen as an extension in 4.2+). Moon Animator 2, Eclipse Animator and all creator-linked add-ons, plugins and executables are third-party and were not installed or run.
