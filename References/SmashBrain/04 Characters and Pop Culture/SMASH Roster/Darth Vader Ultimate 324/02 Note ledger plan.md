---
title: "Darth Vader Ultimate 324 — 02 Note ledger plan"
tags: [darth-vader, ultimate, cutscene, phase-b, ledger, update-324]
date: 2026-10-24
status: phase-a-plan
implementation: false
---

# 02 Note ledger plan (Phase B)

Related: [00 Master brief](00%20Master%20brief.md) · [01 Chapter plan](01%20Chapter%20plan.md) · [batch lists](ledger_batches) · precedents [Spider-Man 323 ledger plan](../Spider-Man%20Ultimate%20323/02%20Note%20ledger%20plan.md), [Battle Beast 324 ledger plan](../Battle%20Beast%20Ultimate%20324/02%20Note%20ledger%20plan.md)

The owner asked to "use EVERYTHING in the obsidian vault … the research, the knowledge, each note". The ledgers make that literal and checkable: **every** relevant note gets one entry saying what it says and exactly how it is used in this cutscene (a shot, beat, contact, effect, cue, module or test), or why it is not.

## 1. The note set (2,686 notes, deduplicated, all paths verified to exist on 2026-10-24)

The set is the Battle Beast 324 set (built the same day from the vault's ~25,900 Markdown notes: the 1,451 notes of the 323 ledgers plus 1,232 notes added since), with the hero records swapped for this cut's: `04 Characters and Pop Culture/SMASH Roster/Battle Beast.md`, `Thragg.md`, `Invincible.md`, `Invincible/Upgrade 324.md` out; `04 Characters and Pop Culture/SMASH Roster/Darth Vader.md`, `Stormtrooper.md`, `Darth Maul.md`, `Luke Skywalker.md`, `Boba Fett.md`, `General Grievous.md`, `Yoda.md` in (batch B08a). The Star Wars research notes (the Vader, Stormtrooper, Maul, Luke, Boba Fett, Grievous and Yoda dossiers; the Stormtrooper corridor and Maul studies; the six "Disorder" action-cinematography studies) were already in the set.

| Batch | File | Notes | Theme | Expected verdicts |
|---|---|---|---|---|
| B01 | `batch_01.txt` | 168 | Core knowledge and project records | APPLIED / CONSTRAINT |
| B02 | `batch_02.txt` | 167 | Atlas cinematography, motion, contact, performance (incl. the Disorder studies) | APPLIED / REFERENCE |
| B03 | `batch_03.txt` | 217 | VFX, AI authoring, R6 curriculum, directed production, non-mesh production | APPLIED / REFERENCE |
| B04 | `batch_04.txt` | 137 | Studies and curricula (incl. the Stormtrooper corridor and Maul studies) | APPLIED / REFERENCE / some NA |
| B05+B06 | `batch_05.txt`, `batch_06.txt` | 290 + 472 | Roblox engine API and Blender API/manual | mostly NA-API / NA-BLENDER; APPLIED for features used |
| B07a | `batch_07a.txt` | 186 | Knowledge (A–N: animation, audio, camera, combat, lighting, NPC…) | mixed |
| B07b | `batch_07b.txt` | 186 | Knowledge (N–Z: performance, QA, VFX, world design, playbook…) | mixed |
| B08a | `batch_08a.txt` | 240 | Research delta, Workflows, References, Game, Heroes (Vader and the Star Wars roster), Quality Expansion characters A–L | REFERENCE / NA-OTHER-HERO / APPLIED |
| B08b | `batch_08b.txt` | 237 | Research delta (Quality Expansion characters L–Z, Encyclopedia, Non-mesh VFX, Deep Archive, Intensive, Motion Atlas…) | REFERENCE / APPLIED / NA |
| B09 | `batch_09.txt` | 386 | Engine reference for features used | APPLIED / CONSTRAINT / NA-API |

Excluded by construction: the remaining ~23,000 generated API stubs for features this cut never calls, other heroes' build folders (including the sibling `04 Characters and Pop Culture/SMASH Roster/Battle Beast Ultimate 324/` and the precedent `04 Characters and Pop Culture/SMASH Roster/Spider-Man Ultimate 323/`, which are read as precedents by the chapter writers instead), map build notes, UI notes and the Inbox.

## 2. Ledger entry format (exact)

One file per writer: `ledgers/ledger_01.md`, `ledger_02.md`, `ledger_03.md`, `ledger_04.md`, `ledger_05-06.md`, `ledger_07a.md`, `ledger_07b.md`, `ledger_08a.md`, `ledger_08b.md`, `ledger_09.md`. Front matter, a short header (batch, counts per verdict), then one entry per note **in batch-file order**, grouped under `##` headings by folder:

```markdown
### L07a-0042 · S04, FX-BOLT
- **Path:** `14 Studio Production\Knowledge\Development\VFX\<note>.md`
- **Gist:** One sentence, ≤ 25 words, in your own words.
- **Verdict:** APPLIED
- **Applies to:** S04; FX-BOLT; C4; VaderFX324; QA-VFX-03
- **How:** 1–3 sentences: the concrete value, rule or check it causes in THIS cut (time, shot, parameter, module).
- **Check:** QA-VFX-03
```

| Field | Rule |
|---|---|
| Entry id | `L<batch>-<4 digits>` in batch order (`L01-0001`, `L0506-0001`, `L07a-0001`, `L08b-0001`, `L09-0001`…). |
| Heading tail | Ids from the brief (S00–S12, B0–B7, K-01…K-12, D1–D5, T1–T5, FX-*, AU-*, the aura layers of brief 3.5), `global`, or `—`. |
| Path | Vault-relative, backslashes, exactly as in the batch file. |
| Gist | ≤ 25 words, your own words (never copy the note's sentences). |
| Verdict | `APPLIED`, `CONSTRAINT`, `REFERENCE`, `SUPERSEDED`, `NOT-APPLICABLE`. |
| Applies to | Ids, modules (`VaderDirector324`, `VaderChoreography324`, `VaderStage324`, `VaderFX324`, `VaderData324`, `VaderUltPreview324`, `QA324V`, `CinemaCues264.Q.Vader324`, `UltimateConfig101`, `UltimateClient101`, `Cutscenes324`, `AssetStreaming310`), chapters (C1–C8), QA ids. `—` for NOT-APPLICABLE. |
| How | For REFERENCE: which shot it informs and what to look at. For SUPERSEDED: which owner rule or brief section overrides it. For NOT-APPLICABLE: `Reason:` + a code + a short clause. |
| Check | QA id(s) that would catch a failure to apply it, or `—`. |

Verdict meanings and reason codes are those of the 323 plan (§3): `NA-BLENDER`, `NA-API`, `NA-OTHER-HERO`, `NA-UI`, `NA-GAMEPLAY`, `NA-MESH-VFX`, `NA-RECORD`, `NA-DUPLICATE`. Length: research notes 40–90 words; API stubs 20–40; NOT-APPLICABLE 20–30.

## 3. How to work a batch

1. Read `99 Vault Administration/Rules/INDEX.md`, `99 Vault Administration/Rules/Owner preferences.md`, the [master brief](00%20Master%20brief.md) (you need its ids and sections 3–10) and the [chapter plan](01%20Chapter%20plan.md).
2. **Prior ledgers exist for every path in B01–B08b**: `04 Characters and Pop Culture/SMASH Roster/Spider-Man Ultimate 323/ledgers/ledger_0N.md` (B01–B06) and `04 Characters and Pop Culture/SMASH Roster/Battle Beast Ultimate 324/ledgers/ledger_*.md` (B01–B04, B07a–B08b). You may reuse an existing **gist** when it is accurate. The verdict, "Applies to", "How" and "Check" are written fresh for this cut: a note that drove a web, train, sand or sun value may now drive the dark corridor, the strobes, the blade, the aura, the deflections, the Force gestures, the slow-motion catch or the walk; a note earlier marked NOT-APPLICABLE (darkness, low-key light, horror pacing, silhouette, sound-before-image, weapon light, projectile readability, corridor staging) may now be APPLIED.
3. **Open the note itself** whenever (a) your verdict would be APPLIED or CONSTRAINT, (b) the prior gist is missing, thin or about another hero's specifics, or (c) the note touches darkness, light, silhouettes, sabers/blades, projectiles, Force/telekinesis, intimidation, breathing/sound design, slow motion, corridors, or two-actor contact. For API stubs and manual pages (B05/B06/B09), the title, summary and member description are enough unless the feature is one the 324 modules call (brief §9; C4's effects; C5's audio).
4. **No Studio, no web.** Code facts come from the offline sources named in the chapter plan §0.2.
5. **Media claims must be true.** If an entry depends on what frames or video show, open them and say "viewed frames …"; otherwise do not imply viewing.
6. **Be concrete.** "S08 orbit runs on real t, 50° over 1.45 s, bodies at rate 0.2; QA-CAM-02" beats "improves camera work". A change the brief has not made is written as `Proposal for Cn: …` with your reasoning; reconciliation decides.
7. **Do not change the brief's locked items.** A note that argues against one goes to "Open questions for the lead" at the end of your ledger, with your default.
8. **Duplicates:** the first entry carries the content; later ones are `NA-DUPLICATE` citing it, unless they add something.
9. **Progress:** append entries as you go (write the file in parts if it is long); every 50 entries check your count against the batch file. Finish with a count line per verdict and confirm the entry count equals the batch's line count.
10. **Write only your ledger file.** Do not edit the notes you read.

## 4. Batch guidance (what to look for)

- **B01:** the vault's production rules: map every Animation-and-rigging and Cinematography note to composer features and QA ids (contact ledger → K-ids; blend windows → layers; retiming → the τ rate map and holds; rotation continuity → quaternions; camera lease → brief §9.7; time sampling → frame-rate independence; clearance → QA-CAM-04 in the corridor; screen direction → the −x lateral law); the R6 crouch/kick standard (the opponent's kneel, Vader's stroke); Movement pack 322 (his walk); the cinematic master prompt and the compliance checklist (each line → a QA id or SUPERSEDED); the cutscene quality bar.
- **B02:** cinematography and motion studies: each "failure and experiment" becomes a shot-level application or a check; the Disorder studies map to S06–S09 (gesture to threat, weapon ownership vs colour, rotating view around a duel, change of power); intimidation, silhouette and aftermath studies map to S02–S03, S10 and S12.
- **B03:** non-mesh VFX construction (beams, haze, sparks, rings, distortion fakes, light flicker) → C4 rows with emitter specifics; the R6 curriculum → C2/C3 and QA-ANI; directed-production character direction → B2/B6/B7; AI and tooling → REFERENCE or NA.
- **B04:** studies and curricula → the shots they inform; the Stormtrooper corridor and Maul studies are APPLIED (S01, S04, S05, D1–D5, K-05).
- **B05/B06:** engine and Blender stubs; APPLIED/CONSTRAINT only for what the 324 modules call; group near-duplicates with one full entry and `NA-DUPLICATE` entries that cite it (every path still gets its own entry).
- **B07a/b:** the knowledge tree: VFX, lighting (low-key, practical lights, emergency light, colour), world design (corridor dressing), audio (breath, hum, silence), combat feel (hit-stop, deflection feedback), performance, QA, NPC (the troopers) and gameplay (mostly `NA-GAMEPLAY`, but hit-feel, impact and readability notes are APPLIED).
- **B08a/b:** research deltas and records: the Vader and Star Wars hero notes and dossiers are APPLIED; other heroes' dossiers are `NA-OTHER-HERO` unless a staging, intimidation, saber, projectile or Force idea transfers (then REFERENCE with the shot); the non-mesh VFX production notes, Spatial Non-mesh VFX, Combat Animation Studies, Real Motion and Manga Anime and Cartoon notes are high value (C4/C2/C6).
- **B09:** engine pages for the features used: the property, method or limit the 324 modules depend on (Beam `Width0/1`, `Segments`, `LightEmission`, `Attachment0/1`; PointLight/SpotLight/SurfaceLight `Brightness`, `Range`, `Shadows`; ParticleEmitter `TimeScale` for slow motion, `Emit`, `LightInfluence`, `Squash`, `FlipbookLayout`; Lighting `Technology`, `Ambient`, `ExposureCompensation`; Atmosphere; ColorCorrection, Blur, Bloom, DepthOfField; `Sound.PlaybackSpeed` and effects for the breath approximation; `RunService` render step; `ContentProvider:PreloadAsync`; Motor6D…), with the module and QA id.

## 5. After the ledgers

1. **Application matrix** `ledgers/00 Application matrix.md` (lead): per shot, beat, contact, effect, module and QA id, the ledger ids that apply, with verdict counts; totals per verdict and batch; the SUPERSEDED list; a gap check that every one of the 2,686 paths appears exactly once.
2. **Chapter adoptions:** `04a Ledger adoptions.md` lists every `Proposal for Cn` with adopted (where) or rejected (why).
3. **Open questions:** merged into `ledgers/01 Open questions.md` with each writer's default.
