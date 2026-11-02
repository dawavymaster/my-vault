> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: process
game: all
tags: [process, game/ufo-for-eggs, game/egg-vs-egg, game/stack-for-eggs]
updated: 2026-10-21
status: active
sources:
  - "UFO for Eggs/LOOP_PROMPT.md (2026-10-16, seats §9-12 added 2026-10-17)"
  - "UFO for Eggs/HANDOFF 2026-10-21.md"
  - ".tools/UFOForEggs/AGENT_BRIEF.md"
  - "skills: roblox-game-studio, studio-agent-coordination, ufo-for-eggs-dev (+ references/workflow.md, pitfalls.md), swoozy-game-template, reference-game-copy"
  - "Studio/Seats.md (2026-10-02), Grok Bot Studio.md, Claude Context.md, How Claude Works.md"
---
# Agent Team and Loop Workflow

How Swoozy Games builds with Claude: who does what, how one `/loop` iteration runs, how agents share one Roblox Studio safely, and what has to be logged. The UFO for Eggs loop is the most complete version, so it is the worked example; the general rules come from the skills and apply to every game. Hub: [[Swoozy HQ]] · Tools: [[Tools and Scripts]] · Words: [[Swoozy Glossary]] · Rulings: [[Owner Rulings Index]].

> [!abstract] The whole thing in five lines
> 1. **Claude writes all code and builds the maps; the owner plays, judges and publishes** (CLAUDE_PROMPT, `ufo-for-eggs-dev`).
> 2. A lead (coordinator) splits work **by file ownership** and dispatches subagents into **seats**.
> 3. Every `.luau` edit passes `local\check.ps1`; only **one** Studio seat at a time, holding `studio.lock`.
> 4. Install (Edit) → selftest (fresh Play) → checkers → **save**. **Never publish** without the owner's word.
> 5. Every decision, lesson and result goes into the vault the same day.

---

## 1. Three kinds of "seat"

The word *seat* means three different things in this vault. Don't mix them.

| Kind | Who | Writes code? | Where defined |
|---|---|---|---|
| **Studio spec seats** (Trend Scout, Economy Lead, QA Lead, UI Lead, …) | Grok Bot teammates / spec writers, set up 2026-10-02 | No. "Claude still writes and assembles all game code. These seats write specs only." | Seats and `Studio\*.md` (e.g. QA Lead, UI Lead, World Lead) |
| **Grok Bot team** (Trend Scout, Patch Writer, Thumbnail Coach, Playtest Triage, Analytics Watcher, LiveOps Planner, Monetization Coach, bang) | Grok bots in the "Roblox Fans" / "Roblox Ops" rooms | No: research, copy, thumbs, analytics, LiveOps | Grok Bot Studio, Trend Scout |
| **Claude subagent seats** (coder, integrator, kid playtester, breaker, …) | Claude subagents dispatched by the lead in a `/loop` | Yes (coders, builders, integrator) | LOOP_PROMPT §9, below |

> [!note] Precedence when sources disagree (agreed 2026-10-02, Grok Bot Studio)
> 1. The owner's decisions (Design Rules, Game Dev Playbook, Monetization prices). 2. Game facts in the vault (Changelog, technical notes, test results). 3. General research (Growth, Trend Scout, Ideas, Roblox Dev) = advice, not rules. Claude checks bot findings before building them in.

> [!tip] Token rule from Seats
> "Do not wake the whole studio for one idea. Ping the seats that job needs." Spec seats don't invent stats; extra agents are generalists, use a few, not all 30 (Claude Context).

### Claude subagent seats (owner 2026-10-17: "use them every round")

