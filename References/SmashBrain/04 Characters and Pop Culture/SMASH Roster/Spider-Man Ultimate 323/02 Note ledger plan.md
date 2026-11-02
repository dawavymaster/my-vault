---
title: "Spider-Man Ultimate 323 — 02 Note ledger plan"
tags: [spider-man, ultimate, cutscene, phase-b, ledger, update-323]
date: 2026-10-22
status: phase-a-plan
implementation: false
---

# 02 Note ledger plan (Phase B)

Related: [00 Master brief](00%20Master%20brief.md) · [01 Chapter plan](01%20Chapter%20plan.md) · [03 Current cutscene teardown](03%20Current%20cutscene%20teardown.md) · [batch lists](ledger_batches)

The owner asked to "use EVERY single animation node in obsidian vault. Every choregraphy and director note too." The ledgers make that literal and checkable: **every** matched note gets one entry saying what it says and exactly how it is used in this cutscene (a shot, beat, contact, module or test), or why it is not. Six ledger writers share the work in balanced, topic-coherent batches.

## 1. The note set (1,451 notes, deduplicated)

Built on 2026-10-22 from:

1. `%LOCALAPPDATA%\Temp\su323vo\anim_notes_by_title.txt` — 1,156 notes whose titles match animation, choreography, director and camera terms.
2. Every `.md` note in `90 Research Archive/Campaigns/Cinematic VFX Atlas 2026-10-15` (298), `90 Research Archive/Campaigns/R6 Animation and Non-mesh VFX 2026-10-17` (26) and `90 Research Archive/Campaigns/Directed Production Expansion 2026-10-19` (49).
3. Every note in `02 R6 Animation/Development Studies/Animation and rigging` (21), `01 Cutscenes/Development Studies/Cinematography` (19), `14 Studio Production/Knowledge/Concepts` (26) and `14 Studio Production/Knowledge/Topics` (12).

After deduplication: **1,451 unique notes, 7.6 MB.** Twelve title-list paths (the `90 Research Archive/Campaigns/Quality Expansion/References/R0xx …` cards) had been renamed on disk after the list was made (their em dashes were removed by another vault pass at 21:39); the batch files carry the **current** names. If a listed path is missing when you read it, resolve it in the same folder by comparing names with dashes removed and spaces collapsed, and record `resolved from: <old path>` in the entry.

The batch lists are in `ledger_batches/batch_01.txt` … `batch_06.txt`: one vault-relative path per line (backslash separators, like the source list), sorted, no duplicates across batches.

## 2. Batches

