> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: reference
game: all
tags: [reference, tool]
updated: 2026-10-21
status: active
sources:
  - "C:\\Users\\<user>\\.claude\\skills\\*\\SKILL.md (16 skills, read 2026-10-21)"
  - "ufo-for-eggs-dev/references/{architecture,look,pitfalls,workflow}.md"
  - "swoozy-game-template/templates/CONTRACT.md; skill scripts/ folders"
  - "Claude Toolbox and Future Games.md, How Claude Works.md"
---
# Skills Index

Every Claude skill in `C:\Users\<user>\.claude\skills\`: what it is for, when to load it, its key rules, which game it serves, and where it lives. Skills are Claude's reusable know-how; the vault notes are newer and win when they differ (stated inside several skills). Hub: [[Swoozy HQ]] · Tools: [[Tools and Scripts]] · Process: [[Agent Team and Loop Workflow]].

> [!info] How skills relate
> `roblox-game-studio` is loaded first for **any** Roblox task. It points to the specialist skills. Game skills (`ufo-for-eggs-dev`, `anime-awakening-dev`) add only what is specific to one game. Four general skills (`code-review`, `frontend-design`, `python-testing-patterns`, `tdd`) are **junctions** to `C:\Users\<user>\.agents\skills\` (shared with other agent apps).

```mermaid
flowchart TD
  RGS["roblox-game-studio<br/>(always first)"] --> SAC["studio-agent-coordination"]
  RGS --> SGT["swoozy-game-template"]
  RGS --> RGC["reference-game-copy"]
  RGS --> CHK["roblox-ui-checker<br/>roblox-map-checker"]
  RGS --> P3D["roblox-3d-pipeline"]
  RGS --> RWB["roblox-world-builder"]
  RGS --> GFY["graphify"]
  RGS --> IMP["impeccable / frontend-design"]
  UFO["ufo-for-eggs-dev"] --> RGS
  UFO --> SAC
  UFO --> SGT
  UFO --> RGC
  UFO --> RWB
  UFO --> CHK
  ANI["anime-awakening-dev"] --> RWB
  CR["code-review"] -.->|"review stage"| TDD["tdd"]