| Seat | Does | Touches Studio? | Model (owner 2026-10-17) |
|---|---|---|---|
| Reference analyst | Video/frame study of Throw an Egg (and same-style games); writes specs | no | Sonnet |
| Comparison auditor (x3-4) | Ranked gap tables vs Throw an Egg per area (map, menus, systems, run, pets, onboarding) | no | Sonnet |
| Designer | Turns gaps + owner orders into build-ready specs (numbers go to TUNING) | no | Opus |
| Coder - server | Plug-in logic, security, selftests | no | Opus |
| Coder - client/UI | HUD, windows, effects, tutorial | no | Opus |
| Coder - config/economy | Config, sims, pacing | no | Opus |
| World builder | Map via `UfoWorldBuilder` in Edit | **yes (lock)** | Opus |
| Modeler | `UfoModelBuilder` models in the owner's style | **yes (lock)** | Opus |
| Integrator | Installs everything, fixes integration bugs, selftest, commit | **yes (lock)** | Opus |
| Kid playtester | Fresh profile, plays like a 9-year-old with a stopwatch, reports confusion/boredom/bugs by second | **yes (lock, after integrator)** | Sonnet (reports) |
| QA / exploit tester ("Breaker") | Hostile payloads, edge cases, 2-player checks; tries to break HUD, UI, gameplay and store (owner 2026-10-17) | **yes (lock)** | — |
| UI checker | `roblox-ui-checker` on all devices | **yes (lock)** | Sonnet |
| Security / perf reviewer | `roblox-dev:roblox-reviewer` + budgets | no | Opus |

Source: LOOP_PROMPT §9 and §12. Haiku is for tiny lookups only. Older history: 2026-10-10 the owner asked for more usage headroom ("sonnet subagents, AGENT_BRIEF.md, <=3 agents", 2026-10-10); the same day `studio-agent-coordination` records "Opus 5.5 for quality"; 2026-10-17 settled on the per-seat split above.

> [!example] Round shape (LOOP_PROMPT §9)
> analysts + auditors (parallel, no Studio) → designer → coders (parallel by file) → world builder / modeler (one at a time) → integrator → kid playtester + QA + UI checker → owner screenshots → next round.

---

## 2. One loop iteration

Start command (from HANDOFF 2026-10-21):
`/loop Follow C:\Users\<user>\Notes\Roblox\UFO for Eggs\LOOP_PROMPT.md exactly - one iteration per wake. Keep comparing to Throw an Egg every round and fill all team seats (§9).`

```mermaid
flowchart TD
  W["Wake: timer or agent finished"] --> S0["§0 Load skills once:<br/>roblox-game-studio + ufo-for-eggs-dev"]
  S0 --> CR{"Crash check:<br/>git status / log, studio.lock age,<br/>dead agents?"}
  CR -->|"agent died"| RES["Resume it by SendMessage<br/>(same id), never restart from zero"]
  CR -->|"ok"| R{"Woken by an agent report?"}
  RES --> R
  R -->|"yes"| REP["§3 Read report fully.<br/>Decisions to DECISIONS.md,<br/>leftovers to FIX_ROUND,<br/>lessons to pitfalls + Lessons Learned"]
  R -->|"no (timer)"| PICK
  REP --> PICK["§1 Pick work, in order:<br/>1 owner's newest orders<br/>2 integration 'still broken' list<br/>3 FIX_ROUND leftovers, audits not DONE<br/>4 GAPS.md"]
  PICK --> EMPTY{"Anything left?"}
  EMPTY -->|"no, or every 3rd round"| AUD["§5 Audit round:<br/>reference-game-copy,<br/>parallel read-only auditors"]
  AUD --> FR["Write next FIX_ROUND_date.md<br/>(table by file ownership)"]
  EMPTY -->|"yes"| GRP["Group rows by FILE OWNERSHIP"]
  FR --> GRP
  GRP --> DIS["§2 Dispatch: up to ~7 file agents<br/>+ exactly ONE Studio agent"]
  DIS --> GATE{"Fix round finished?"}
  GATE -->|"yes"| INT["§4 Integration gate:<br/>install, full kid playthrough,<br/>2-player, UI + map checkers 0 HIGH,<br/>fresh selftest, save, commit"]
  GATE -->|"no"| END
  INT --> END["§8 One STATUS.md line,<br/>schedule next wake (1800 s fallback),<br/>reply 1 line (2-5 if something landed)"]
```

> [!important] Questions inside agent reports (LOOP_PROMPT §3, owner 2026-10-18)
> The lead answers them itself: copy the reference game; else the master prompt; else the safest/simplest option. The ruling is logged in DECISIONS as "(Claude, <rule used>)". Only money, accounts, publishing, Creator Hub clicks or owner-made assets go to the owner, batched (≤ 5, each with a default).