| Batch | File | Notes | Size | Theme and contents | Expected verdict mix | Output | Words |
|---|---|---|---|---|---|---|---|
| **B01** | `batch_01.txt` | 168 | 1.07 MB | **Core knowledge and project records:** `14 Studio Production/Knowledge/Development/*` (85 matched notes across animation, cinematography, audio, combat, QA, VFX, performance…), `14 Studio Production/Knowledge/Concepts` (26), `14 Studio Production/Knowledge/Topics` (12), `14 Studio Production/Agents` (4), `14 Studio Production/Knowledge/Comparisons` (3), `13 Tools and Plugins/Plugin Training` (3), `14 Studio Production/Studio Playbook` (3), `Game/*` (4), `Workflows/*` (9 incl. the two previous Spider-Man prompts and the 105 KB compliance note), `References/*` (7), `Heroes/*` (2), `History/*` (9), `UI/*` (1) | Mostly APPLIED / CONSTRAINT; records → REFERENCE | `ledgers/ledger_01.md` | ≈ 10,000 |
| **B02** | `batch_02.txt` | 167 | 0.81 MB | **Cinematic VFX Atlas — cinematography, motion, contact, performance:** Cutscene direction (41), Cutscene motion studies (17), Intent and performance lab (10), Cutscene contact and continuity studies (9, incl. three Spider-Man 2 studies), Cutscene performance exercises (9), Dense motion bake lab (9), Showcase staging studies (9, incl. four Spider-Man 2 studies), Camera and motion lab (8), Action / Performance cinematography studies (7 + 7), Cinematic acting and aftermath (7), Procedural motion lab (7), Support and contact lab (7), the five Character studies folders (20) | Mostly APPLIED / REFERENCE | `ledgers/ledger_02.md` | ≈ 10,000 |
| **B03** | `batch_03.txt` | 217 | 1.08 MB | **VFX, AI authoring and directed production:** Atlas VFX and AI (41), Character candidates (17), Visual studies (11), Authoring tools (9), the five VFX labs (35), Studio VFX case studies (6), Atlas session reports and index files (12); `R6 Animation and Non-mesh VFX 2026-10-17` (26); `Directed Production Expansion 2026-10-19` (49: Eclipse and Animation, Character Direction, Direction and Trailers, Modeling and Cinematic VFX); `Non-mesh VFX Production 2026-10-16` (11) | APPLIED (VFX, R6 mechanics), REFERENCE, some NOT-APPLICABLE (other heroes, Eclipse-only tooling) | `ledgers/ledger_03.md` | ≈ 12,000 |
| **B04** | `batch_04.txt` | 137 | 1.15 MB | **Studies and curricula:** `Quality Expansion` (40: reference cards R0xx, workflows, the Spider-Man dossier), `Deep Archive` (21), `Intensive Research 2026-10-15` (26), `Roblox Development Encyclopedia` non-API folders (35: Combat Animation Studies, Animation Research, Reference Video Library, Engineering Recipes, Sampled Showcase, Spatial Non-mesh VFX), `Motion Manga and Character Atlas` non-API (9: Manga/Anime/Cartoon, Real Motion, Character Combat Profiles, Production Bridges), `Development Showcase Studies` (2), `Plugin Ecosystem and Game Studies` (4) | APPLIED / REFERENCE; some NOT-APPLICABLE (unrelated games) | `ledgers/ledger_04.md` | ≈ 8,500 |
| **B05** | `batch_05.txt` | 290 | 1.62 MB | **Roblox engine API:** `Roblox Development Encyclopedia/Official Roblox Reference` (102: engine class pages, animation and camera tutorials, education pages) and `Studio Capability Expansion/Roblox Symbols` (188: class members — HumanoidRigDescription, KeyframeSequenceProvider, Animator, Camera, ParticleEmitter, Beam, Trail, Lighting, RunService, Sound…) | APPLIED for the engine features the 323 modules call; NOT-APPLICABLE (`NA-API`) for the rest | `ledgers/ledger_05.md` | ≈ 10,000 |
| **B06** | `batch_06.txt` | 472 | 1.90 MB | **Blender API and manual:** `Studio Capability Expansion/Blender Members` (299), `…/Blender Operators` (91), `Motion Manga…/Blender Python API Reference` (43), `…/Blender Production Reference` (39) | Mostly NOT-APPLICABLE (`NA-BLENDER`, short entries); REFERENCE where a Blender concept maps to a composer concept | `ledgers/ledger_06.md` | ≈ 12,000 |

Balance: the research batches (B01–B04) carry 137–217 notes of 0.8–1.15 MB that need real application; the API batches (B05–B06) carry more notes that are mostly short stubs. Expected effort is within about ±20 % across writers. If only four writers are available, merge B05 into B03's writer after B03 and B06 into B04's writer after B04; never split a batch across writers mid-folder.

## 3. Ledger entry format (exact)

Each ledger file is Markdown with front matter, a short header, then one entry per note **in batch-file order**, grouped under `##` headings by folder. Every entry uses exactly these fields:

```markdown
### L03-0042 · S06, B6
- **Path:** `02 R6 Animation\R6 Production\Mechanics\03 Diagnose twitching by separating animation owners.md`
- **Gist:** Twitches usually come from two systems writing the same joint; find the owner per joint before smoothing anything.
- **Verdict:** CONSTRAINT
- **Applies to:** S06, S07, B6–B7; module SpiderChoreography323 (one writer per joint per frame); QA-ANI-01
- **How:** The composer is the only writer of the doubles' joints (no RosterMotion/CityDirectionalAnimation on them); layers are blended inside the composer, never by two scripts. The slow-motion lean in S06 is one key layer over the idle clip, masked "upper", so the legs keep one owner.
- **Check:** QA-ANI-01, QA-LIF-01
```

Field rules:

| Field | Rule |
|---|---|
| Entry id | `L<batch>-<4-digit sequence>` in batch order (L01-0001 … L06-0472). |
| Heading tail | The shot/beat ids the entry applies to (from the brief: S00–S16 incl. sub-shots, B0–B16, C-01…C-31, W-*), or `global`, or `—` for not applicable. |
| Path | Vault-relative, backslashes, exactly as in the batch file (or the resolved path plus `resolved from:`). |
| Gist | One sentence, ≤ 25 words, **in your own words** (never copy the note's sentences). |
| Verdict | One of `APPLIED`, `CONSTRAINT`, `REFERENCE`, `SUPERSEDED`, `NOT-APPLICABLE`. |
| Applies to | Shot/beat/contact/web ids, module names (`SpiderDirector323`, `SpiderChoreography323`, `SpiderStage323`, `SpiderFX323U`, `SpiderData323`, `SpiderUltPreview323`, `CinemaCues264.Q.Spider323`, `UltimateConfig101`, `UltimateClient101`, `AssetStreaming310`), chapter ids (C1–C8) and/or QA ids. For NOT-APPLICABLE write `—`. |
| How | 1–3 sentences: the concrete value, rule, check or design choice it causes in **this** cutscene, naming the time, shot, parameter or module. Not "useful for animation". For REFERENCE: which shot it informs and what to look at. For SUPERSEDED: which owner rule or brief section overrides it. For NOT-APPLICABLE: write `Reason:` + a code from the list below + a short clause. |
| Check | The QA id(s) that would catch a failure to apply it, or `—`. |

Verdict meanings:

- **APPLIED** — it sets or changes a specific value, pose, shot, cue or behaviour in this cut.
- **CONSTRAINT** — it becomes a rule the build must obey or a test that must pass (name the test or brief section).
- **REFERENCE** — it informs how a shot or move should look or be judged, without a direct value.
- **SUPERSEDED** — its advice conflicts with a newer owner rule or with this brief, which wins (name it). Example: geometry-only VFX advice is superseded by the 2026-10-17 non-mesh rule.
- **NOT-APPLICABLE** — nothing in this cut uses it. Reason codes:
  - `NA-BLENDER` — Blender-only authoring or UI; 323 is composed at runtime in Luau (brief §9).
  - `NA-API` — engine API surface the 323 modules do not call (name the nearest one they do call, if any).
  - `NA-OTHER-HERO` — specific to another hero with no transferable idea (if an idea transfers, it is REFERENCE, not N/A).
  - `NA-UI` — menus or HUD outside the cinematic layer.
  - `NA-GAMEPLAY` — gameplay systems outside the cinematic (combat balance, matchmaking, economy).
  - `NA-MESH-VFX` — a mesh-effect technique the owner's rules exclude (only if it has no non-mesh lesson).
  - `NA-RECORD` — a progress/session record with no craft content.
  - `NA-DUPLICATE` — same content as another entry (cite its id).

Length budget per entry: research notes 40–90 words; API stubs 20–40 words; NOT-APPLICABLE entries may be 20–30 words.

## 4. How to work a batch

1. **Read the rules and the brief first:** `99 Vault Administration/Rules/INDEX.md`, `99 Vault Administration/Rules/Owner preferences.md`, the [master brief](00%20Master%20brief.md) (you need its shot, beat, contact, web, module and QA ids), and the [teardown](03%20Current%20cutscene%20teardown.md) §5 (the defects the notes should help prevent).
2. **Read every note in your batch.** Research notes: read in full. API stubs and manual pages: read the title, summary and the description of the member/operator; open the full page when the feature is one the 323 modules use (see §5). Session reports and indexes: read for content; if they only list other notes, mark `NA-RECORD`.
3. **No Studio, no web.** Studio is closed (owner account ban). You do not need the game for the ledger; if you need a fact about code, read the offline dumps described in the brief §0 or ask the lead.
4. **Media claims must be true.** If a note points to frames or video and your entry depends on what they show, open them and say "viewed frames …" in How; otherwise do not imply you watched anything.
5. **Be concrete.** Prefer "S10b push-in arrives on frame 1020; 3-frame hold; QA-CAM-02 allows 9°/frame" to "improves camera work". When a note suggests a change the brief has not made, write it as a proposal ("Proposal for C1: …") with your reasoning; the chapter decides in reconciliation.
6. **Do not change the brief's locked items** (event table, holds, train profile, spaces, screen direction, spec format, DamageAt, Duration). A note that argues against one goes to "Open questions for the lead" at the end of your ledger.
7. **Duplicates and near-duplicates:** the first entry carries the content; later ones are `NA-DUPLICATE` citing it, unless they add something.
8. **Progress:** write the ledger file as you go (append entries in order). Every 50 entries, check the counts against your batch file.
9. **Write only** `04 Characters and Pop Culture/SMASH Roster/Spider-Man Ultimate 323/ledgers/ledger_NN.md`. Do not edit the notes you read.

## 5. Batch-specific guidance

**B01 — core.** These notes are the vault's own production rules; most will be APPLIED or CONSTRAINT. Give depth to: every `02 R6 Animation/Development Studies/Animation and rigging` and `Cinematography` note (map each to composer features and QA tests: contact ledger → C-ids; blend windows → layer blends; markers → events; retiming → the τ map; rotation continuity → quaternions; pole flips → n/a for rigid R6 but a rule about Root-relative aims; camera lease → brief §9.7; time sampling → frame-rate independence; clearance → QA-CAM-04; screen direction → the east-side law); the Concepts (each has a "review experiment" you should turn into a check); `R6 crouches and kicks owner standard` (QA-ANI-08/09); `Movement pack 322` (Run2 legs in S12); `Game/Animations 323` (the clip packs used); the two previous Spider-Man prompts (what failed and what the brief keeps); `Workflows/Cinematic master prompt` and `VFX and animation compliance checklist` (map each checklist line to a QA id or mark it SUPERSEDED); `References/Cutscene and VFX references` (the quality bar). History records are usually REFERENCE or `NA-RECORD`.

**B02 — Atlas cinematography and motion.** Most are original production studies with a "failure and experiment" section — turn each into a shot-level application or a QA check. Map the seven Spider-Man 2 studies directly: the swing-route study → S04 anchor visibility and the S11b/S16 geography; the narrow-yard study → S07 framing on a narrow roof; the rescue-under-mass study → S08b peril framing; the airborne-partners study → attention handoffs S05→S07; the armored-target study → C-25 contact readability; the low-rescue study → support changes in S08–S09; the electrical-burst study → the S10b aftermath (an effect peak followed by a readable aftermath). Character studies of other heroes are REFERENCE when the staging idea transfers (e.g. a held result, a scale anchor), otherwise `NA-OTHER-HERO`.

**B03 — VFX, AI authoring, R6 and directed production.** Map non-mesh construction notes to C4 (webs, sparks, wind, dust, sense ripple, hit stacks, brake sparks), with emitter-level specifics where the note provides them. AI-authoring and tool notes: REFERENCE if they inform a QA or review step, else `NA-API`/`NA-BLENDER`. The R6 curriculum (Mechanics 01–08, Direction and VFX, Prompts) is high-value: map each to C2/C3 and QA-ANI tests. Directed Production: the Spider-Man character-direction study (05) → S04/S09 web causality and the route ledger; "Director and animator production prompt" → the reconciliation checklist; Eclipse-only operation → `NA-BLENDER`-like (`NA-API` "Eclipse not used; runtime composer").

**B04 — studies and curricula.** Quality Expansion reference cards (R0xx Roblox showcases, open films): REFERENCE when the observed technique transfers (lateral staging, motivated light, aftermath), naming the shot; `NA-OTHER-HERO`/`NA-GAMEPLAY` otherwise. The Spider-Man dossier and the combat-profile notes are APPLIED (character invariants). Combat Animation Studies and the Production Lab → C2/C3 strike phases and QA-ANI-09/10. Engineering Recipes → C7. Deep Archive AN/VE studies → the matching concept/QA.

**B05 — Roblox engine API.** Treat in depth (APPLIED/CONSTRAINT with the exact property/method and module) every page about: `Camera` (CFrame, FieldOfView, Focus, CameraType, CameraSubject, ViewportPointToRay), `RunService` (BindToRenderStep, render step timing), `CFrame` maths, `Motor6D`/`Pose`/`Keyframe`/`KeyframeSequence`/`KeyframeSequenceProvider`/`Animator`/`AnimationTrack`/`Animation` (to state why the cut does **not** use them: no uploaded animations; the pose pipeline writes CFrames directly), `ParticleEmitter` (TimeScale, Emit, Rate, LightEmission/LightInfluence, Orientation, Squash), `Beam`, `Trail`, `Highlight`, `Lighting` and post effects (ColorCorrection, Bloom, DepthOfField, Atmosphere, Sky), `SoundService`/`Sound`/`SoundGroup`, `ContentProvider` (PreloadAsync, GetAssetFetchStatus), `Workspace` raycasts/spatial queries (clearance and anchor checks), `Players`/`Player` attributes (lease, Cinematic101Active), `StarterPlayer`/`PlayerScripts`, `Humanoid`/rig descriptions (to note the doubles are anchored clones), `ViewportFrame`/`StudioCaptureService`/`CaptureService` (only if used for evidence capture). Everything else is `NA-API` in 20–30 words.

**B06 — Blender API and manual.** Blender is not part of the 323 pipeline (the composer runs in Luau; previous Blender bakes caused the Euler pops in the teardown). Default verdict `NOT-APPLICABLE` with `NA-BLENDER` and a ≤ 25-word reason. Use `REFERENCE` (40–60 words) when a Blender concept maps to a composer concept the chapters use: F-curve interpolation and easing → key eases; quaternion vs Euler rotation modes → the teardown's pop cause and the quaternion rule; NLA strips/blending → body layers and blend windows; IK/constraints/Child Of → plant/hand/strike constraints and prop handoff; motion paths → arc QA; camera lens/sensor fit → FOV conversion; bake action/visual keying → why 323 does not bake; markers → events. Group very similar members (e.g. a type's many properties) only by writing one full entry and `NA-DUPLICATE` entries that cite it — every path still gets its own entry.

