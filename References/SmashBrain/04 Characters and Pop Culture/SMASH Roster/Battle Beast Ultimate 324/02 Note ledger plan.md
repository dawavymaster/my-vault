---
title: "Battle Beast Ultimate 324 — 02 Note ledger plan"
tags: [battle-beast, ultimate, cutscene, phase-b, ledger, update-324]
date: 2026-10-24
status: phase-a-plan
implementation: false
---

# 02 Note ledger plan (Phase B)

Related: [00 Master brief](00%20Master%20brief.md) · [01 Chapter plan](01%20Chapter%20plan.md) · [batch lists](ledger_batches) · precedent [Spider-Man 323 ledger plan](../Spider-Man%20Ultimate%20323/02%20Note%20ledger%20plan.md)

The owner asked to "use EVERYTHING in the obsidian vault … the research, the knowledge, each note". The ledgers make that literal and checkable: **every** relevant note gets one entry saying what it says and exactly how it is used in this cutscene (a shot, beat, contact, effect, cue, module or test), or why it is not.

## 1. The note set (2,683 notes, deduplicated)

Built on 2026-10-24 from the vault's 25,875 Markdown notes:

1. **The 323 set (1,451 notes, batches B01–B06):** every animation, choreography, director, camera, cinematic-research, core-knowledge, Roblox-engine and Blender note the Spider-Man 323 ledgers covered (same paths, same batches; renamed paths resolved).
2. **The delta set (1,232 notes, batches B07–B09):** every note added or not covered since then that bears on this cut:
   - B07a/b: all of `14 Studio Production/Knowledge/` not already covered (372: the whole `14 Studio Production/Knowledge/Development/*` tree including VFX, lighting, audio, world design, combat, QA and performance; Agents; Studio Playbook; Plugin Training; Comparisons; Templates).
   - B08a/b: all non-API `90 Research Archive/Campaigns/`, `14 Studio Production/Workflows/`, `91 Shared References/Reference Collections/`, `07 Game Design and Combat/SMASH Systems/`, `99 Vault Administration/Rules/`, `99 Vault Administration/History/` notes not already covered, plus `04 Characters and Pop Culture/SMASH Roster/Battle Beast.md`, `Thragg.md`, `Invincible.md`, `Invincible/Upgrade 324.md`, `04 Characters and Pop Culture/SMASH Roster/INDEX.md`, `04 Characters and Pop Culture/SMASH Roster/Other.md` (474).
   - B09: Roblox engine reference pages for every feature this cut calls (ParticleEmitter, Beam, Attachment, Trail, Lighting, Atmosphere, Sky, Bloom, ColorCorrection, DepthOfField, SunRays, Camera, Sound/SoundGroup/effects, PointLight/SpotLight, Highlight, ContentProvider, RunService, Motor6D, Explosion, flipbooks) not already covered (386).
3. Excluded: the remaining ~23,000 generated API stubs (Blender members/operators and Roblox symbols for features this cut never calls), other heroes' build notes, map build notes, UI notes and the Inbox. They are outside "relevant" by construction; B05/B06/B09 already sample the API families the cut touches.

| Batch | File | Notes | Size | Theme | Expected verdicts |
|---|---|---|---|---|---|
| B01 | `batch_01.txt` | 168 | 1.11 MB | Core knowledge and project records (as 323) | APPLIED / CONSTRAINT |
| B02 | `batch_02.txt` | 167 | 0.79 MB | Atlas cinematography, motion, contact, performance | APPLIED / REFERENCE |
| B03 | `batch_03.txt` | 217 | 1.06 MB | VFX, AI authoring, R6 curriculum, directed production, non-mesh production | APPLIED / REFERENCE |
| B04 | `batch_04.txt` | 137 | 1.12 MB | Studies and curricula | APPLIED / REFERENCE / some NA |
| B05+B06 | `batch_05.txt`, `batch_06.txt` | 290 + 472 | 3.4 MB | Roblox engine API and Blender API/manual | mostly NA-API / NA-BLENDER; APPLIED for features used |
| B07a | `batch_07a.txt` | 186 | 0.54 MB | Knowledge (A–N: animation, audio, camera, combat, lighting, NPC…) | mixed |
| B07b | `batch_07b.txt` | 186 | 0.64 MB | Knowledge (N–Z: performance, QA, VFX, world design, playbook…) | mixed |
| B08a | `batch_08a.txt` | 237 | 1.89 MB | Research delta, Workflows, References, Game, Heroes (to Quality Expansion characters A–L) | REFERENCE / NA-OTHER-HERO / APPLIED |
| B08b | `batch_08b.txt` | 237 | 2.18 MB | Research delta (Quality Expansion characters L–Z onward, Encyclopedia, Non-mesh VFX, Deep Archive, Intensive, Motion Atlas…) | REFERENCE / APPLIED / NA |
| B09 | `batch_09.txt` | 386 | 1.92 MB | Engine reference for features used | APPLIED / CONSTRAINT / NA-API |

