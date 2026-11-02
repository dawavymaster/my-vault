> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: tool
game: all
tags: [tool, reference, game/ufo-for-eggs, game/egg-vs-egg, game/stack-for-eggs, game/touchdown-valley, game/anime-awakening, game/build-a-nest, game/catch-a-crab, game/roll-a-lumberjack]
updated: 2026-10-21
status: active
sources:
  - ".tools/*.ps1, *.py, *.luau headers (read 2026-10-21)"
  - ".tools/hooks, .tools/_mapcheck, .tools/obsidian_theme, .tools/bin"
  - ".tools/<Game>/local/* (check.ps1, run_tests.luau, Lune suites)"
  - "skills: studio-agent-coordination, ufo-for-eggs-dev/references/workflow.md, roblox-map-checker, roblox-ui-checker, roblox-3d-pipeline, swoozy-game-template"
  - "Claude Technical Notes, Claude Toolbox and Future Games"
---
# Tools and Scripts

Every script and helper Claude uses to build Swoozy Games' Roblox games, grouped by job. One row per tool: what it does, how to run it, what goes in and out, and which game it serves. Hub: [[Swoozy HQ]] · Process: [[Agent Team and Loop Workflow]] · Words: [[Swoozy Glossary]] · Skills: [[Skills Index]].

