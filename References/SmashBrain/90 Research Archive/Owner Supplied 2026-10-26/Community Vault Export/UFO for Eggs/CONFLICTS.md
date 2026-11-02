> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: conflicts
phase: 0
status: draft
updated: 2026-10-15
tags: [decision, ufo-for-eggs]
---
# Conflicts: master prompt vs existing design vs Swoozy template

Sources: [[MASTER_PROMPT_FULL]] (MP), design doc 2026-10-12-ufo-for-eggs-design (DD), UFO for Eggs Brief, UFO for Eggs Competitor Study, template `.tools\UFOForEggs\CONTRACT.md` (TPL).
Tie-break rule: MP 0.3 says the owner's chat overrides MP; owner standing rule = copy the reference + reuse the proven template. So: **template wins on tooling/plumbing, MP wins on game design and numbers** unless the owner says otherwise. Owner answers go to [[DECISIONS]].

## A. Ask the owner (top 6, each with a default)
| # | Conflict | MP says | Existing says | Default | Why |
|---|---|---|---|---|---|
| A1 | **Which "Throw an Egg"?** | Ref A = place 106842241427357 (Ento x Dazzy: guarding animals chase, pet hatched before escape; 38.12) | All vault video data (`Throw an Egg 1to1 Reference`, `Throw an Egg Research`, Competitor Study) is place **90796158856427** "[🦈] Throw An Egg!" (tsunami chase, power meter) | Treat 90796158856427 as the observed layout/feel reference (it is what we have frames of); mark 106842241427357 facts COMMUNITY/page-only | We have real frames only for the tsunami game; MP's teardown is page text |
| A2 | **Copy the reference vs originality** | Rule 0.2.6: never copy exact balance, names, maps, UI; 37.1: lookalike games are not prioritized; 39.5 Reference Distance Test | Owner rule "copy the reference game closely, don't ask" | Copy **structure, flow and UX patterns** (layout, meter feel, HUD placement, pacing shape); use MP's own numbers, Planet Pip names and our art | Satisfies both; copying numbers/names hurts discovery |
| A3 | **Toolchain** | Rojo + Rokit + Wally + git + ProfileStore, repo `C:\dev\ufo-for-eggs`, `src/` tree (3.2-3.3, 38.6, 38.46) | TPL: flat `.luau` files in `.tools\UFOForEggs\`, Install.luau over local http (127.0.0.1:8766), hand-written session-locked UpdateAsync, Lune + selene `local\check.ps1`, no git | **Keep the template**; MP itself allows "a carefully hand-written session-lock layer" and a fallback workflow (3.2, 38.6) | Proven in Egg VS Egg; zero new installs; owner rule |
| A4 | **Template extras vs gates** | One currency (Cash), no gems (18.1); retention gated until Phase 5-6 + 7 (Part 28); monetization only Phase 8, no purchase UI before (Part 29); trading out of scope release 1 | TPL ships Coins + Gems, gachas, daily store, passes, gem packs, daily/quests/gifts/codes/mail/invites, trading; DD §8 keeps them | Keep code installed but **switched off** (feature flags, UI hidden) until each gate; rename Coins -> Cash in view; no gems | Turning on later is cheap; MP gate respected |
| A5 | **Title "UFO for Eggs"** | 39.5: title must not be a variation of "X an Egg / X for Eggs"; 38.12: must look distinct from "UFO Simulator" | Owner named it; Shoot For Eggs / +1 Wings For Eggs use the same pattern | Keep as working title; decide final store title at Phase 7 with the Originality Log | Not a code issue; affects discovery only |
| A6 | **Lighting ownership** | 5.9 / 38.34: `LightingStyle Soft`, client tweens Atmosphere/ColorCorrection per zone during launch | TPL: "Lighting belongs to the owner: no file sets Lighting properties" | Owner sets base Lighting; client may tween only Atmosphere + ColorCorrection during a run and always restores | Keeps the owner's look, gives zone mood |

Other owner questions MP wants in Phase 0 (37.8, Part 34 step 8): creator verification/2FA for Kids & Select, minors' playtest access, design for 16+ first, git/vault backup. Defaults are in [[ASSUMPTIONS]] and [[STATUS]].

## B. Toolchain, layout, docs (default = template unless noted)
| Topic | MP | Template / existing | Default + reason |
|---|---|---|---|
| Sync | Rojo, MCP never edits synced scripts (3.5.2) | Install.luau copies files into Studio; MCP runs installs | Template. Same spirit: files are the source of truth, Studio copy is overwritten |
| Packages | Wally (Signal, Janitor, ProfileStore) | none; helpers inside UfoServer | Template; write a ~60-line Janitor in a pure module (MP allows) |
| Data lib | ProfileStore preferred | session-locked UpdateAsync, Lock 120 s, autosave 60 s, `_Studio` stores, NoSave throwaway when API off | Template (proven). Add MP schema fields + `schemaVersion` + migrations; keep autosave 60 s (MP 90 s is a "~" value) |
| Load failure | never default-overwrite; kick with message (20.1) | kicks when locked elsewhere; NoSave when API off | Template already matches; verify path in selftest |
| Git | small commits, phase tags, `.gitattributes` (32.7) | no git anywhere | Ask owner; default **local git in `.tools\UFOForEggs\`, no remote** - cheap backup, matches "3 backups" (38.27) |
| Repo path | `C:\dev\ufo-for-eggs`, no spaces, not OneDrive | `C:\Users\<user>\Notes\Roblox\.tools\UFOForEggs\` | Template path (no spaces in it, not OneDrive) |
| Layout | `src/shared|server|client`, one bootstrap, services `:Init()/:Start()`, `--!strict`, <= 400 lines (3.3-3.4, 32.1) | plug-ins `return function(ctx)` under UfoServer/UfoClient, single UfoConfig with sections, files < 190,000 chars | Template plug-ins, but named after MP services (`UfoTrainServer` = TrainingService, `UfoRunServer` = RunSessionService, `UfoGuardianServer`, `UfoPlotServer`, ...). New **pure modules** (`UfoLaunchMath`, `UfoTimingMath`, `UfoFlightModel`, `UfoGuardianSim`, `UfoZoneMath`, `UfoNumberFormat`, `UfoRng`) are separate `--!strict` files so Lune tests them |
| Config | GameConfig/ZoneConfig/TimingConfig/... + AssetIds + Strings + Theme | one UfoConfig, each agent adds a dated section | UfoConfig sections named `ZONES`, `TIMING`, `LAUNCH`, `FLIGHT`, `GUARDIANS`, `EGGS`, `ANIMALS`, `UPGRADES`, `ASSETS`, `STRINGS`; values = [[TUNING]] |
| Remotes | many named remotes in `ReplicatedStorage/Net` (App. A) | `UfoRemotes.Act/State/Fx` + kind strings | Template Act/State/Fx; App. A names become Act kinds / Fx kinds 1:1. **Add** two UnreliableRemoteEvents `EscapeState`, `GuardianSnapshot` (needed for 900-byte/unreliable streams) |
| Rate limits | token bucket per remote | `F.cooldown.<Kind>` seconds | Template cooldowns set from App. A rates; add burst only if a test needs it |
| Cheat response | never kick/ban from client signals; fail only the run (19.4, 19.6) | unknown Act kind = `F.cheat` -> Ban API 7 days at 10 points | Keep bans ONLY for "impossible" signals (unknown act, honeypot); gameplay violations (speed/teleport) = fail run + log, never ban. Matches both |
| Debug tools | Studio-only DebugService, impossible on live (30.4) | two-lock live admin + `ServerStorage.UfoTest` Studio hook | Keep template admin (owner's IDs); put force-band/force-rarity/skip-timers in the Studio-only test hook, never in live admin |
| Map method | MCP direct building = method 1; builder script only with approval each time, never shipped (2.3) | `UfoWorldBuilder.luau` run in Edit by Install.luau (`WORLD = true`) | Builder runs in Edit through MCP, creates persistent editable instances, is not in the shipped game -> ask owner once for a standing OK |
| Workspace names | `Workspace.Map.SafeArea/Strip/Backdrop`, `Runtime`, `ServerStorage.Templates` (5.8) | `Workspace.World` (Spawn, Gachas, Leaderboards) | MP names for the game map; template pieces stay in `World` while switched off |
| HttpEnabled | keep OFF (38.44) | Install turns it on for the install, then off | Compatible; check OFF before any publish |
| Docs place | `docs/` = `VAULT/UFO for Eggs/` (0.7.1); `docs/references/<Game>.md` | Brief, Competitor Study, `<Game> Research` notes at vault root; design in `Plans/` | Write new docs here; **link, don't move** the root notes (MP forbids editing other vault notes) |
| CLAUDE.md / AGENT_BRIEF | root `CLAUDE.md` <= 60 lines | TPL expects `AGENT_BRIEF.md` (not created yet) | One `AGENT_BRIEF.md` in `.tools\UFOForEggs\` doubles as MP's CLAUDE.md content |
| Docs not yet made | ARCHITECTURE, RESEARCH, SETUP_WINDOWS, Art-Style-Lock, Roblox-MCP-Capabilities | - | Phase 0 next steps ([[STATUS]]) |
| UI kit / fonts | FredokaOne headings + BuilderSans, MP palette (6.2, 6.8) | U.FONT = BuilderSansBold, U.WIDE = Michroma, BvB-style kit, "never invent a new look" | Template kit; MP palette only for gameplay colours (bands, Thrust/Speed/Cash, rarity) |

## C. Game design and numbers (default = master prompt)
| Item | Design doc / brief | Master prompt | Default |
|---|---|---|---|
| Range | 150 + 40 x sqrt(T) | 300 + 12 x T^0.95 | MP |
| Escape speed | 40 + 2 x sqrt(S), capped | 90 + 12 x fs^0.65 | MP |
| Zones | Farm 0-600, Forest -1,500, Desert -3,000, Frozen -5,000, Dino -8,000 | 0-1,400 / -3,400 / -6,200 / -9,800 / -14,500 | MP |
| Slice strip | Farm 0-800 | Farm first 600 studs | MP |
| Meter cycle | ~1.4 s bounce | 1.60 s STANDARD, 2.40 s ASSIST, band edges 0.35/0.70/0.90 | MP (same multipliers 50/75/90/100) |
| Training | +1/s base, "+N every 1 s" | Thrust 2.0/s, Flight 0.8/s, tick 0.5 s | MP |
| Hover height | 30 | 26 | MP |
| Extraction | 2.5 s | ~3.0 s beat sheet | MP |
| Launch model | server-owned CFrame Bezier curve | numeric `s(u)` trapezoid, client replicas, focus proxy + `AddReplicationFocus` | MP |
| Escape authority | server integrates input vector, client predicts | client simulates, server validates `EscapeState`; Server Authority spike later (38.54) | MP |
| Guardian | Farm 70 % of start speed, catch 0.3 s | Farm 63 st/s (= 70 % of 90), catch 0.20 s, 1 shield, no lunge | MP |
| Pens | 6 -> 12 slots | 4 -> 12 | MP |
| Mutations | Golden x2, Rainbow x3 | Golden x2, Rainbow x5; size rolled from the start | MP |
| Hatch | crack 1 s; "Instant Hatch" product | 2.5-4 s animation, skippable after 5; no hatch timer | MP; drop Instant Hatch |
| Safe boundary | arch just in front of start line | Safe Gate plane at distance 60 | MP |
| Names | Chicken/Duck/Bunny..., "big cartoon bird", owl, vulture | Planet Pip: zones Pip Pasture..., Honkzilla, 35 original species. Note 6.7 says "Giant Owl" etc., 39.4 renames to Hoot-Moth, Gritwing, Aurora Phoenix, Pterodon Duchess | MP 39.4 names (later Part) |
| Fail | "TOO SLOW!" + 1 s fade | <= 1.5 s, "EGG LOST", hint card + LAUNCH AGAIN | MP |
| Top-centre HUD | objective chain | Thrust + Range (Idle), distance (launch), SAFE IN (escape) | MP layout; objective line only as onboarding banners |
| Monetization | ladders from 3 R$, Starter 9, x2 Cash 79, VIP 85, +6 slots 95, offline x2 39 | Phase 8 only; no cash packs; live prices only, never typed Robux (38.14); offers true by construction | MP; DD list becomes a Phase 7 proposal |
| Retention | template daily/quests/gifts/codes/leaderboards kept | gated (Part 28); no like/group asks | MP gate (see A4) |
| Server size | 6 plots (4-6) | 6 = max players | same |

## D. Does Parts 37-39 replace a reference-game video study?
**Covered already:** official page text for all six refs (38.12), genre teardown from pages + community wikis (39.1), genre grammar (39.2), originality rules (39.5), discovery/uniqueness policy (37.1). The vault also already has a video study: `Throw an Egg 1to1 Reference` (55 frames, 6 videos, place 90796158856427) and the Competitor Study.
**Still missing (only a gameplay video/live pass gives these):**
- Part 4.4 checklist for each ref: seconds to first stat gain, tutorial length, first-screen HUD corners, how players know where to walk, first reward timing, first hook, friction points.
- Feel numbers: chase speed vs player speed, catch window, return-run length, camera behaviour during flight and chase, meter speed on 106842241427357 (our 1.4 s figure is from the other Throw an Egg).
- The guarded-zone chase of 106842241427357 itself (A1) - no frames exist.
- Audio of every ref (videos were voice-over).
- UFO Simulator beam/saucer readability at camera distance (only page + thumbnails).
- Store art patterns (icon/thumbnail framing) for the Originality Log.
Recommendation: one bounded pass, only for these gaps, only after owner OK (MP 0.7.3/39.6: no re-fetch without asking); results into `UFO for Eggs/references/<Game>.md` notes that link the root research notes (root notes stay untouched).