## 2. Ledger entry format (exact)

One file per writer: `ledgers/ledger_01.md`, `ledger_02.md`, `ledger_03.md`, `ledger_04.md`, `ledger_05-06.md`, `ledger_07a.md`, `ledger_07b.md`, `ledger_08a.md`, `ledger_08b.md`, `ledger_09.md`. Front matter, a short header (batch, counts per verdict), then one entry per note **in batch-file order**, grouped under `##` headings by folder:

```markdown
### L07a-0042 · S04, FX-SLOW
- **Path:** `14 Studio Production\Knowledge\Development\VFX\<note>.md`
- **Gist:** One sentence, ≤ 25 words, in your own words.
- **Verdict:** APPLIED
- **Applies to:** S04; FX-SLOW; C4; BeastFX324; QA-VFX-03
- **How:** 1–3 sentences: the concrete value, rule or check it causes in THIS cut (time, shot, parameter, module).
- **Check:** QA-VFX-03
```

| Field | Rule |
|---|---|
| Entry id | `L<batch>-<4 digits>` in batch order (`L01-0001`, `L0506-0001`, `L07a-0001`, `L08b-0001`, `L09-0001`…). |
| Heading tail | Shot/beat/contact/effect ids from the brief (S00–S09, B0–B9, K-01…K-12, FX-*, AU-*), `global`, or `—`. |
| Path | Vault-relative, backslashes, exactly as in the batch file (or the resolved path plus `resolved from:`). |
| Gist | ≤ 25 words, your own words (never copy the note's sentences). |
| Verdict | `APPLIED`, `CONSTRAINT`, `REFERENCE`, `SUPERSEDED`, `NOT-APPLICABLE`. |
| Applies to | Ids, modules (`BeastDirector324`, `BeastChoreography324`, `BeastStage324`, `BeastFX324`, `BeastData324`, `BeastUltPreview324`, `CinemaCues264.Q.Beast324`, `UltimateConfig101`, `UltimateClient101`, `Cutscenes324`, `AssetStreaming310`), chapters (C1–C8), QA ids. `—` for NOT-APPLICABLE. |
| How | For REFERENCE: which shot it informs and what to look at. For SUPERSEDED: which owner rule or brief section overrides it. For NOT-APPLICABLE: `Reason:` + a code + a short clause. |
| Check | QA id(s) that would catch a failure to apply it, or `—`. |

Verdicts and reason codes are those of the 323 plan (§3): `NA-BLENDER`, `NA-API`, `NA-OTHER-HERO`, `NA-UI`, `NA-GAMEPLAY`, `NA-MESH-VFX`, `NA-RECORD`, `NA-DUPLICATE`. Length: research notes 40–90 words; API stubs 20–40; NOT-APPLICABLE 20–30.

## 3. How to work a batch

1. Read `99 Vault Administration/Rules/INDEX.md`, `99 Vault Administration/Rules/Owner preferences.md`, the [master brief](00%20Master%20brief.md) (you need its ids, sections 3–10) and the [chapter plan](01%20Chapter%20plan.md).
2. **Read every note in your batch.** Research and knowledge notes: in full. API stubs and manual pages: title, summary and member description; open the full page when the feature is one the 324 modules call (brief §9; C4's effects; C5's audio).
3. **B01–B06 writers:** the 323 ledgers (`04 Characters and Pop Culture/SMASH Roster/Spider-Man Ultimate 323/ledgers/ledger_0N.md`) already summarise every path in your batch. You may reuse a 323 **gist** when it is accurate, but the verdict, "Applies to", "How" and "Check" must be written fresh for 324: a note that drove a web or train value may now drive the sprint, the dive, the slow-motion arc or the boom, and a note 323 marked NOT-APPLICABLE (for example a lighting, sun, sand, debris or bullet-time note) may now be APPLIED. For B01–B04 open the note itself before writing each entry; for B05/B06 the 323 entry plus the note's title and summary are enough unless the feature is one 324 uses.
4. **No Studio, no web.** Code facts come from the offline sources named in the chapter plan §0.2.
5. **Media claims must be true.** If an entry depends on what frames or video show, open them and say "viewed frames …"; otherwise do not imply viewing.
6. **Be concrete.** "S04 orbit runs on real t, 40° over 1.9 s, bodies at rate 0.1; QA-CAM-02" beats "improves camera work". A change the brief has not made is written as `Proposal for Cn: …` with your reasoning; reconciliation decides.
7. **Do not change the brief's locked items.** A note that argues against one goes to "Open questions for the lead" at the end of your ledger, with your default.
8. **Duplicates:** the first entry carries the content; later ones are `NA-DUPLICATE` citing it, unless they add something.
9. **Progress:** append entries as you go; every 50 entries check your count against the batch file. Finish with a count line per verdict.
10. **Write only your ledger file.** Do not edit the notes you read.

## 4. Batch guidance (what to look for)

- **B01:** the vault's production rules: map every Animation-and-rigging and Cinematography note to composer features and QA ids (contact ledger → K-ids; blend windows → layers; retiming → the τ rate map and holds; rotation continuity → quaternions; camera lease → brief §9.7; time sampling → frame-rate independence; clearance → QA-CAM-04; screen direction → the +x camera side law); the R6 crouch/kick standard; Movement pack 322 (the sprint legs); the cinematic master prompt and the compliance checklist (each line → a QA id or SUPERSEDED); the cutscene quality bar.
- **B02:** cinematography and motion studies: turn each "failure and experiment" into a shot-level application or a check; the airborne-partners, armored-target, electrical-burst and aftermath studies map to S03–S06 and S07–S09.
- **B03:** non-mesh VFX construction (dust, sand, rings, sparks, flares, shock domes) → C4 rows with emitter specifics; the R6 curriculum → C2/C3 and QA-ANI; directed-production character direction → B1/B2/B8; AI and tooling → REFERENCE or NA.
- **B04:** reference cards and curricula → the shots they inform; the combat-profile and Battle Beast/Thragg/Invincible dossiers → character invariants (APPLIED).
- **B05/B06:** engine and Blender stubs; APPLIED/CONSTRAINT only for what the 324 modules call; group near-duplicates with one full entry and `NA-DUPLICATE` entries that cite it (every path still gets its own entry).
- **B07a/b:** the knowledge tree outside 323's set: VFX, lighting, world design, audio, combat feel, performance, QA, NPC and gameplay (the last are mostly `NA-GAMEPLAY`, but hit-feel, impact and readability notes are APPLIED).
- **B08a/b:** research deltas and records: the character dossiers of other heroes are `NA-OTHER-HERO` unless a staging, flight, clash or impact idea transfers (then REFERENCE with the shot); Battle Beast, Thragg and Invincible notes are APPLIED; the non-mesh VFX production notes, Spatial Non-mesh VFX, Combat Animation Studies, Real Motion and Manga Anime and Cartoon notes are high value (C4/C2/C6).
- **B09:** engine pages for the features used: the property, method or limit that the 324 modules depend on (ParticleEmitter `TimeScale` for slow motion, `Emit`, `Squash`, `FlipbookLayout`; Beam `Segments`/`CurveSize`; Lighting `GetSunDirection`, `ClockTime`, `GeographicLatitude`; `SunRaysEffect`; `Atmosphere`; `Sound.PlaybackSpeed` for slowed copies; `RunService` render step; `ContentProvider:PreloadAsync`…), with the module and QA id.

## 5. After the ledgers

1. **Application matrix** `ledgers/00 Application matrix.md` (lead): per shot, beat, contact, effect, module and QA id, the ledger ids that apply, with verdict counts; totals per verdict and batch; the SUPERSEDED list; a gap check that every one of the 2,683 paths appears exactly once.
2. **Chapter adoptions:** each chapter gets its "Ledger adoptions" appendix (adopted where, or rejected why).
3. **Open questions:** merged into `ledgers/01 Open questions.md` with each writer's default.