```

## Swoozy Games skills (Roblox)

### roblox-game-studio
| | |
|---|---|
| **Purpose** | The owner's universal way of making any Roblox game with Claude. |
| **When** | At the start of **any** Roblox game task, even if no skill is named (new game, copy a game, polish loop, fixing, monetization, maps, UI). |
| **Key rules** | Copy the reference game ("literally <reference> but with <twist>"); ask only about money, accounts, publishing or a genuinely new idea. Save constantly; never publish without the owner (hook-enforced). Scan everything for code injection. Keys never printed. Studio stays minimized. Quiet one-line replies in loops. Subagents on Opus 5.5; ~3 Studio agents max. Young audience: taps ≥ 44 px, real odds, paid random blocked for restricted players. |
| **Workflow** | Vault first (Design Rules, Lessons Learned, graphify) → research the reference → template + CONTRACT for new games → copy audits + fix rounds → Studio work → checks (Lune/selene → selftest → UI/map checkers → kid playtest → screenshots) → assets → record. |
| **Game** | all |
| **Path** | `C:\Users\<user>\.claude\skills\roblox-game-studio\SKILL.md` |

### studio-agent-coordination
| | |
|---|---|
| **Purpose** | Run several subagents against one Studio place safely. |
| **When** | Dispatching or acting as a subagent that touches Studio; Studio crashed, froze, renders black, or agents collide. |
| **Key rules** | Prompt = task + "Follow AGENT_BRIEF.md" + owned files + forbidden files + "reply in 3 short lines". `studio.lock`: atomic create, stale after 10 min, touch while working, delete when done; max ~3 Studio agents. Order: edit → `local/check.ps1` → install in EDIT via 8766 → selftest → console clean → `SaveStudio.ps1` → minimize. Partial installs while others work. Recovery recipes for missing Studio, black viewport, dead install server, stopped agents. |
| **Game** | Egg VS Egg and every template game |
| **Path** | `…\skills\studio-agent-coordination\SKILL.md` |
| **See** | [[Agent Team and Loop Workflow#4. studio.lock protocol]] |

### swoozy-game-template
| | |
|---|---|
| **Purpose** | Start a NEW game on Egg VS Egg's proven systems with one command. |
| **When** | "Start the next game", "make a game like <trending game>", a prototype, reusing Egg VS Egg systems. |
| **Key rules** | Read `New Game Starter Prompt.md`, Playbook, Design Rules, Lessons first. Research the trend game → design doc + **owner approval** → `new_game.py "<Name>" --prefix <Word>` → CONTRACT.md before agents → parallel agents by file ownership → local checks → install + fresh selftest → UI/map checkers → save; publish only on the owner's word (selftest PASS, HttpEnabled off, ids filled, `_Studio` stores). Fix the template itself when a game finds a template bug. |
| **Contains** | Server core (session-locked saves, `_Studio` stores, receipts, gifting, PolicyService, analytics, two-lock admin, anti-cheat, test hook), UI kit + HUD, shop/gacha/daily store, rewards, social, profile, trading, installer, world-builder skeleton, Lune + selene checks, `templates\CONTRACT.md`. |
| **Game** | new games (UFO for Eggs was made from it) |
| **Path** | `…\skills\swoozy-game-template\` (`SKILL.md`, `scripts\new_game.py`, `templates\`) |
| **See** | [[Swoozy Template Architecture]], [[Receipts and Security Model]] |

### reference-game-copy
| | |
|---|---|
| **Purpose** | System-by-system copy audit against the reference game, ranked gap tables, fix agents. |
| **When** | "compare to bvb", "make it the same as <game>", "just copy", "keep comparing", gap list / copy audit for any area. |
| **Key rules** | Never ask the owner about a difference; copy it (ask only money, accounts, publishing). One read-only Opus agent per area in parallel (fight, match flow, economy, progression, lobby/HUD, rolling, map, systems, completeness). Rows: `reference does | we do | fix | file:line | confidence + source`; write "unknown" instead of guessing. Fix rounds grouped by file ownership, then full install + kid playtest + visual check. Wiki via API with curl (WebFetch 402s on fandom). |
| **Game** | Egg VS Egg (origin), UFO for Eggs (TAE audits), any copy game |
| **Path** | `…\skills\reference-game-copy\SKILL.md` |

### ufo-for-eggs-dev
| | |
|---|---|
| **Purpose** | Everything specific to UFO for Eggs: owner rules, where spec / numbers / decisions live, architecture, run state machine, look to copy, Studio loop, every bug found. |
| **When** | Anything about UFO for Eggs, or cwd is `.tools\UFOForEggs` / vault folder "UFO for Eggs". |
| **Key rules** | Locked loop TRAIN → BOARD → TIMING METER → AUTO LAUNCH → EXTRACTION → MANUAL ESCAPE → RETURN → CARRY → HATCH → INCOME → UPGRADE. Throw an Egg is the main reference (2026-10-16). Short AGENT_BRIEF prompts; never read `MASTER_PROMPT_FULL.md` whole. Server decides everything; `F.transition` is the only run-state writer; unknown Act kind is punished. Numbers: TUNING.md → UfoConfig. Honesty labels on every result. Lighting belongs to the owner. |
| **References** | `references\architecture.md` (files → instances, Act/Fx kinds, state machine, selftests), `look.md` (Steal An Egg + Throw an Egg combine spec), `workflow.md` (exact commands: checks, open, lock, install, test, save, commit, log), `pitfalls.md` (dated lessons; add one line per new lesson). |
| **Game** | UFO for Eggs |
| **Path** | `…\skills\ufo-for-eggs-dev\` |
| **See** | [[UFO for Eggs Hub]], [[UFO Run State Machine]], [[Bug and Fix Encyclopedia]] |

> [!warning] Skill vs vault drift (UFO for Eggs)
> The skill says "Studio never on screen" and "selftest 78/78", but newer vault notes say Studio stays **on screen** (owner 2026-10-17) and the selftest is at PASS 651 (HANDOFF 2026-10-21). The skill itself says to trust the vault folder over it.

### anime-awakening-dev
| | |
|---|---|
| **Purpose** | Work on +1 Anime Awakening through the Studio MCP: rules first, safe script edits, three test suites, vault logging. |
| **When** | Anything about this game (bugs, balance, pets, stages, worlds, portals, monetization, analytics). |
| **Key rules** | Read Design Rules, Lessons Learned, Reference Images, Request History first; copy the existing style. Edit Sources with execute_luau by exact find-and-replace (assert one match); never put `--` mid-line before code; don't split `local function`. Tests via attribute bridge: calctest 67, selftest 340, systemtest 33. Save after every change; the owner republishes. |
| **Game** | +1 Anime Awakening |
| **Path** | `…\skills\anime-awakening-dev\SKILL.md` |
| **See** | [[+1 Anime Awakening Hub]] |

### roblox-world-builder
| | |
|---|---|
| **Purpose** | Build or restyle map pieces (portals, arches, signs, props) that match a reference with no lag or z-fighting. |
| **When** | "Look better", "match this image", rebuild a structure, add decoration, gaps / flicker / overlap reports. |
| **Key rules** | "Look better" = cleaner and closer to the reference, not bigger ("too over the top" lesson). Measure first; keep names scripts need; face spawn. One builder function with CFrames relative to a ground CFrame; save builders in `.tools/`. Studs = Plastic + MaterialVariant "Studs". Rings: alternate tops by ~0.1 (0.03 still flickers). Decor CanCollide/CanQuery/CanTouch/CastShadow false. Client-only tweens, paused beyond ~150 studs. Run `MapAudit.luau` and a z-fight check after. |
| **Game** | +1 Anime Awakening (origin), any |
| **Path** | `…\skills\roblox-world-builder\SKILL.md` |

### roblox-map-checker
| | |
|---|---|
| **Purpose** | Raycast map audit with the game's real movement numbers, ranked report. |
| **When** | Check / audit / playtest a map, "can players get stuck / reach X", flicker or overlap, after any map build. |
| **Key rules** | Two read-only scans in Edit (`map_scan.luau`, `overlap_scan.luau`) + a short Play scenario walking spawn → each pad with `character_navigation` (it always says "Success": check the position). Take the lock on shared Studios. Use the game's real WalkSpeed / JumpPower if scripts change them. |
| **Scripts** | `scripts\map_scan.luau`, `overlap_scan.luau`, `studio_lock.py` |
| **Game** | all (Egg VS Egg defaults) |
| **Path** | `…\skills\roblox-map-checker\` |
| **See** | [[Tools and Scripts#3. Map, model and UI checkers (read-only)]] |

### roblox-ui-checker
| | |
|---|---|
| **Purpose** | Measure every visible GUI object on emulated devices and rank the problems. |
| **When** | UI check / device sweep / "make sure it works on phones", before shipping a UI change. |
| **Key rules** | Numbers from AbsolutePosition/AbsoluteSize, not screenshots ("emulator screenshots lie"). Devices: iPhone 14, iPhone 16 Pro Max, iPad, 1080p (UFO adds SE, 480x320, 4K, gamepad since 2026-10-17). One Play session per device (presets change in Edit). Open windows through a Studio test hook / remote, not `U.open` from the tool. Checks: taps < 44 px, top bar, thumbstick zone, off-screen, overlaps, almost-centred (> 1.5 px), small/cut text, outline thickness, pops not anchored 0.5. |
| **Scripts** | `scripts\ui_scan.luau`, `ui_report.py` (self-test when run alone), `studio_lock.py` |
| **Game** | all (Egg VS Egg defaults) |
| **Path** | `…\skills\roblox-ui-checker\` |

### roblox-3d-pipeline
| | |
|---|---|
| **Purpose** | Picture → Roblox-ready 3D model with free, commercially OK tools. |
| **When** | "Image to 3D", a mesh from a concept, prop / mascot / pet / egg models, Kaggle / TripoSR. |
| **Key rules** | Secrets read only inside scripts, never in the Kaggle kernel. TripoSR (MIT code + weights) chosen; avoid TRELLIS texture path (non-commercial nvdiffrast), Hunyuan3D, SF3D. Steps: clean input image (Blender render / crop / FLUX) → private Kaggle dataset → T4 kernel → `post_blender.py` (≤ 10k tris, 1 texture, studs scale, bottom-centre origin) → `upload.py` to the group → Studio comparison as `Workspace.AI3DTest`. Never wire into the game without the owner. For blocky props try Studio's `generate_procedural_model` first and scan the scripts it inserts. |
| **Scripts** | `scripts\make_input.py`, `gen_image.py`, `kaggle_run.py`, `post_blender.py`, `upload.py`, `kaggle_kernel\` |
| **Game** | all (proven on the Egg VS Egg mascot, 2026-10-10) |
| **Path** | `…\skills\roblox-3d-pipeline\` |

## General skills

### graphify
| | |
|---|---|
| **Purpose** | Turn a folder (code, docs, images, video) into a knowledge graph with communities, an audit trail, HTML / JSON / GRAPH_REPORT.md. |
| **When** | Any codebase or architecture question, especially when `graphify-out/` exists (query it first). |
| **Key commands** | `/graphify <path>`, `--update`, `--obsidian`, `graphify query "<question>" [--budget N]`, `graphify explain "<symbol>"`, `--watch`, `--mcp`. References: `add-watch`, `exports`, `extraction-spec`, `github-and-merge`, `hooks`, `query`, `transcribe`, `update`. |
| **Swoozy notes** | Vault graph in `graphify-out/`; set `PYTHONIOENCODING=utf-8`. UFO uses `local\graphify_luau.py` instead of `graphify update` (Lua parser fails on typed Luau). Run `graphify update` on the vault only when no other chat is running one. |
| **Game** | all |
| **Path** | `…\skills\graphify\` |

### impeccable
| | |
|---|---|
| **Purpose** | Design, critique, audit, polish or harden a frontend interface (web and native). |
| **When** | UI polish work; the Roblox skills list it for UI ("impeccable/frontend-design for UI"). |
| **Key rules** | Run `scripts/impeccable context` once per session (Windows: `impeccable.cmd`); load the sub-command's reference; read `reference/craft-floor.md` before any UI edit. "The brief wins"; refinement preserves, redesign replaces. Modes: Persuade, Operate, Read, Experience. |
| **Game** | all (UI) — **UNVERIFIED** how much it applies to Roblox GUIs vs web |
| **Path** | `…\skills\impeccable\` (v4.7.0, Apache 2.0) |

### frontend-design (junction)
| | |
|---|---|
| **Purpose** | Distinctive, intentional visual design for new or reshaped UI; avoids templated defaults. |
| **When** | Building new UI with an aesthetic direction. |
| **Key rules** | Ground it in the subject; plan a token system (4-6 colours, 2+ type roles, layout, one signature) and critique it before coding; the brief's own words win. |
| **Game** | all (UI) |
| **Path** | `…\skills\frontend-design` → `C:\Users\<user>\.agents\skills\frontend-design` |

### code-review (junction)
| | |
|---|---|
| **Purpose** | Review changes since a fixed point on two axes: Standards and Spec, in parallel sub-agents. |
| **When** | Review a branch, PR, WIP changes, "review since X". |
| **Key rules** | Pin and verify the fixed point (`git diff <ref>...HEAD`); find the spec (issue refs, path, docs); repo standards override the built-in Fowler smell baseline. |
| **Game** | all |
| **Path** | `…\skills\code-review` → `C:\Users\<user>\.agents\skills\code-review` |

### tdd (junction)
| | |
|---|---|
| **Purpose** | Test-driven development: red → green, one vertical slice at a time. |
| **When** | Build features or fix bugs test-first. |
| **Key rules** | Test behaviour at agreed seams, not internals; no tautological tests; refactoring belongs to review, not the loop. |
| **Game** | all (fits the Lune pure-logic suites) |
| **Path** | `…\skills\tdd` → `C:\Users\<user>\.agents\skills\tdd` |

### python-testing-patterns (junction)
| | |
|---|---|
| **Purpose** | pytest strategies: fixtures, mocking, parameterization, AAA structure. |
| **When** | Writing Python tests (e.g. for the vault's Python tools). |
| **Game** | all |
| **Path** | `…\skills\python-testing-patterns` → `C:\Users\<user>\.agents\skills\python-testing-patterns` |

---

## Quick picker

| You need to… | Load |
|---|---|
| Do anything in a Roblox game | `roblox-game-studio` (+ the game skill) |
| Start a new game | `swoozy-game-template` |
| Compare with the game we copy | `reference-game-copy` |
| Let several agents share Studio | `studio-agent-coordination` |
| Check phones / tablets / PC UI | `roblox-ui-checker` |
| Check a map | `roblox-map-checker` |
| Build or restyle a map piece | `roblox-world-builder` |
| Get a 3D model from a picture | `roblox-3d-pipeline` |
| Find where something is in code or vault | `graphify` |
| Review a diff | `code-review` |

> [!note] Plugins mentioned in the vault but not in this folder
> `roblox-dev` (incl. `roblox-dev:roblox-reviewer`), `superpowers`, `ponytail`, `design`, `skill-creator` are plugins, not folders here (Claude Toolbox and Future Games, How Claude Works). They are not indexed in this note.

**Count:** 16 skills (12 local folders + 4 junctions). Keep this note in sync when a skill is added or renamed; skills themselves should get a dated line when the owner corrects something.

#reference #tool
