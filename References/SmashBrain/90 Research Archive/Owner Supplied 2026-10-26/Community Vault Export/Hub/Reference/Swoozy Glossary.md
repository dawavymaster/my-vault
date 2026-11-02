> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: reference
game: all
tags: [reference]
updated: 2026-10-21
status: active
sources:
  - "UFO for Eggs: CLAUDE_PROMPT, DECISIONS, LOOP_PROMPT, HANDOFF 2026-10-21, OWNER_OVERHAUL_2026-10-17, OWNER_FEEDBACK_2026-10-17b/18, audits/*"
  - ".tools/UFOForEggs/AGENT_BRIEF.md, .tools/*.ps1 and hooks"
  - "skills: swoozy-game-template, studio-agent-coordination, ufo-for-eggs-dev (+ pitfalls), reference-game-copy"
  - "Design Rules, Studio/Seats, Grok Bot Studio, MTH Ball Knowledge, Claude Technical Notes"
---
# Swoozy Glossary

Studio jargon, codenames and abbreviations used across the Swoozy Games vault, A to Z. Each row says what it means, which game it belongs to, where it comes from, and where to read more.

> [!info] Generic Roblox words live elsewhere
> Words like Anchored, CCU, D1/D7, DataStore, PTR, ProximityPrompt, MaterialVariant or Developer Product are in the Roblox Dev Glossary. This note only covers words **this studio** made up or uses in its own way. Hub: [[Swoozy HQ]] · Process: [[Agent Team and Loop Workflow]] · Tools: [[Tools and Scripts]].

> [!tip] Reading the "Game" column
> **all** = studio-wide. UFO = [[UFO for Eggs Hub]], EvE = [[Egg VS Egg Hub]], SFE = [[Stack For Eggs Hub]], Anime = [[+1 Anime Awakening Hub]], Nest = [[Build a Nest Hub]].

## Symbols and numbers