### Phase gates (never skip, LOOP_PROMPT §6)
1. Core loop polish + look → 2. Content depth (zones, animals, guardians, eggs) → 3. Juice (owner sounds) → 4. Retention ON → 5. Multiplayer polish + phone performance → 6. Monetization (approved list; owner creates products) → 7. Launch prep — publish **only on the owner's word**. Only a VERIFIED integration gate unlocks the next phase.

---

## 3. Dispatching subagents

> [!quote] Prompt template (`ufo-for-eggs-dev/references/workflow.md`)
> ```
> Follow C:\Users\<user>\Notes\Roblox\.tools\UFOForEggs\AGENT_BRIEF.md.
> Task: <one or two sentences + acceptance>.
> You own: <files>. Forbidden: <files>. Studio: no | yes (you hold studio.lock).
> ```

| Rule | Source |
|---|---|
| Split by **file ownership** so agents never share a file; shared core files get small local edits only, re-read right before each edit. | swoozy-game-template §5, AGENT_BRIEF |
| **File agents never touch Studio.** One integration agent holds the lock. ~3 Studio-adjacent agents is the safe limit on this PC (more crashes Studio). | studio-agent-coordination, Claude Toolbox and Future Games |
| Since 2026-10-16 prompts are **hyper-detailed**: role, skills to load, files to read, exact items with file:line + fix, owned + forbidden files, "done when" (check PASS, selftests added, commit own files, one STATUS line), report ≤ 250 words. Point to spec files; never paste them. Never read `MASTER_PROMPT_FULL.md` whole (400 KB). | LOOP_PROMPT §2, ufo-for-eggs-dev |
| When an agent reports new API names / config keys / Fx kinds, **forward them at once** to agents still coding against them. "Name mismatches are the #1 integration bug." | LOOP_PROMPT §2 |
| Agent replies: 3 short lines (file agents) / short report back to the lead, who relays 2-5 plain lines to the owner. | studio-agent-coordination, HANDOFF 2026-10-21 |
| A dead agent (PC restart, usage limit): resume with SendMessage. After a session restart old ids can't be resumed ("No transcript found"): start a takeover agent from `git diff` of uncommitted files. That is why agents **commit after every passing step**. | ufo-for-eggs-dev pitfalls (2026-10-17) |
| Shared files (Install, UfoConfig, UfoServer, UfoPlotServer, UfoRun, UfoHud): never wait for a clean tree; commit only your hunks (`git diff FILE > my.patch`, cut it down, `git apply --cached`, commit). | AGENT_BRIEF (coordinator 2026-10-19) |
| Commit messages end with `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`. Local git, no remote, no push. | workflow.md §8 |
| Another agent's half-finished edit fails the checks: don't "fix" their file; install only yours and report it. | studio-agent-coordination |

---

## 4. studio.lock protocol

`studio.lock` lives in the game's code folder (e.g. `.tools\UFOForEggs\studio.lock`), content `<seat or task> <ISO time>`. Since 2026-10-18 there is also `studio.next`: when it exists, only the seat named in it may take the lock next.

```mermaid
sequenceDiagram
  autonumber
  participant A as Seat A (integrator)
  participant L as studio.lock and studio.next
  participant S as Roblox Studio
  participant B as Seat B (UI checker)
  A->>L: Atomic create (New-Item fails if it exists)
  L-->>A: Created with text integrator 2026-10-20T16.33
  B->>L: Try create
  L-->>B: Exists and fresh (under 10 min) so wait
  Note over B: Never stop or ask. Arm a background watch<br/>and do file-side work meanwhile
  A->>S: Stop Play, install in EDIT, Play, selftest, checks
  loop every minute
    A->>L: Touch the file (keep it fresh)
  end
  A->>S: Stop Play, UfoFreshTest TRUE, SaveStudio.ps1
  A->>L: Delete lock (even after a failure)
  B->>L: Atomic create (free, or stale over 10 min)
  L-->>B: Created
  B->>S: Device sweep (one Play per device)
  B->>L: Delete lock
```