## 6. After the ledgers: reconciliation and the application matrix

1. **Application matrix.** One writer (or the lead) compiles `ledgers/00 Application matrix.md` by parsing the six ledgers: for each shot S00–S16, beat B0–B16, contact, web, module and QA id, the list of ledger ids that apply, with verdict counts; plus totals per verdict and per batch, and the list of notes whose verdict is SUPERSEDED (with the overriding rule). Format: one table per id family; every one of the 1,451 paths must appear exactly once across the six ledgers (the compile step checks this against the batch files and lists any gap).
2. **Chapter adoptions.** Each chapter gets an appendix "Ledger adoptions" listing every ledger entry that names it (in Applies to or as a Proposal), marked `adopted` (where) or `rejected` (why, citing the brief's authority rules).
3. **Open questions.** All ledgers' open questions are merged into `ledgers/01 Open questions.md` for the lead, each with the ledger writer's default answer.
4. **Done criteria for Phase B ledgers:** 1,451 entries, each with all fields; no entry claims viewing media it did not view; every APPLIED/CONSTRAINT entry names at least one shot/beat/module and one check; the matrix has no gaps.

## 7. Example entries (style)

```markdown
### L01-0007 · S10a→S10b
- **Path:** `01 Cutscenes\Development Studies\Cinematography\Matching action across cuts without hiding the hit.md`
- **Gist:** A cut must continue the action phase clearly; skipping both the approach and the contact makes a strike feel disconnected.
- **Verdict:** APPLIED
- **Applies to:** S10a/S10b cut at 16.80; C1; QA-CAM-01, QA-VIS-01
- **How:** The cut lands mid-tuck (after the spring at 16.60, before extension), so S10b shows the whole extension and the contact on frame 1020; the incoming angle keeps the target screen-right, the travel left to right.
- **Check:** QA-CAM-01, QA-CAM-06

### L03-0118 · global
- **Path:** `02 R6 Animation\R6 Production\Mechanics\04 Preserve rotation and contact across Blender export.md`
- **Gist:** Rotation representations and export steps can flip joints between frames; compare source, export and runtime at contacts.
- **Verdict:** CONSTRAINT
- **Applies to:** SpiderChoreography323 (quaternion poses, no Euler rows); C7; QA-ANI-01/02
- **How:** This is the teardown's root cause (Euler rows re-composed with a different decomposition: 179° at 12.03 s). 323 stores poses as angles only in the authoring tables and converts once to quaternions; nothing is exported from Blender.
- **Check:** QA-ANI-01, QA-ANI-02

### L06-0213 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MulticamStrip\property-animation_offset_end.md`
- **Gist:** A video-sequencer property that trims the end of a multicam strip.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — sequencer editing; 323 has no Blender stage and no edited video.
- **Check:** —
```

## 8. Estimated output

| Batch | Notes | Words |
|---|---|---|
| B01 | 168 | ≈ 10,000 |
| B02 | 167 | ≈ 10,000 |
| B03 | 217 | ≈ 12,000 |
| B04 | 137 | ≈ 8,500 |
| B05 | 290 | ≈ 10,000 |
| B06 | 472 | ≈ 12,000 |
| Matrix and questions | — | ≈ 3,000 |
| **Total** | **1,451** | **≈ 65,500** |