| Term | Meaning | Game | Source | Link |
|---|---|---|---|---|
| `_Studio` stores | Every DataStore / OrderedDataStore / MessagingService / MemoryStore name has a `_Studio` twin, so Studio tests never touch live player data (e.g. `BuildANest_Studio_v2`, `UFOForEggs_Studio_*`). Checked again before every publish. | all | swoozy-game-template; Build a Nest playbook; ufo pitfalls | [[Receipts and Security Model]], [[Swoozy Template Architecture]] |
| `8766` (install server) | The local port Claude serves `.tools` on (`python -m http.server 8766 --bind 127.0.0.1`) so `Install.luau` / builders can fetch files into Studio. | all | Claude Technical Notes (2026-10-02) | [[Tools and Scripts#1. Studio control (open, park, save, capture, install)]] |
| "okay, done, ok" | The exact final reply the owner asked for once everything is truly done and verified. | UFO | OWNER_OVERHAUL_2026-10-17 item 18 | [[Owner Rulings Index]] |

## A

| Term | Meaning | Game | Source | Link |
|---|---|---|---|---|
| Act / Act kinds | The one client → server remote (`<Prefix>Remotes.Act`) and its named request types. UFO game kinds: `TrainStart, TrainStop, Board, StopTiming, PlaceEgg, Upgrade, Resync` (2026-10-15 list). An unknown kind = drop + log (was auto-ban; admin ban only after 3 strikes since the 2026-10-18 review). | template games, UFO | ufo-for-eggs-dev §3; STATUS 2026-10-18 security seat | [[Swoozy Template Architecture]], [[UFO Run State Machine]] |
| Admin Abuse (Saturday) | Weekly live event: Saturday 18:00-19:00 UTC, 3x Luck + one Cash Rain per player; Discord reminders by `discord_admin_abuse.py`. Catch a Crab dropped it ("I dont like it", 2026-10-04). | Nest (Crab: removed) | Design Rules 2026-10-03 | [[Tools and Scripts#6. Discord and community]] |
| AGENT_BRIEF.md | One-screen rules every subagent of a game follows (graphify first, owned files, checks, lock, save, honesty, harness verbs). Prompts point to it instead of repeating rules. | UFO, EvE, template games | `.tools\UFOForEggs\AGENT_BRIEF.md`; studio-agent-coordination | [[Agent Team and Loop Workflow#3. Dispatching subagents]] |
| `allow_publish` | Marker file `.tools\hooks\allow_publish`. While it exists, the `no_publish.py` hook lets a publish through. Created only on the owner's word, deleted right after. | all | `hooks\no_publish.py`; Claude Technical Notes | [[Agent Team and Loop Workflow#8. Publish rules]] |
| Attribute bridge | Testing through attributes when the MCP thread can't `require` modules: set `ServerStorage.RunTests`, poll `TestResult`. | Anime | anime-awakening-dev §3 | [[+1 Anime Awakening Hub]] |
| ASSUMED / VERIFIED / UNVERIFIED | Required honesty labels on every result. VERIFIED needs "how"; unbuilt ideas go to `IDEAS_BACKLOG.md`. | all (UFO strict) | ufo-for-eggs-dev §1; AGENT_BRIEF | [[Agent Team and Loop Workflow#7. Vault logging duties]] |

## B

| Term | Meaning | Game | Source | Link |
|---|---|---|---|---|
| B13 | The second admin besides the owner, listed in `C.Admins`. | all | Design Rules; swoozy-game-template | [[Receipts and Security Model]] |
| BAKZ | Short for the reference game *Build and Kill Zombies* (Build a Nest's look: lime 4x4 checker grass, studs, roll → buy → build). | Nest | Design Rules 2026-10-02/03 | [[Build a Nest Hub]] |
| bang | The Grok Bot "orchestra" that routes work and writes to the vault; wrote Seats on 2026-10-02. | all | Grok Bot Studio, Seats | [[Agent Team and Loop Workflow#1. Three kinds of "seat"]] |
| Breaker | The QA / exploit seat that tries to break HUD, UI, gameplay and store (owner order 2026-10-17). Reports e.g. "Breaker R7 2026-10-18". | UFO | DECISIONS 2026-10-17; Breaker R7 2026-10-18 | [[Agent Team and Loop Workflow]] |
| BvB | *Ball VS Ball*, the Roblox game Egg VS Egg copies ("literally bvb but with eggs, just copy", 2026-10-10). | EvE | Design Rules; reference-game-copy | Ball VS Ball Research, [[Egg VS Egg Hub]] |

## C

| Term | Meaning | Game | Source | Link |
|---|---|---|---|---|
| `C.Features` | Config switches that keep template extras (Rewards, Shop, Social, Trade…) installed but OFF until their phase gate + owner OK. | UFO, template games | ufo-for-eggs-dev §3 | [[Swoozy Template Architecture]] |
| Cash (vs Coins) | UFO shows the currency as "Cash" (`C.CashName`) while the save key stays `Coins`. | UFO | ufo-for-eggs-dev §3 | [[UFO for Eggs Hub]] |
| CHECK PASS | The line `local\check.ps1` prints when Lune tests + lint pass. Required before any Studio install. | UFO, EvE, SFE | `local\check.ps1` headers | [[Tools and Scripts#8. Tests and local CI (no Studio)]] |
| (Claude, rule) | Tag on a DECISIONS entry Claude decided itself, naming the rule used: "(Claude, fit)", "(Claude, TAE)", "(Claude, simplest)", "(Claude, copy reference)". | UFO | LOOP_PROMPT §3, §10 | DECISIONS |
| CONFLICTS.md | Rulings between the master prompt, the design doc and the template: "template wins plumbing, master prompt wins design + numbers". | UFO | ufo-for-eggs-dev §2 | CONFLICTS |
| CONTRACT.md | Per-game file of APIs, names, Act/Fx kinds, world tree, selftest table, install paths. Written before any parallel agent starts; later changes go in dated `## CHANGES` sections. | template games | swoozy-game-template §4 | [[Swoozy Template Architecture]] |
| Coordinator / lead dev | The main Claude chat that runs the loop, dispatches seats, rules on agent questions and relays to the owner. | all | LOOP_PROMPT; DECISIONS "(coordinator)" entries | [[Agent Team and Loop Workflow]] |

## D – F

| Term | Meaning | Game | Source | Link |
|---|---|---|---|---|
| D-xx | Numbered decision rows in UFO's decision table (e.g. D-01 concept approved 2026-10-12, D-11 StreamingEnabled off for the slice). | UFO | DECISIONS | [[Owner Rulings Index]] |
| EvE | *Egg VS Egg*, the Swoozy game that copies BvB with eggs; its `.tools\EggVsEgg\` code is the template source and **read-only** for other games. Prefix `Egg` (e.g. "EVE - …" image names). | EvE | swoozy-game-template; reference images naming | [[Egg VS Egg Hub]] |
| `F.transition` | The only function allowed to write a UFO run's state; the server decides everything. | UFO | ufo-for-eggs-dev §3 | [[UFO Run State Machine]] |
| FB_xx | Numbered owner feedback images / items (FB_26 … FB_60), e.g. FB_52 = the animal style reference. Files under `Reference Images\UFO for Eggs\owner\feedback_*`. | UFO | OWNER_FEEDBACK_2026-10-17b, OWNER_FEEDBACK_2026-10-18 | Owner Feedback Tracker 2026-10-17 |
| FIX_ROUND_<date> | A fix plan table grouped by file ownership, written after an audit round; leftovers carry into the next one. | UFO | LOOP_PROMPT §1, §5 | FIX_ROUND_2026-10-17 |
| Fit rule | Owner 2026-10-17: copy Throw an Egg where it fits the UFO game; adapt or keep ours where it doesn't. Each audit row gets a "fits our game?" call. | UFO | LOOP_PROMPT §10 | [[Owner Rulings Index#Copying references]] |
| Free Icon Pack 1st / 2nd Outline | The owner's icon pack (v3.1). Build a Nest uses "1st Outline 256px"; Egg VS Egg and UFO use "2nd Outline 256px". Missing icons are drawn in the identical style. | all | Design Rules | [[Owner Rulings Index#UI look]] |

## G – L

| Term | Meaning | Game | Source | Link |
|---|---|---|---|---|
| Gate (integration / phase gate) | A VERIFIED end-to-end pass (install, kid playthrough, 2-player, checkers 0 HIGH, fresh selftest) that unlocks the next phase item. | UFO | LOOP_PROMPT §4, §6 | [[Agent Team and Loop Workflow#2. One loop iteration]] |
| graphify | Knowledge-graph tool over the vault and code (`graphify query "…"`, `graphify explain "<symbol>"`). Query it before reading big files. UFO rebuilds with `local\graphify_luau.py` because graphify's Lua parser breaks on Luau. | all | How Claude Works; AGENT_BRIEF; skill `graphify` | [[Skills Index#graphify]] |
| H / M / L ids (H1, M6, L23…) | Finding ids from "Code Review Full 2026-10-18": High / Medium / Low + number. Seats and audits are named after them ("M6/L23 seat", "M6 Push Audit"). | UFO | Code Review Full 2026-10-18 | M6 Push Audit 2026-10-18 |
| Honkzilla | The original zone-1 guardian (a goofy goose with a scarf) in the master prompt. Moved to the backlog on 2026-10-17 when Zorblax replaced it. | UFO | CLAUDE_PROMPT; DECISIONS 2026-10-17 | [[UFO for Eggs Hub]] |
| Install.luau | Per-game installer pasted into Studio Edit: compile-checks all files, then replaces them over port 8766. | template games | swoozy-game-template §7 | [[Tools and Scripts]] |
| Integrator | The one seat that installs everyone's work, fixes integration bugs, runs the selftest and commits. Holds the lock. | UFO | LOOP_PROMPT §9 | [[Agent Team and Loop Workflow]] |
| Kid playtester | Seat that plays a fresh profile "like a 9-year-old with a stopwatch" and reports confusion by the second. | UFO | LOOP_PROMPT §9 | [[Agent Team and Loop Workflow]] |
| Loop seam | `<Prefix>LoopServer.luau` + `<Prefix>Loop.luau`: where a new game's own fun goes on top of the template. | template games | swoozy-game-template §5 | [[Swoozy Template Architecture]] |

## M – O

| Term | Meaning | Game | Source | Link |
|---|---|---|---|---|
| M6 | Two meanings: (1) **Code Review finding Medium 6** = the 30 s full State push, fixed as change-driven pushes ("M6 Push Audit"); (2) **milestone M6** in the master prompt's build table (duplicate plots 2-6, crescent layout check). Context tells which. | UFO | M6 Push Audit 2026-10-18; MASTER_PROMPT_FULL milestone table | Code Review Full 2026-10-18 |
| MASTER_PROMPT_FULL / MASTER_DIGEST | The owner's 400 KB UFO spec and its digest. Read the digest, then one Part by line range; never the whole file. | UFO | ufo-for-eggs-dev §1-2 | MASTER_DIGEST |
| MCP | Model Context Protocol tool servers Claude drives: the **Roblox Studio MCP** (execute_luau, start_stop_play, screen_capture, character_navigation, script_grep…) and the **Blender MCP**. | all | Claude Toolbox and Future Games; Claude Technical Notes | Studio Workflow and Tools |
| MTH | A studio (Jay + Paxton, MTH Discord) whose second-hand "ball knowledge" the owner pasted 2026-10-16 (retention, PTR, metrics). Their targets, not universal facts. | all | MTH Ball Knowledge | — |
| OVH_xx | The 25 owner overhaul images (OVH_01 … OVH_25) sent 2026-10-17. | UFO | OWNER_OVERHAUL_2026-10-17 | [[Owner Rulings Index]] |
| OwnerReference | `ServerStorage.OwnerReference`: the owner's guard models whose sounds cause "not authorized" console warnings. Deleting it before publish needs the owner's OK. | UFO | HANDOFF 2026-10-21; ufo pitfalls 2026-10-16 | — |

## P – R

| Term | Meaning | Game | Source | Link |
|---|---|---|---|---|
| Pip Pasture / Planet Pip | Master-prompt naming: zone 1 "Pip Pasture" on Planet Pip (first zone list: Pip Pasture → Forest → Desert → Frozen → Dino). | UFO | CLAUDE_PROMPT; CONFLICTS | [[UFO for Eggs Hub]] |
| Plug-in (server / client) | Template module shape: server `return function(ctx)` under `<Prefix>Server`; client `return function(U, H)` under `<Prefix>Client`. Every new act needs `H.<Kind>` + `F.cooldown`, every rule a selftest. | template games | swoozy-game-template | [[Swoozy Template Architecture]] |
| R-rounds (R4, R5 … R14) | Numbered audit / fix / playtest rounds: "TAE Compare R6 … R14", "Playtest R5", "Breaker R7", "R4 Juice". Egg VS Egg used "round 6 … round 13" the same way. | UFO, EvE | `UFO for Eggs\audits\*`; BvB Copy Audit notes | [[Agent Team and Loop Workflow#2. One loop iteration]] |
| RC (RC3, RC Checklist) | Release-candidate pass and its checklist before launch. | UFO | HANDOFF 2026-10-21; `RC Checklist 2026-10-19.md` | — |

## S

| Term | Meaning | Game | Source | Link |
|---|---|---|---|---|
| SAE | *Steal An Egg*, the reference for UFO's look and plots from 2026-10-15; secondary to TAE since 2026-10-16. | UFO | DECISIONS 2026-10-15/16 | Steal An Egg Research |
| Safe Zone | TAE-style launch-zone floor marking: shield icon + "Safe Zone" text + a glowing segmented line moving right (OVH_09). | UFO | OWNER_OVERHAUL_2026-10-17 | — |
| Seats | Three meanings: Studio spec seats (Seats, 2026-10-02), the Grok Bot team, and Claude subagent seats in the loop (LOOP_PROMPT §9). | all | Seats, Grok Bot Studio, LOOP_PROMPT | [[Agent Team and Loop Workflow#1. Three kinds of "seat"]] |
| selftest | In-game test suite run in a fresh Play session: `ServerStorage.<Prefix>Test:Invoke("selftest")` → `PASS n` (UFO last PASS 651). Every rule gets a check in its plug-in's `F.selftests`. | template games | swoozy-game-template §7; HANDOFF 2026-10-21 | [[Tools and Scripts#8. Tests and local CI (no Studio)]] |
| Slice (vertical slice) | UFO's first build scope: 1 plot of 6, Farm strip to 600 studs, Honkzilla, Wobblechick. | UFO | `BUILD_TASKS.md` title; ufo-for-eggs-dev §5 | [[UFO for Eggs Hub]] |
| `studio.lock` / `studio.next` | Lock file in a game's code folder that says which seat holds Studio (`<seat> <ISO time>`); stale after 10 min. `studio.next` names the only seat allowed to take it next (2026-10-18). | all | studio-agent-coordination; AGENT_BRIEF | [[Agent Team and Loop Workflow#4. studio.lock protocol]] |
| Studs / StudsChecker / StudsCheck8 / StudsCheck16 / UfoBrick / AnimalStud | The owner's stud-texture MaterialVariants: "Studs" (1 stud per tile) and "StudsChecker" (8 per tile); baked checker variants StudsCheck16 (floors/walls) and StudsCheck8 (props, 4-stud cells); "UfoBrick" for animals; "AnimalStud" owner-approved animal texture. | UFO (Studs: all) | DECISIONS 2026-10-15/17/18; OWNER_OVERHAUL_2026-10-17 | [[Owner Rulings Index#UI look]] |
| Swoozy Games | The owner's Roblox group / studio. Games: +1 Anime Awakening, Build a Nest, Catch a Crab, Roll a Lumberjack, Egg VS Egg, Stack For Eggs, Touchdown Valley, UFO for Eggs. | all | swoozy-game-template; `.tools` folders | [[Swoozy HQ]] |

## T – Z

| Term | Meaning | Game | Source | Link |
|---|---|---|---|---|
| T-xxx | Test rows in UFO's `TEST_CHECKLIST.md`; marked VERIFIED only with evidence. | UFO | ufo-for-eggs-dev §2 | TEST_CHECKLIST |
| TAE | *Throw an Egg* ("[🦈] Throw An Egg!"). Copied 1:1 by Stack For Eggs (2026-10-11); the MAIN reference for everything in UFO since 2026-10-16. Note: the vault once mixed up two different Throw an Egg games (tsunami vs animal-chase), see pitfalls 2026-10-15. | SFE, UFO | Design Rules; DECISIONS; ufo pitfalls | Throw an Egg Research |
| TAEMAP_* | Frame files of TAE's map used by map/look audits. | UFO | LOOP_PROMPT §5 | — |
| Tsunami (chase) | TAE's chasing wave. Owner 2026-10-19: UFO's guardian must work "like the tsunami in TAE": instant start, chases, catches on contact, sends you back to your plot. | UFO | DECISIONS 2026-10-19 | [[UFO Run State Machine]] |
| Two-lock admin | Admin powers need two server-side checks (`C.Admins` + a server list); the UI is never the security. | all | Design Rules; swoozy-game-template | [[Receipts and Security Model]] |
| UfoFreshTest | Workspace attribute; when TRUE every Studio Play gets a fresh DataStore scope (tutorial test mode). Must be TRUE whenever you save or release the lock; turned OFF only at publish time. Studio-gated. | UFO | AGENT_BRIEF (owner order 2026-10-19); HANDOFF 2026-10-21 | [[Agent Team and Loop Workflow#8. Publish rules]] |
| UfoTest | `ServerStorage.UfoTest` BindableFunction (Studio only): `selftest`, `vis` harness verbs (`tutdone`, `money:<n>`, `event:off`…), `act` seam for fuzzing. | UFO | AGENT_BRIEF; `system_test_c_fuzz.luau` | [[Tools and Scripts]] |
| V<n>_* | Version / integration-pass prefixes on screenshots and builds (V15_ shots, V68m builder, V90_ shots). | UFO | Owner Feedback Tracker 2026-10-17; HANDOFF 2026-10-21 | — |
| Wobblechick | The first UFO animal (a chick) in the master prompt's slice; still one of the 90 species after the 2026-10-18 restyle. | UFO | CLAUDE_PROMPT; Animal Restyle 2026-10-18 | [[UFO for Eggs Hub]] |
| Zorblax | The alien guardian built from the game icon (zone 1 from 2026-10-17, part-built + Open Cloud mesh). Moved to a new alien zone 9 after Sugarpop Land on 2026-10-19; the Farm got a rooster guardian. | UFO | DECISIONS 2026-10-17, 2026-10-19 | [[UFO for Eggs Hub]] |

---

**Count:** 63 terms. Spot an unknown word in a note? Add a row here with its source and date.

#reference