> [!warning] Lock rules (studio-agent-coordination, workflow.md §4, AGENT_BRIEF)
> - Take it only when **absent or older than 10 minutes** (check LastWriteTime). A lock left by a dead session is stale after 10 min; take over atomically.
> - Turns are **≤ 8 minutes**; Play sessions **< 5 minutes**; always stop Play before installs, saves or handing over.
> - Never overwrite a fresh lock. Never screen-capture during someone else's playtest. Clear orphan locks.
> - A held lock is **never** a reason to stop or ask (coordinator 2026-10-18).

---

## 5. Install → test → save order

```mermaid
flowchart LR
  E["1 Edit owned files"] --> C["2 local/check.ps1<br/>CHECK PASS"]
  C --> L["3 Take studio.lock"]
  L --> SV["4 Serve .tools on<br/>127.0.0.1:8766"]
  SV --> I["5 Install.luau in EDIT<br/>(HttpEnabled off after)"]
  I --> P["6 Fresh Play:<br/>UfoTest selftest PASS"]
  P --> F["7 Play the feature<br/>like a player"]
  F --> K["8 Console clean;<br/>map / UI checker if touched"]
  K --> X["9 Stop Play,<br/>screenshots"]
  X --> SAVE["10 SaveStudio.ps1"]
  SAVE --> G["11 Commit own files,<br/>log, delete lock"]
```

| Step | Detail | Source |
|---|---|---|
| Local checks | `local\check.ps1` (also auto-run by the `post_luau.py` hook). VERIFIED-Lune only. | workflow.md §2 |
| Install | Edit mode only (Play installs fail silently). Partial installs (only your files) while others have work in progress; full install only when everyone is done. `Install.luau` does not rebuild UfoAssets models: run UfoModelBuilder after model changes. | studio-agent-coordination, AGENT_BRIEF |
| Selftest | `game.ServerStorage.UfoTest:Invoke("selftest")` in a **fresh** session (last PASS 651, HANDOFF 2026-10-21). Template games: `<Prefix>Test`. +1 Anime Awakening: attribute bridge (calctest 67 / selftest 340 / systemtest 33). | workflow.md §6, anime-awakening-dev |
| Player test | `character_navigation` always answers "Success": check the position yourself. Flights need real W key input. | roblox-map-checker, HANDOFF 2026-10-21 |
| Checkers | Map change → `roblox-map-checker`; HUD change → `roblox-ui-checker`. Since 2026-10-17 every gate sweeps iPhone SE / 480x320 / iPhone 14 / 16 Pro Max / iPad / 1080p / 4K + gamepad + touch + perf budget. | LOOP_PROMPT §11 |
| Save | `SaveStudio.ps1 "<title>"` after **every** good build / install / test, Play stopped. UFO: `UfoFreshTest` must be TRUE whenever you save or release the lock; never reset the owner's own profile. | AGENT_BRIEF (2026-10-19) |

---

## 6. Crash and black-viewport recovery