> [!danger] Safety rules that apply to every tool here
> - **Never publish** without the owner's word. `SaveStudio.ps1 -Publish` and any publish call are blocked by the `no_publish.py` hook. To publish only after the owner says so: create `.tools/hooks/allow_publish`, publish, then delete it (Claude Technical Notes, 2026-10-10).
> - **One Studio seat at a time**: take `studio.lock` (atomic create, stale after 10 min) before any install, build or play session. See [[Agent Team and Loop Workflow#4. studio.lock protocol]].
> - **Keys** are read only inside the scripts (files outside the vault or user env vars). Never print, echo, commit or paste them into notes. This note lists *where* config lives, never its values.
> - **Never run downloaded files**; scan every plugin, model or installer for code injection first (Design Rules).
> - Builders and installers run in **Edit mode** only. Installs during Play fail silently (`ufo-for-eggs-dev` pitfalls).

> [!info] Paths used below
> - `.tools` = `C:\Users\<user>\Notes\Roblox\.tools` (code lives here; each game has its own folder and local git repo, e.g. `.tools\UFOForEggs`).
> - Lune / selene / StyLua binaries: `C:\Users\<user>\tools\bin\` (Lune 0.10.5, selene 0.32.0, StyLua 2.6.0, per Claude Technical Notes).
> - "paste into `execute_luau`" = Studio MCP tool, Edit datamodel unless stated.

## Map of the toolbox

```mermaid
flowchart LR
  subgraph Files["Files on disk (.tools)"]
    A["Edit .luau"] --> B["local/check.ps1<br/>Lune + selene + luau-lsp"]
  end
  B -->|"CHECK PASS"| C["python -m http.server 8766<br/>(serve .tools)"]
  C --> D["Install.luau in Studio Edit"]
  D --> E["Play + selftest<br/>(UfoTest / test hook)"]
  E --> F["Checkers<br/>map_scan / overlap_scan / ui_scan"]
  F --> G["SaveStudio.ps1 (Ctrl+S)"]
  G -.->|"owner's word only"| H["Publish (hook-guarded)"]
  O["OpenStudio.ps1"] --> D
  W["StudioWatch.ps1"] -.-> O
```

---

## 1. Studio control (open, park, save, capture, install)

| Tool | Type | What it does | How to run | In / out | Game | Caveats |
|---|---|---|---|---|---|---|
| `OpenStudio.ps1` | PowerShell | Opens a Roblox place in Studio Edit mode with the official `roblox-studio:` protocol, with no owner clicks. Skips if a window with that title word is already open. Starts `StudioWatch.ps1` if it isn't running. | `powershell -ExecutionPolicy Bypass -File .tools\OpenStudio.ps1 -PlaceId <id> -UniverseId <id> -TitleWord "<title word>" [-Minimize]` | In: place/universe id, title word. Out: Studio window (parked at -20000,-20000 with `-Minimize`). | all | Studio must already be signed in. The studio id changes after every restart: call `list_roblox_studios` again (~1 min later). |
| `StudioOffscreen.ps1` | PowerShell | Keeps Studio rendering without showing it: un-minimizes without focus and parks it off-screen, or minimizes with `-Minimize`. Leaves it alone if the owner has it on screen. | `powershell -ExecutionPolicy Bypass -File .tools\StudioOffscreen.ps1 [-TitleWord "<word>"] [-Minimize]` | Out: "minimized", "owner has it on screen - left alone", or parked. | all | Fix for black screenshots (a minimized Studio renders black 3D). **UFO for Eggs exception:** owner wants Studio ON SCREEN since 2026-10-17, so don't park it there (`AGENT_BRIEF.md`, HANDOFF 2026-10-21). |
| `StudioWatch.ps1` | PowerShell (daemon) | Runs forever, checks twice a second. If a parked Studio window becomes the foreground window, the owner clicked it, so it is brought on screen maximized. Ignores focus while `studio_save.flag` is fresh (< 15 s). | `powershell -ExecutionPolicy Bypass -WindowStyle Hidden -File .tools\StudioWatch.ps1` (OpenStudio starts it) | In: none. Out: moves windows. | all | Owner quote in header: "i wanna see the project if i click to open it but it shouldnt open randomly". |
| `SaveStudio.ps1` | PowerShell | Saves (Ctrl+S = Save to Roblox, a new version, not live) or publishes (Alt+P) by sending low-level keys to the Studio window, then gives focus back to the owner's previous window. Writes `studio_save.flag` so StudioWatch ignores it. | `powershell -ExecutionPolicy Bypass -File .tools\SaveStudio.ps1 "<Studio title>"` · publish: add `-Publish` **owner's word only** | In: window title word. Out: "save sent: …" / "publish sent: …". | all | Stop Play first. A minimized window ignores keys (2026-10-05: 3 publishes did nothing), so the script restores it off-screen first. Verify on Creator Hub > Version History. `SendKeys` did not work (2026-10-02). |
| `local\pwcap.ps1` / `pwcap_png.ps1` | PowerShell | Screenshot of the Studio window with `PrintWindow (PW_RENDERFULLCONTENT)`: works while Studio is covered. | `powershell -ExecutionPolicy Bypass -File .tools\UFOForEggs\local\pwcap.ps1 -Out "<full path>.jpg"` | Out: JPG / PNG of the window titled "Ufo For Eggs". | UFO for Eggs | Window title is hard-coded. Shots go to `UFO for Eggs\Screenshots\` (HANDOFF 2026-10-21). |
| `local\sheet.ps1` | PowerShell | Builds a 6-column contact sheet from numbered `Screenshots\Chase_###.png` frames. | `powershell -File .tools\UFOForEggs\local\sheet.ps1 -From <n> -To <n> -Out <file>` | In: frame range. Out: one image. | UFO for Eggs | Path pattern hard-coded to `Chase_*.png`. |
| `Install.luau` (per game) | Luau installer | Copies every game file into Studio over `http://127.0.0.1:8766`. Compile-checks all files first, so one bad file means nothing is installed. Turns `HttpEnabled` on only during the fetch. `WORLD = true` also rebuilds the map. | Serve `.tools` (row below), take the lock, stop Play, paste `Install.luau` into `execute_luau` (Edit) | Out: `name size` per file. | UFO for Eggs, Stack For Eggs, Egg VS Egg, template games | Edit mode only. Confirm `HttpEnabled == false` afterwards. UFO: 66 files at last count (HANDOFF 2026-10-21). See [[Swoozy Template Architecture]]. |
| Local file server | command | Serves `.tools` to Studio for installs and `loadstring` builders. | `python -m http.server 8766 --bind 127.0.0.1` (cwd `.tools`, background) | Out: HTTP on 127.0.0.1:8766. | all | If curl is not 200, restart it (studio-agent-coordination). It stops after ~2 h when run with a timeout (Build a Nest playbook). |
| `scripts\studio_lock.py` | Python (skill) | Atomic acquire / release of a shared Studio lock file; > 10 min old = stale. | `python <skill>\scripts\studio_lock.py acquire "<.tools\Game\studio.lock>" <your-name>` (exit 1 = busy) · `release` | In: lock path, name. | all | Ships with `roblox-map-checker` and `roblox-ui-checker`. |
| `studio.lock` / `studio.next` | lock files | Who holds Studio (`<seat> <ISO time>`) and who goes next. | Created by the holder; see [[Agent Team and Loop Workflow#4. studio.lock protocol]] | — | per game folder | Never overwrite a fresh lock; always delete yours, even after a failure. |

> [!warning] Studio window: two rules, by game and date
> The general rule (skills, 2026-10-09/10) is **Studio never on the owner's monitor**: open with `-Minimize`, park with `StudioOffscreen.ps1`. For **UFO for Eggs** the owner reversed this on 2026-10-17: Studio stays **on screen**, never minimized or parked (DECISIONS 2026-10-17, `AGENT_BRIEF.md`). Check the game's brief before running the park scripts.

## 2. Claude Code hooks (automatic guards)

| Tool | Type | What it does | How it runs | In / out | Game | Caveats |
|---|---|---|---|---|---|---|
| `hooks\no_publish.py` | PreToolUse hook | Refuses publish-like calls: Open Cloud place-version publish, Studio MCP `SavePlaceAsync` / `PublishToRoblox` / `PublishPlace`, and an Alt+P key press through the MCP. | Automatic (vault `.claude/settings.json`) | Out: exit 2 + "BLOCKED: … needs the owner's word". | all | Bypass only by creating `.tools\hooks\allow_publish` after the owner says publish; delete it right after. |
| `hooks\post_luau.py` | PostToolUse hook | After an Edit/Write of any `.tools\<Game>\*.luau`, runs that game's `local\check.ps1 fast` (110 s timeout). | Automatic | Out: exit 2 + last 25 lines on FAIL. | games with `local\check.ps1` | Another agent may be mid-edit: re-run check.ps1 before blaming your change. |

## 3. Map, model and UI checkers (read-only)

> [!tip] Run order after a map change
> `map_scan.luau` → `overlap_scan.luau` → screenshot from the player's view. After a HUD change, `ui_scan.luau` on every device. All of them **report only**; none edit the place.

| Tool | Type | What it does | How to run | In / out | Game | Caveats |
|---|---|---|---|---|---|---|
| `_mapcheck\map_scan.luau` (= skill `roblox-map-checker\scripts\map_scan.luau`) | Luau, Edit | Raycast grid → standable spots → walk / jump edges from the game's real WalkSpeed, jump and gravity → flood fill from spawn. Finds pits, unreachable or forbidden high ground, floating groups, uneven rings, blocked sight lines. | Set `CFG` (root, forbid, allowFloat, targets), paste into `execute_luau` | Out: ranked markdown (HIGH / MED / LOW) + numbers used. | all | Uses StarterPlayer speed: put the game's real numbers in if scripts change them (UFO uses 22, not 16). Raise `step` to 3 on huge maps. |
| `_mapcheck\overlap_scan.luau` | Luau, Edit | Three passes: CLIP (props in walls/hills), ZFIGHT (coplanar same-direction faces > 0.3 studs², different look), BURIED (part fully inside another). Merged from MapAudit + ZFightScan. | Paste into `execute_luau` | Out: `sev | check | where | detail` rows. | all | Known false hits: rocks in see-through water, hills built into each other on purpose. |
| `MapAudit.luau` | Luau, Edit | Original audit (2026-10-01): props cutting into walls/hills + z-fighting block faces. Header lists the fixes used (move prop sideways; grow smaller part 0.04). | Paste into `execute_luau` | Out: report. | +1 Anime Awakening (origin), any | Superseded by `overlap_scan.luau`; still referenced by `roblox-world-builder`. |
| `ZFightScan.luau` | Luau, Edit | Z-fighting scan for `Workspace.World`: axis-aligned faces in one plane, same direction, overlap > 0.3 studs², different colour or material. | Paste into `execute_luau` | Out: report. | Build a Nest (2026-10-04) | Needs `workspace.World`. |
| `ui_scan.luau` + `ui_report.py` (skill `roblox-ui-checker`) | Luau (Client) + Python | Measures every visible GUI object per device (tap < 44 px, under the top bar, thumbstick zone, off-screen, overlaps, almost-centred, small or cut text, pops not anchored 0.5) and merges the device outputs into one ranked report. | Edit: `StudioDeviceSimulatorService:SetDeviceAsync("iphone_14")`, Play, paste `ui_scan.luau` on the Client, poll the `UICheck` attribute; then `python ui_report.py` | In: per-device text files. Out: ranked markdown. | all | One play session per device (presets change in Edit only). `python ui_report.py` alone = self-test. |
| `local\float_scan.luau` | Luau, Edit | Rays down from 5 points under each visible part in `Workspace.World`; flags parts not supported by something outside their own model. | Paste into `execute_luau` | Out: count + one line per floating part. | UFO for Eggs | Skips Balloon / String / Ribbon / Cloth / Sway (float by design). |
| `local\float_geom_scan.luau` | Luau, Edit | Geometric floating scan (no raycasts), so CanQuery=false decor and parts inside models are seen. | Paste into `execute_luau` | Out: report. | UFO for Eggs | Box = world AABB. |
| `local\model_connectivity.luau` | Luau, Edit | Contact graph per model (`ReplicatedStorage.UfoAssets` + props): finds detached parts. | Paste into `execute_luau` | Out: text report. | UFO for Eggs | Model QA seat tool (2026-10-17). Last run: 285 models, 0 detached (Animal Restyle note). |
| `local\guardian_fit_audit.luau` | Luau, Edit | Per zone: guardian pivot / CatchPoint vs bounding box, and the emerge spawn vs the lane walls. | Paste into `execute_luau` | Out: PASS / WARN per zone + summary. | UFO for Eggs | Written for "guardians stuck in the walls" (owner 2026-10-19). |
| `local\prepublish_check.luau` | Luau, Edit (`--!strict`) | Pre-publish report: Studio-only instances, admin ids server-only, HttpEnabled, BindToClose order, product ids / handlers, World part count. | Paste into `execute_luau` | Out: PASS / WARN lines + `PREPUBLISH SUMMARY`. | UFO for Eggs | Reports only. Part of the publish checklist in [[Receipts and Security Model]]. |
| `comment_scan.py` | Python | Flags a `--` comment on a line whose code continues on the next line (once broke whole scripts). | `python comment_scan.py` (from `.tools`) | Out: `file:line`, exit 1 if any. | Build a Nest (`BuildANest\*.luau` + `NestWorldBuilder.luau`) | File list is hard-coded. |

## 4. Builders, installers and Studio harnesses (Edit mode)

> [!note] Builder contract
> Builders rebuild their own folder from scratch and keep the **names scripts depend on** (listed in each header). Decor is CanCollide / CanQuery / CanTouch false, with no coplanar faces. Run the map checker afterwards. Lighting belongs to the owner: builders don't set it (exception: Egg VS Egg after 2026-10-10, see [[Owner Rulings Index]]).

| Tool | Type | What it does | How to run | In / out | Game | Caveats |
|---|---|---|---|---|---|---|
| `NestWorldBuilder.luau` | Luau builder | World builder v2: rebuilds `Workspace.World` (3 plots left, 3 right, hub with spawn and shop signs; Build and Kill Zombies look). | `loadstring(GetAsync("NestWorldBuilder.luau"))()` over 8766, or paste into `execute_luau` | Out: `World.Plots.PlotN{BuildArea, CollectPad, RollStation…}`, `World.Hub`. | Build a Nest | Contract used by NestServer / NestClient (names in header). See [[Build a Nest Hub]]. |
| `PortalBuilder.luau` | Luau builder module | Simple polished world portal (studded arch, gems, glowing swirl), themes per world. | Paste (minus final `return`) and call `B.Build` | Out: portal model with `Portal` part, `Vortex` CanvasGroup, `Title` / `Status` labels, `PortalGlow`. | +1 Anime Awakening | Owner: "not over the top", "a bit bigger", face spawn (2026-10-01). |
| `AnimeAnalyticsFix.luau` | Luau patch | Analytics fixes 2026-10-02 (first rebirth, Stage 6 boss, no Roblox pop-ups before Rebirth 1) by find-and-replace in script Sources. | Paste into `execute_luau` (Edit) | Out: "patched" / "already has" per script. | +1 Anime Awakening | Safe to run twice; asserts the old text exists once. See [[+1 Anime Awakening Hub]]. |
| `TouchdownValleyBuilder.luau` | Luau builder | Ocean, terrain water and the three map templates (TheValley, TheBarn, TheTundra) in `ReplicatedStorage.Maps`. | Paste into `execute_luau` (Edit) | Out: map templates (MapService clones the voted one in). | Touchdown Valley | Owner look 2026-10-05: studs + 4x4 checker, grey stone sides. |
| `TouchdownValleyInstall.luau` | Luau installer | Installs the Touchdown Valley scripts (MapService, etc.) via `ScriptEditorService:UpdateSourceAsync`; creates `MapVote` remote. | Paste into `execute_luau` (Edit) | Out: scripts in SSS / ReplicatedFirst / StarterPlayerScripts. | Touchdown Valley | Generated from `.tools\TouchdownValley\*.luau`. |
| `LobbyBuilder.luau` | Luau builder | Rebuilds `Workspace.LobbyProps` (leaderboards, spin wheel, shop, like reward, crates) and reshapes the Lobby part. | Paste into `execute_luau` (Edit) | Out: names used by LobbyService / LobbyUI / LeaderboardMotion. | Touchdown Valley | **UNVERIFIED:** the "LikeReward" prop conflicts with the "never reward likes" rule; check the game's current state before re-running. |
| `NatureBuilder.luau` | Luau builder | Tree groves, rock clusters, bush and flower clumps by seeded sampling outside keep-out areas; makes checker textures cover all six faces. | Paste into `execute_luau` (Edit) | Out: `Workspace.LobbyProps.Nature`. | Touchdown Valley | Deterministic; safe to re-run. |
| `PolishBuilder.luau` | Luau builder | Goalposts and painted end zones on maps; curb, corner flags, bushes, spawn pad, shop shelf in the lobby. | Paste into `execute_luau` (Edit) | Out: `Workspace.LobbyProps.Polish` + map decor. | Touchdown Valley | Removes what it built before. |
| `UfoWorldBuilder.luau` / `UfoModelBuilder.luau` | Luau builders (in repo) | Map and model builders for UFO for Eggs. Never installed as Script Sources (exempt from the size guard). | Paste via `execute_luau` (Edit) or `Install.luau` with `WORLD = true` | Out: the map; `ReplicatedStorage.UfoAssets` models. | UFO for Eggs | `Install.luau` does NOT rebuild UfoAssets: run UfoModelBuilder after any model change (AGENT_BRIEF 2026-10-18). No runtime map generation. See [[UFO for Eggs Hub]]. |
| `local\lineup.luau` | Luau harness | Builds a grass pad far away (x,z = 3000) and clones species in a row for a 3/4 camera shot. | `_G.LINEUP_CMD = "lineup:<A>,<B>"`, then run the file over HTTP | Out: shot setup. | UFO for Eggs | Studio Edit only; read-only on the map. |
| `local\treadmill.luau` | Luau harness | Walk-cycle pose per frame, in place, 3 species per batch (port of UfoPetWalk). | Run in Edit per header | Out: frames for review. | UFO for Eggs | Builds its own pad at x,z = -3000. |
| `local\mountain_proto.luau` | Luau harness | One test peak, a 3-peak ridge and a pine on an empty pad at (4000, 0, 4000). | `_G.PROTO_CMD = "proto" | "clean"` | Out: prototype geometry. | UFO for Eggs | Never installed. Owner later ruled no outskirt mountains (HANDOFF 2026-10-21). |
| `BuildANest\strip_comments.py` | Python | Writes a copy of a script without whole-line comments, to fit Studio's 200,000-char Source limit. | `python strip_comments.py <in.luau> <out.luau>` | Out: smaller file + sizes. | Build a Nest | The vault file keeps its comments. |
| `StackForEggs\blender\stackassets_luau.py` | Python | Prints a Luau snippet that rebuilds `ReplicatedStorage.StackAssets.<key>` from `assets.json` (20 keys per chunk). | `python stackassets_luau.py [chunk]` → paste output into Studio Edit | Out: Luau text. | Stack For Eggs | See [[Stack For Eggs Hub]]. |

## 5. Content and media (images, 3D, video, store uploads)

> [!caution] Uploads use Open Cloud keys
> Upload scripts read a key from a file outside the vault or a user env var and pass it only as a request header. Never print or log it. Uploading our **own** meshes/images through the established pipeline is pre-approved (coordinator 2026-10-18, DECISIONS).

| Tool | Type | What it does | How to run | In / out | Game | Caveats |
|---|---|---|---|---|---|---|
| `make_trailer.py` | Python (Pillow, numpy, imageio-ffmpeg) | Trailer: Studio screenshots → Ken Burns shots, pop-in captions, flash cuts, synth beat. | `python make_trailer.py wide|tall` | In: named shots. Out: 1920x1080 or 1080x1920 video. | +1 Anime Awakening | Needs `FredokaOne-Regular.ttf` beside it. |
| `make_spin_wheel.py` | Python (Pillow) | Draws a 1024 px prize wheel (8 slices, rim bulbs). | `python make_spin_wheel.py` | Out: wheel PNG. | +1 Anime Awakening (inferred from prize names, **UNVERIFIED**) | Needs FredokaOne font. |
| `make_upload_js.py` | Python | Prints a JS snippet that fills a Creator Hub "create pass / product / badge" form (image as base64, name, description). Does **not** submit. | `python make_upload_js.py <image.jpg> "<name>" "<description>"` | Out: JS for the browser. | all | Owner still confirms products before they are created. |
| `cors_server.py` | Python | Local file server with CORS headers on 127.0.0.1:8767 so a Creator Hub page in Claude's browser can fetch store icons. | `python cors_server.py` (from `.tools`) | Out: HTTP 8767. | all | Serves the whole `.tools` folder; stop it when done. |
| `video_track.py` | Python (ffmpeg, numpy) | Tracks a coloured ball in Ball VS Ball footage; prints time, centre, pixel count and speed per frame. | `python video_track.py <video> <start> <dur> <fps> <orange|yellow|red|green|white|r,g,b,tol>` | Out: per-frame table. | Egg VS Egg (BvB study) | Crop and ffmpeg path are hard-coded. See [[Egg VS Egg Hub]]. |
| `make_500_ideas.py` / `make_2000_ideas.py` | Python | Generate the vault notes `Ideas/500 Ideas 2026-10-04.md` and `Ideas/2000 Ideas 2026-10-04.md` (chart formats x kid-friendly subjects, scored). | `python make_500_ideas.py` | Out: idea notes. | studio-wide | Data lives inside the scripts. |
| `<Game>\img\make_*.py` | Python (Pillow) | Icons, store icons, textures, checker tiles, thumbnails, weather art, ball textures. | `python <script>.py` in that folder | Out: PNGs. | Build a Nest, Catch a Crab, Roll a Lumberjack, Stack For Eggs, Touchdown Valley, UFO for Eggs, Egg VS Egg | Store icons: see-through PNGs only (Design Rules). |
| `<Game>\blender\*.py`, `UFOForEggs\assets\**\build_*.py` | Blender Python | Procedural models: eggs, flyers, pets, voxel/bevel animals, guardians, UFO tiers, turnaround sheets. | `"…\blender.exe" -b --factory-startup -P <script>` (pattern from `roblox-3d-pipeline`) | Out: FBX / PNG / preview sheets. | Egg VS Egg, Stack For Eggs, UFO for Eggs, Build a Nest | `render_turnaround.py` needs `SHEET_OUT` set before exec. |
| Upload scripts (`upload_eggs.py`, `upload_sfe.py`, `upload_image.py`, `upload_model.py`, `upload_icons.py`, `upload_*`) | Python (Open Cloud Assets v1) | Upload FBX / PNG as Model or Decal assets; resumable (ids saved to json, uploaded keys skipped). | e.g. `python -I upload_model.py <path.fbx> "<name>" "<description>"` | Out: `{"assetId", "moderation"}` or ids json. | per game | Open Cloud makes **Decal** ids for images, which don't show in ImageLabels; usable Image ids came from Studio MCP `upload_image` (`upload_icons.py` note). Log ids in Asset IDs. |
| `roblox-3d-pipeline\scripts\` (`make_input.py`, `gen_image.py`, `kaggle_run.py`, `post_blender.py`, `upload.py`) | Python + Blender + Kaggle | Picture → 3D: input image (Blender render, crop or Cloudflare FLUX) → TripoSR on Kaggle T4 → Blender clean / decimate ≤ 10k tris / bake → Open Cloud upload to the group. | See [[Skills Index#roblox-3d-pipeline]] | Out: FBX + PNG + preview, asset ids. | all | Quality "test-grade" (2026-10-10, Claude Toolbox and Future Games). Free Kaggle quota ~30 GPU h/week. |
| `swoozy-game-template\scripts\new_game.py` | Python | Copies the template into `.tools\<GameName>\` with every `Game*` module renamed to the prefix. Refuses to overwrite. | `python …\new_game.py "Crab Battle" --prefix Crab` | Out: new game folder; then run `local\check.ps1`. | new games | See [[Swoozy Template Architecture]]. |

## 6. Discord and community

> [!danger] Config only, never values
> `discord_ids.json`, `discord_admin_abuse_state.json` and the bot token file hold configuration and secrets. Do not copy channel, role, guild or bot ids, tokens or webhook URLs into the vault.

| Tool | Type | What it does | How to run | In / out | Game | Caveats |
|---|---|---|---|---|---|---|
| `discord_setup.py` | Python (Discord API v10) | One-off server setup for the Swoozy Games Discord: creates info and rules channels, emoji names and order, slow mode, forum tags, posts and pins embeds, and a suggestions thread. Handles 429 rate limits. | `python discord_setup.py` | In: bot token file (outside the vault), `discord_ids.json`. Out: channels/posts; updates ids json. | Build a Nest | Writes to a live community server: only on the owner's say-so (Community Lead drafts only, Seats). |
| `discord_admin_abuse.py` | Python (scheduled) | Admin Abuse Saturday reminders: "starts in 1 hour" (17:00-17:59 UTC) and "LIVE NOW" (18:00-18:59 UTC), each with a role ping, once per Saturday. Works in UTC so daylight saving never moves it. | Windows Task Scheduler every 30 min on Saturdays → `python discord_admin_abuse.py [kind]` | In: token file, ids json, state json. Out: Discord post + `discord_admin_abuse.log`. | Build a Nest | `HOUR = 18` must match `C.AbuseHourUTC` in NestConfig. **UNVERIFIED:** the optional argument forces a post kind; exact values not checked. |

## 7. Vault, history and knowledge graph

| Tool | Type | What it does | How to run | In / out | Game | Caveats |
|---|---|---|---|---|---|---|
| `export_history.py` | Python | Reads Claude Code session transcripts, keeps the owner's own messages and images, de-duplicates, and writes one `Request History/<day>.md` per day plus images in `Reference Images`. | `python export_history.py` | In: a hard-coded Claude project folder. Out: Request History notes. | studio-wide | Overwrites the day notes it writes. |
| `graphify_additive_merge.py` | Python | Adds chunk nodes / edges / hyperedges onto `graphify-out/graph.json` without replacing old ones. | `python graphify_additive_merge.py <chunk.json> …` (from the graph's folder) | Out: "added N nodes, E edges". | vault / any graph | — |
| `UFOForEggs\local\graphify_luau.py` | Python | Rebuilds the UFO for Eggs graph: does its own Luau structural extraction (graphify's Lua grammar fails on typed Luau), then uses graphify's build / cluster / report / export. | `$env:PYTHONIOENCODING="utf-8"; & "$env:APPDATA\uv\tools\graphifyy\Scripts\python.exe" local\graphify_luau.py` (from `.tools\UFOForEggs`) | Out: `graphify-out/`. | UFO for Eggs | Use this, NOT `graphify update`, for Luau (AGENT_BRIEF). |
| `obsidian_theme\apply_when_obsidian_closed.py` | Python | Waits (up to ~2 h) for Obsidian to close, then copies `graph.json`, `appearance.json` and the `nest-colors.css` snippet into `.obsidian`. | `python apply_when_obsidian_closed.py` | Out: "applied" / "timed out". | vault | Edits vault settings files. |
| `bin\luau-lsp\` | binary + types | luau-lsp 1.70.1 + `globalTypes.d.luau`, used by UFO `check.ps1` for type analysis. | via `check.ps1` (`-StrictAnalyze` / `-NoAnalyze`) | Out: TypeError / SyntaxError lines (WARN by default). | UFO for Eggs | Mostly noise; watch for "Key 'X' not found in table 'C'" (Claude Toolbox and Future Games). |

## 8. Tests and local CI (no Studio)

> [!success] The gate before any install
> `local\check.ps1` must print `CHECK PASS`. That proves compile + pure-logic suites + lint only (**VERIFIED-Lune**). Server and client behaviour stay UNVERIFIED until the Studio selftest passes in a fresh Play session.

| Tool | Type | What it does | How to run | In / out | Game | Caveats |
|---|---|---|---|---|---|---|
| `UFOForEggs\local\check.ps1` | PowerShell | Lune `run_tests.luau` + `sfx_lint.luau` + a **190,000-char Source size guard** + selene on `Ufo*.luau` + `Install.luau` + optional luau-lsp analyze with a generated sourcemap. | `powershell -ExecutionPolicy Bypass -File "…\UFOForEggs\local\check.ps1" [fast] [-StrictAnalyze] [-NoAnalyze]` | Out: `CHECK PASS|FAIL: tests …, selene N errors`; exit 0/1. | UFO for Eggs | Size guard added after UfoPlotServer hit 209,698 chars (> Roblox's 200,000) on 2026-10-19. `$env:UFO_ANALYZE_OUT=<file>` saves all analyze lines. |
| `EggVsEgg\local\check.ps1` | PowerShell | Lune tests (config suite + EggSimTest) + selene on `Egg*.luau`. | `… -File "…\EggVsEgg\local\check.ps1" [fast]` | Out: win-rate table + CHECK line. | Egg VS Egg | `fast` skips the ~10 s sim. Egg VS Egg is a **read-only pattern source** for other games. |
| `StackForEggs\local\check.ps1` | PowerShell | Lune tests (compile + config) + selene on `Stack*.luau` + `Install.luau`. | `… -File "…\StackForEggs\local\check.ps1" [fast]` | Out: CHECK line. | Stack For Eggs | — |
| `local\run_tests.luau` (each game) | Lune | Shims just enough Roblox (ReplicatedStorage proxies, PCG32 `Random` bit-identical to Roblox, `task`, `loadstring`) to load config and pure modules and run suites. | `lune run <Game>/local/run_tests.luau [fast|all|<suite>]` | Out: PASS / FAIL, exit code. | UFO, Egg VS Egg, Stack For Eggs | Same seeds give the same numbers as Studio (EggSimTest, Claude Technical Notes). |
| UFO Lune suites | Lune | `alive_eventfx_tests`, `blur_tests` (real UfoUIWindow vs fakes), `guard_tests` (review guards L9/L12/L13/L18), `helper_tests`, `petwalk_tests`, `secl_tests` (L11/L14/L17), `snap_tests` (snapshot buffer), `pen_active_tests` (via `run_tests.luau pen_active`), `sfx_lint` (every `C.SFX` key used exists). | `lune run <file>.luau` from `local\` | Out: PASS line or FAIL list; exit 1 on failure. | UFO for Eggs | Guard/pure suites load only marked blocks (`GUARDS BEGIN/END`, `[LUNE-PURE name]`). |
| `local\system_test_c_fuzz.luau` | Luau (Play, server) | Act fuzz through the Studio seam `ServerStorage.UfoTest:Invoke("act", …)`: bad types, NaN/inf, other players' ids, out-of-order calls. | Paste into `execute_luau` **inside a Play session** (server) | Out: one line per finding + summary. | UFO for Eggs | Bypasses remote cooldowns on purpose. |
| `StackForEggs\local\scan_rbxm.luau`, `tree.luau` | Lune (`@lune/roblox`) | Deserialize an `.rbxm` and print its tree / scan it (e.g. the owner's creature pack) without opening Studio. | `lune run scan_rbxm.luau <file.rbxm>` | Out: tree with descendant counts. | Stack For Eggs | Useful for scanning owner files for scripts before use. |
| `local\selene.toml` + `roblox.yml`, `.stylua.toml` | config | selene with real-bug lints only; StyLua config for **new files only**. | used by `check.ps1` | — | template games | Never run StyLua over existing files (rewrites other agents' work). |
| Studio selftest | in-game hook | `ServerStorage.<Prefix>Test:Invoke("selftest")` runs every plug-in's `F.selftests`. | In a fresh Play session (server) | Out: `PASS n`. | UFO (last PASS 651), template games | +1 Anime Awakening uses an attribute bridge instead: `RunTests` → `TestResult` (calctest 67, selftest 340, systemtest 33). |

---

## Related
- How the tools fit the build loop: [[Agent Team and Loop Workflow]]
- Template systems these tools install and test: [[Swoozy Template Architecture]], [[Receipts and Security Model]]
- Known breakages and fixes: [[Bug and Fix Encyclopedia]], Lessons Learned
- Older inventories (kept, not duplicated): Claude Toolbox and Future Games, Claude Technical Notes, Studio Workflow and Tools

#tool #game/ufo-for-eggs #game/egg-vs-egg #game/stack-for-eggs #game/touchdown-valley #game/anime-awakening #game/build-a-nest #game/catch-a-crab #game/roll-a-lumberjack