> [!bug] Symptom → fix (studio-agent-coordination, ufo-for-eggs-dev pitfalls, Lessons Learned)
> | Symptom | Fix |
> |---|---|
> | No Studio in `list_roblox_studios` | `OpenStudio.ps1 -PlaceId … -UniverseId … -TitleWord … [-Minimize]`, wait ~1 min, list again. The studio id changes after every restart. |
> | Black screenshots / black 3D viewport (HUD still draws) | Window is minimized. General rule: `StudioOffscreen.ps1 -TitleWord "<Title>"` (restore without focus, park off-screen). **UFO for Eggs:** Studio stays on screen; restore with ShowWindow(9) + MoveWindow 0,0 (AGENT_BRIEF). If still black, restart Studio only when nobody holds the lock. |
> | Blank or stale SurfaceGui / label in a capture | Capture again; read the label's `Text` via `execute_luau` before calling it a bug. |
> | Install server dead (curl not 200) | Restart `python -m http.server 8766 --bind 127.0.0.1` from `.tools`. |
> | Studio crashed | Unsaved work is lost: re-list studios and verify every recent change still exists before retrying (happened 2026-10-02). |
> | MCP thread capability-limited after a restart (can't `require` game modules or invoke the test hook) | Restart the Play session, or use the attribute bridge. |
> | Agent stopped by usage limit / app restart | Resume with SendMessage, telling it about stale locks and new Studio ids. |

---

## 7. Vault logging duties

> [!todo] After every task (roblox-game-studio §8, workflow.md §9, swoozy-game-template §10)
> - **Owner's request** → `Request History/<date>.md` (Request History).
> - **Owner decisions** → Design Rules (taste, all games) and the game's DECISIONS (dated; Claude rulings marked "(Claude, rule)").
> - **Surprises / mistakes** → Lessons Learned + `ufo-for-eggs-dev/references/pitfalls.md` (one dated line).
> - **What changed** → Changelog in plain words; game status → STATUS (one dated line: task, CHECK result, selftest numbers, VERIFIED/UNVERIFIED, screenshots, open items).
> - **Tests** → TEST_CHECKLIST rows flipped only with evidence. **Numbers** → TUNING first, then config. **Out of scope** → `IDEAS_BACKLOG.md`.
> - **New asset ids** → Asset IDs; **tools** → Claude Toolbox and Future Games and [[Tools and Scripts]].
> - Refresh graphify (UFO: `graphify_luau.py`; vault: `graphify update` when no other chat runs one).
> - Owner 2026-10-21: "The whole vault is the knowledge base": query graphify first, then the notes; grow it every round (Design Rules).

> [!check] Honesty labels
> Every result is **VERIFIED** (say how) / **UNVERIFIED** / **ASSUMED**. Never claim a test that didn't run (LOOP_PROMPT §7, AGENT_BRIEF).

---

## 8. Publish rules

> [!danger] Publishing is the owner's call
> - **Never publish** without the owner's explicit word. Enforced by the `no_publish.py` hook since 2026-10-10; `allow_publish` is created only after the owner says so and deleted right after (Claude Technical Notes).
> - Save ≠ publish: `SaveStudio.ps1` (Ctrl+S) makes a new version that is not live.
> - Before a publish (swoozy-game-template §9): selftest PASS in a fresh session, HttpEnabled off, product ids filled (`Id = 0` = "Soon"), Studio stores still `_Studio`, then confirm the version in Creator Hub and that privacy is unchanged.
> - UFO for Eggs extra steps (HANDOFF 2026-10-21): run `prepublish_check.luau`, turn **UfoFreshTest OFF**, save, publish, check version history; ask the owner about deleting `ServerStorage.OwnerReference` first. The owner said "Not yet".
> - History: up to 2026-10-05 Claude published Build a Nest / Catch a Crab / Roll a Lumberjack builds when the owner asked ("publish it when the review is done", 2026-10-03); from Egg VS Egg (2026-10-06, "saved (not published)") onward, the owner publishes or gives the word.

> [!failure] Never (LOOP_PROMPT §7, workflow.md §10, HANDOFF 2026-10-21)
> Publish · touch Lighting/Sky (unless that game's owner exception applies) · pull Studio onto the owner's screen where the game's rule says off-screen · run downloaded files · print/commit keys · create accounts or type passwords · make real purchases · sell escapes, flight speed (UFO: Robux is now an alternative price for Speed/Thrust steps, owner 2026-10-17) or zone unlocks · copy reference assets/scripts/names/numbers · edit `.tools\EggVsEgg\` from another game.

---

## Related
- [[Tools and Scripts]] · [[Skills Index]] · [[Owner Rulings Index]] · [[Swoozy Glossary]]
- Game hubs: [[UFO for Eggs Hub]] · [[Egg VS Egg Hub]] · [[Stack For Eggs Hub]] · [[+1 Anime Awakening Hub]] · [[Build a Nest Hub]]
- Systems: [[Swoozy Template Architecture]] · [[Receipts and Security Model]] · [[UFO Run State Machine]] · [[Bug and Fix Encyclopedia]]
- Source notes: LOOP_PROMPT · CLAUDE_PROMPT · HANDOFF 2026-10-21 · Seats · How Claude Works

#process #game/ufo-for-eggs #game/egg-vs-egg #game/stack-for-eggs
