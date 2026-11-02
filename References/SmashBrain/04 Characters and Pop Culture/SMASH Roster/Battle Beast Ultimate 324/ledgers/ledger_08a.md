---
title: "Battle Beast Ultimate 324 — Ledger B08a"
tags: [battle-beast, ultimate, cutscene, phase-b, ledger, update-324]
date: 2026-10-24
status: phase-b-ledger
implementation: false
---

# Ledger B08a

Batch: `ledger_batches/batch_08a.txt` (237 paths: Game, Heroes, History, References and Research up to `Quality Expansion/Characters/LeBron James.md`). No 323 entries exist for these paths, so every note was opened and read in full for this ledger. Ids, shots, effects and QA ids are those of the [master brief](../00%20Master%20brief.md) and chapters C1–C8. Media claims say "viewed frames" only where the frames were opened in this pass.

**Counts:** 237 entries. APPLIED 43 · CONSTRAINT 10 · REFERENCE 56 · SUPERSEDED 0 · NOT-APPLICABLE 128 (NA-OTHER-HERO 59, NA-RECORD 40, NA-GAMEPLAY 13, NA-BLENDER 6, NA-UI 5, NA-DUPLICATE 5).

## Game

### L08a-0001 · C8
- **Path:** `08 Scripting and APIs\SMASH Production\Admin tools.md`
- **Gist:** Owner-only F8 panel, server-checked admin actions, and Studio QA tools including a headless Edit-mode cutscene director runner.
- **Verdict:** REFERENCE
- **Applies to:** C8; BeastUltPreview324; QA-LIF-01
- **How:** `ServerStorage.QAUlt188` is the older precedent for running a director headless in Edit; C8 keeps `BeastUltPreview324` as the harness but may use QAUlt188 as a second smoke run of `BeastDirector324.new` that reports errors only. The owner `Freeze`/`God` actions are the safe way to hold a test bot still during the owner's Play checklist.
- **Check:** QA-LIF-01

### L08a-0002 · C3, C8
- **Path:** `07 Game Design and Combat\SMASH Systems\Arena AI.md`
- **Gist:** Six-slot FFA filler bots with personalities; humans replace them; bots never cast cinematic ultimates but human ultimates can target them.
- **Verdict:** APPLIED
- **Applies to:** C3; C8 Session A; BeastDirector324; QA-LIF-01; QA-ANI-10
- **How:** The likeliest real target is an arena bot (any released hero, Darkseid at 0.1 %), so C8 Session A casts on a bot and checks that `CinematicActors104` clones a bot rig like a player. Bots pause decisions during global cinematics and a cinematic victim keeps its rig until the finisher ends, so the server damage at 9.30 must still land on a bot that cannot move away.
- **Check:** QA-LIF-01, QA-DMG-01

### L08a-0003 · —
- **Path:** `07 Game Design and Combat\SMASH Systems\Campaign.md`
- **Gist:** Story mode on the duel engine with saved hero levels and ranks.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY; campaign runs on DuelService158, where arena ultimates never run, so this cut cannot play there.
- **Check:** —

### L08a-0004 · C7
- **Path:** `08 Scripting and APIs\SMASH Production\Code map.md`
- **Gist:** Inventory of every server, client and shared script with its header purpose, including ultimate, kit, wardrobe and cutscene modules.
- **Verdict:** APPLIED
- **Applies to:** C7; UltimateConfig101; UltimateClient101; QA-CON-04; QA-CON-05
- **How:** Confirms the instance names C7 edits or must leave alone: `UltimateService101` (charge, checks, damage at DamageAt; untouched), `UltimateClient101` (per-hero directors; one `V132N.BattleBeast` line), `ReplicatedStorage.EmitModule` (the Forge runtime), `Wardrobe134B` and `Pack135F` (Battle Beast's mace rig), and the older `UltimateServer101` that must not be mistaken for the live service.
- **Check:** QA-CON-04, QA-CON-05

### L08a-0005 · —
- **Path:** `07 Game Design and Combat\SMASH Systems\Daily and weekly quests.md`
- **Gist:** Rotating daily and weekly objectives, including ultimate activations counted from accepted charge-consuming ultimates.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY; quest counting hooks UltimateService101, which this cut leaves byte-identical, so quests keep counting Battle Beast's ultimate unchanged.
- **Check:** —

### L08a-0006 · —
- **Path:** `07 Game Design and Combat\SMASH Systems\Daily shop and character packs.md`
- **Gist:** Revolving skin shop, pack odds, tear-and-reveal animation and Robux credit packs.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY; shop, pack odds and reveal art have no bearing on an in-match ultimate cutscene.
- **Check:** —

### L08a-0007 · —
- **Path:** `09 Physics and Networking\SMASH Production\Data and persistence.md`
- **Gist:** DataStore layout, session leases, autosave and write-token safety for profiles, campaign and leaderboards.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY; the cutscene writes no saved data and touches no DataStore.
- **Check:** —

### L08a-0008 · FX-CRASH
- **Path:** `07 Game Design and Combat\SMASH Systems\Destruction.md`
- **Gist:** Server destruction API for walls and props; ultimates carry DestructionRadius 20 and DestructionDamage 145; damaged maps reset after the match.
- **Verdict:** REFERENCE
- **Applies to:** C7; C4; FX-CRASH; UltimateConfig101
- **How:** The crater at X (10.20) and the cracked column are our own staged props at O324, never `CityDestruction` calls. C7 should confirm whether the new `Config.Heroes.BattleBeast` block inherits the default DestructionRadius/Damage so the arena-side blast at the real target matches other ultimates.
- **Check:** QA-CON-01

### L08a-0009 · —
- **Path:** `07 Game Design and Combat\SMASH Systems\Duels.md`
- **Gist:** Server-authoritative 2D duel mode with Super Moves and wagered Clashes; the Duel158 attribute blocks arena ultimates.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY; duels block arena ultimates, and the Injustice-style Clash is a meter wager, not a staging idea we can reuse.
- **Check:** —

### L08a-0010 · C3
- **Path:** `07 Game Design and Combat\SMASH Systems\Economy shop and skins.md`
- **Gist:** Credits economy and skin catalog; SkinService builds a `SkinVisuals` model on the equipped hero.
- **Verdict:** REFERENCE
- **Applies to:** C3; C8 Session A; QA-VIS-02
- **How:** The opponent keeps its costume (brief §3.3), and skins are a separate `SkinVisuals` model. C8 adds one skinned target (for example the released Blue Suit Invincible or Red Hulk) to the Play checklist to confirm the double copies `SkinVisuals` and the splash frame shows the skin.
- **Check:** QA-VIS-02

### L08a-0011 · C2, C3
- **Path:** `05 Models and Materials\SMASH Production\Hero looks and costumes.md`
- **Gist:** Where hero catalogs, motion pose tables, cue looks and cape springs live.
- **Verdict:** REFERENCE
- **Applies to:** C2; C3; BeastData324
- **How:** Catalog entries carry each hero's `scale` and accent colour (the source of sB and the foe scale the solver reads), Motion134B/135F hold Battle Beast's kit poses, and `CapeSpring100`/`SupermanCape104` drive capes, which C3 must expect to swing on a diving double.
- **Check:** QA-ANI-12

### L08a-0012 · S09
- **Path:** `12 Audio and Voice\SMASH Production\Hero voice lines.md`
- **Gist:** Every installed gameplay voice line by hero, kind and key, including Battle Beast's five batch-4 lines and their attribute naming.
- **Verdict:** APPLIED
- **Applies to:** S09; C5; CinemaCues264.Q.Beast324; QA-AUD-01; QA-AUD-02
- **How:** Battle Beast Ability2 (C, Lion's Roar) is "I was promised a true fight.", the line C5 places at 14.65 in S09 as `HeroVO_BattleBeast_Ability2`; the subtitle must equal its `VoiceLines214.TEXT`. The note lists no Thragg lines, so the Thragg table's `Kill_2` must be confirmed in Phase C, not taken from here.
- **Check:** QA-AUD-01, QA-AUD-02

### L08a-0013 · S05, K-05, K-06
- **Path:** `07 Game Design and Combat\SMASH Systems\INDEX.md`
- **Gist:** Game overview: systems list, the 0.9 ability-damage multiplier that also hits cinematic ultimates, and the M1 feel pass timing rules.
- **Verdict:** APPLIED
- **Applies to:** S05; K-05; K-06; C2; C7; UltimateConfig101; QA-ANI-02
- **How:** `SpiderCombat.Hit` scales ultimate damage by 0.9, so C7 copies the roster's pre-multiplier damage value and never compensates. The M1 pass sets strikes at 4–8 frames and impact holds of 0.03–0.12 s (finishers 0.065–0.12); our K-05 hold (0.050) and K-06 hold (0.067) sit inside that house range, K-06 at finisher weight.
- **Check:** QA-ANI-02, QA-DMG-01

### L08a-0014 · —
- **Path:** `07 Game Design and Combat\SMASH Systems\Leaderboards.md`
- **Gist:** Hall of Legends boards fed by a server event and ordered DataStores.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY; knockout counts come from the server damage path, which the cut does not change.
- **Check:** —

### L08a-0015 · —
- **Path:** `11 UI and UX\SMASH Production\Loading screen.md`
- **Gist:** Join loading screen that preloads essential UI and lobby assets in batches before SKIP appears.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI; the cut adds no UI art; its own preload of `Beast324Assets` and cue ids belongs to the director (brief §9.7).
- **Check:** —

### L08a-0016 · —
- **Path:** `07 Game Design and Combat\SMASH Systems\Match flow.md`
- **Gist:** Round phases, map vote, pre-placed maps with offsets, spawn protection and Credit rewards.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY; O324 sits far from every MapOffset arena, and round flow is untouched by an 18 s cut.
- **Check:** —

### L08a-0017 · —
- **Path:** `11 UI and UX\SMASH Production\Menus and UI.md`
- **Gist:** Main menu tabs, hold-TAB scoreboard and slanted health and ultimate fills.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI; the director hides the HUD during the cut and the `HeroMenuOpen` gate already blocks casting.
- **Check:** —

### L08a-0018 · B3, S02
- **Path:** `07 Game Design and Combat\SMASH Systems\Movement and speed tiers.md`
- **Gist:** Shared walk/sprint speeds, heavy and speedster tiers, flight speeds and per-hero flight time.
- **Verdict:** APPLIED
- **Applies to:** B3; S02; S03; C2; C3; K-03
- **How:** The default sprint of 26 studs/s is the in-game speed players know, so Battle Beast's B3 sprint at ≈26 studs/s (brief §7.1) reads as his normal run made heroic; Thragg is a flier (flight 28, sprint 38, 3.6 s meter), so his 40 studs/s dive reads as just above his gameplay flight sprint.
- **Check:** QA-ANI-06

### L08a-0019 · FX-BOOM, FX-SUN
- **Path:** `07 Game Design and Combat\SMASH Systems\Portals 322.md`
- **Gist:** Lobby and Batcave portals rebuilt from Beams, particles and trails only, with an electric palette, distance gating and halved low-graphics rates.
- **Verdict:** REFERENCE
- **Applies to:** C4; FX-BOOM; FX-CLASH; FX-SUN; BeastFX324; QA-VFX-04; QA-VFX-06
- **How:** The newest in-game non-mesh precedent: textures only from VFXTextures181/165, LightEmission ≤ 0.75, Lighting bloom threshold 1.35+, low graphics halves every rate. Proposal for C4: cap LightEmission at 0.75 on the FX-CLASH/FX-BOOM cores so the warm flash never zebras, matching the house value.
- **Check:** QA-VFX-04, QA-VFX-06

### L08a-0020 · C3, C8
- **Path:** `07 Game Design and Combat\SMASH Systems\Public release.md`
- **Gist:** The 60 public heroes, two public maps, FFA only and ten public skins.
- **Verdict:** APPLIED
- **Applies to:** C3; C8 Session A; QA-ANI-10
- **How:** Battle Beast, Thragg and Invincible are all public, so a public Thragg-on-Battle-Beast match (the canonical clash) is a real case; the target roster for the scale matrix is the 60 released heroes plus bots. The cut can start from Metropolis or Sunfall Village, both far from O324.
- **Check:** QA-ANI-10

### L08a-0021 · FX-LAUNCH, FX-DIVE
- **Path:** `07 Game Design and Combat\SMASH Systems\Q dash.md`
- **Gist:** Every hero's Q is a no-damage dash with a hero-themed effect kit; avatar copies were rejected.
- **Verdict:** APPLIED
- **Applies to:** FX-LAUNCH; FX-DIVE; FX-CLASH; C4
- **How:** In-game, Battle Beast's movement effect is a "ground push-off" and Thragg's is a sonic-boom ring. FX-LAUNCH keeps his sand push-off grammar and FX-DIVE/FX-CLASH use rings for the Viltrumite side, so players recognise both kits. No afterimages or avatar copies anywhere in the cut.
- **Check:** QA-VIS-02

### L08a-0022 · C7
- **Path:** `09 Physics and Networking\SMASH Production\Remotes and events.md`
- **Gist:** Every RemoteEvent, server bindable and shared attribute, including the Ultimate101 payload remote and `CinematicUntil`.
- **Verdict:** REFERENCE
- **Applies to:** C7; BeastDirector324; QA-CON-05
- **How:** The cut adds no remote: the payload arrives on the existing `Ultimate101` and protection uses the existing `CinematicUntil` character attribute. QA-CON-05's no-new-remotes scan uses this list as its baseline.
- **Check:** QA-CON-05

### L08a-0023 · C5, C7
- **Path:** `07 Game Design and Combat\SMASH Systems\SMASH Backstretch.md`
- **Gist:** Isolated physics racing mode; notes that the `Cinematic101Active` client attribute stands down the shoulder camera, HUDs, voice lines and weather.
- **Verdict:** APPLIED
- **Applies to:** C5; C7; BeastDirector324; QA-AUD-02; QA-LIF-02
- **How:** Setting `Cinematic101Active` already silences `HeroVoice200` gameplay lines and the weather client, so no arena barks or arena rain overlap the S09 line or the O324 sky. C8 confirms the attribute is cleared at the 17.80 restore so voice lines and weather return.
- **Check:** QA-LIF-02, QA-AUD-02

### L08a-0024 · —
- **Path:** `07 Game Design and Combat\SMASH Systems\SMASH Ricochet.md`
- **Gist:** Isolated bouncing hero-ball duel mode with its own lobby, simulation and DataStore.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY; a separate 2D mode with no ultimates or cutscene staging.
- **Check:** —

### L08a-0025 · —
- **Path:** `07 Game Design and Combat\SMASH Systems\Training AI.md`
- **Gist:** Training dummy bot near the north spawn, now removed on Metropolis and Kahndaq.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY; no dummy exists on the public maps, so C8's Play checklist should target arena bots instead.
- **Check:** —

### L08a-0026 · C8
- **Path:** `07 Game Design and Combat\SMASH Systems\Tutorial.md`
- **Gist:** Batcave tutorial with a Joker AI that takes the player's ultimate; the step completes when the ultimate scene deals damage or ends.
- **Verdict:** APPLIED
- **Applies to:** C8 Session A; QA-DMG-01; QA-LIF-01
- **How:** The tutorial Joker is never anchored because the ultimate harness treats anchored targets as disabled, and he has 1,000,000 HP. C8 can use the lobby-portal tutorial as an optional owner test: Battle Beast's ultimate on Joker must deal damage at 9.30 so the step completes, then Joker stands up.
- **Check:** QA-DMG-01

### L08a-0027 · global
- **Path:** `03 VFX\SMASH Production\VFX pipeline.md`
- **Gist:** FX135/Cues/VFX181 layers, VFX brief rules, and the HitFeedback198 red damage Highlight on hit rigs.
- **Verdict:** CONSTRAINT
- **Applies to:** C4; C8; BeastFX324; QA-VFX-01; QA-VFX-07
- **How:** Still binding: no gore, brands or text in textures; lights ≤ 3 (ours ≤ 2); never `require` FX135/Cues from an MCP call (it waits on GameClock150 and times out), which C8's harness must respect. HitFeedback198 flashes damaged rigs red; the real target is far from O324, but C8 confirms no red Highlight reaches the double at 9.30 (QA-VFX-07). Its geometry-only taste line is superseded by the 2026-10-17 non-mesh rule.
- **Check:** QA-VFX-01, QA-VFX-07

### L08a-0028 · S02, S09
- **Path:** `12 Audio and Voice\SMASH Production\Voice lines remaining 25 draft.md`
- **Gist:** Written, unrecorded drafts of five cues for 25 heroes, with delivery directions for Battle Beast, Thragg and Invincible.
- **Verdict:** REFERENCE
- **Applies to:** C5; S02; S09; CinemaCues264.Q.Beast324; QA-AUD-02
- **How:** The draft's Thragg "You were never a rival." and "You will yield." are the texts of C5's Thragg rows, and its directions (Battle Beast "deep and regal, delighted by a worthy opponent"; Thragg "imperious") fit S09 and S02. Captions must use the installed `VoiceLines214` text, not this draft; the draft also asks never to layer gameplay lines over an ultimate's dialogue.
- **Check:** QA-AUD-02

### L08a-0029 · —
- **Path:** `07 Game Design and Combat\SMASH Systems\Zombies survival.md`
- **Gist:** Co-op 100-wave zombie mode with boss tables and rewards.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY; zombies mode is hidden from the public and has no bearing on the cutscene.
- **Check:** —

## Heroes

### L08a-0030 · B1, B8, S08, global
- **Path:** `04 Characters and Pop Culture\SMASH Roster\Battle Beast.md`
- **Gist:** Battle Beast's game record: THRAGG'S RIVAL, colour 223/201/155, standard speed, mace kit (Skullsplitter, Lion's Roar, Bloodlust, Worthy Adversary), no skins, no cinematic ultimate yet.
- **Verdict:** APPLIED
- **Applies to:** B1; B8; S08b; FX-ROAR; FX-LAND1; C2; C4; C5; UltimateConfig101; QA-CON-01
- **How:** Character invariants for the cut: his tawny 223/201/155 is the key-light and grade anchor (no red "Bloodlust eyes" in this cut, QA-VFX-07); Lion's Roar (a cone that shoves and blows debris away) is why FX-ROAR pushes sand outward along the ground at 13.30; Skullsplitter's crater blow justifies the mace-head landing at 1.43. His G is already named "Worthy Adversary", the ultimate's name. He has no skins, so his double always wears the base wardrobe. The RMB Predator's Pounce line is stale (now Q dash rules).
- **Check:** QA-CON-01, QA-VFX-07

### L08a-0031 · —
- **Path:** `04 Characters and Pop Culture\SMASH Roster\INDEX.md`
- **Gist:** Heroes hub: lobby statues, the list of 23 cinematic ultimates and links to all 141 hero notes and the research database.
- **Verdict:** REFERENCE
- **Applies to:** C7; Cutscenes324
- **How:** Battle Beast is not among the listed cinematic ultimates, confirming this is his first finished one; after Phase C the list (and the owner badge via `Cutscenes324`) gains "Battle Beast: WORTHY ADVERSARY". No shot impact.
- **Check:** QA-CON-03

### L08a-0032 · B2, S02, S05
- **Path:** `04 Characters and Pop Culture\SMASH Roster\Invincible.md`
- **Gist:** Invincible's record: colour 251/210/67, flying-punch kit, the live v279 "Meteor Justice" 40 s cinematic, and the 324j/324p kit upgrades.
- **Verdict:** APPLIED
- **Applies to:** S02; S05; FX-DIVE; FX-CLASH; C3; C5; QA-CON-04
- **How:** v279 is the in-game precedent for a Viltrumite dive (0.4 s apex hold, accelerating dive into a crater), which C3 mirrors for the foe's 2.60–3.40 hold and tip-over. When the target is Invincible, the double keeps his look (Blue Suit skin included). v279 and the 324j/324p modules are protected: the cut must not touch them.
- **Check:** QA-CON-05

### L08a-0033 · S02, S05, FX-CLASH, FX-BOOM
- **Path:** `04 Characters and Pop Culture\SMASH Roster\Invincible\Upgrade 324.md`
- **Gist:** Invincible 324j/324p kit: hovering clips, non-mesh air booms with bright-plus-dark rings, gold contact glint, 0.06 s pose freeze, budgets and receipts from the Omni-Man frames.
- **Verdict:** APPLIED
- **Applies to:** S02; S04; S05; FX-DIVE; FX-CLASH; FX-BOOM; C3; C4; BeastFX324; QA-VFX-04; QA-VFX-07
- **How:** The game's existing Viltrumite construction: a bright thin ring (ring_sharp) followed 0.12 s later by a darker soft ring (LightEmission 0, rim colour 64/80/104), crescents around the hit, dust from the ground colour; FX-CLASH at 9.00 uses the same bright-plus-dark ring pair across the axis in tawny. Flight silhouette (lead arm forward, body diagonal, legs trailing) is TG_DIVE. Its 240-carrier and 1.6 s clear rules match our budget. Viewed frames `R7N_dKZyetI-flight-1.jpg` (271.5–274.0 s: diagonal flier, cape trailing; a pale broken-rim ring around the punch at 274.0) and `Media/Kit 324j/Studio 07` (small warm glint, thin ring at contact).
- **Check:** QA-VFX-04, QA-VFX-07, QA-VIS-02

### L08a-0034 · —
- **Path:** `04 Characters and Pop Culture\SMASH Roster\Other.md`
- **Gist:** Table of 55 non-DC/Marvel/anime heroes with franchise, role text and whether each has a cinematic ultimate.
- **Verdict:** REFERENCE
- **Applies to:** C3; C8
- **How:** Lists both Battle Beast and Thragg with no cinematic; useful only as the roster for C3's target-identity rule (any of these can be the foe, including large ones such as Godzilla or Optimus that sit near the scale ceiling).
- **Check:** QA-ANI-10

### L08a-0035 · B2, S02, K-05, K-06
- **Path:** `04 Characters and Pop Culture\SMASH Roster\Thragg.md`
- **Gist:** Thragg's record: VILTRUMITE WARLORD, colour 242/225/211, flight toggle (28/38, 3.6 s meter), grab-fly-slam G, no skins, no cinematic ultimate.
- **Verdict:** APPLIED
- **Applies to:** B2; S02; S04; S05; FX-DIVE; C3; C4; QA-VIS-02
- **How:** Character invariants for the canonical target: a real flier, so TG_APEX may hover (no leap needed when `Hero == "Thragg"`); his pale 242/225/211 reads as the sun-rimmed upper-right silhouette in the splash; his G (rocket 40 studs up, hurl into the earth) is exactly the vertical dive-and-crash grammar of B2 and K-07, now reversed against him. No skins, so his double is always the base costume with the fur collar.
- **Check:** QA-VIS-02, QA-CAM-10

## History

### L08a-0036 · —
- **Path:** `99 Vault Administration\History\2026-10-16 - Finished showcase studies and non-mesh VFX lab.md`
- **Gist:** Session summary: 22 notes, 249 timestamp samples and an offline sprite lab; Omni-Man gained official sampled motion evidence.
- **Verdict:** REFERENCE
- **Applies to:** C6; S02; S05
- **How:** Its only cut-relevant fact is provenance: the Omni-Man frames (M2, `R7N_dKZyetI-*`) were sampled officially in this session, so C6's M2 receipts rest on sampled stills, not continuous viewing. No value changes.
- **Check:** —

### L08a-0037 · C4, C2
- **Path:** `99 Vault Administration\History\2026-10-17 - Eclipse and Forge training.md`
- **Gist:** Record of the Eclipse Animator and VFX Forge training pass; the live Forge module emits with Finished but no Clear, and runtime compatibility is unverified.
- **Verdict:** CONSTRAINT
- **Applies to:** C4; C7; BeastFX324; QA-VFX-05
- **How:** Forge is authoring-only for this cut (brief §1.2-10): values are typed into `BeastFX324`, and teardown must disable and destroy our own emitters and trails rather than call a Clear method the live EmitModule lacks.
- **Check:** QA-VFX-05

### L08a-0038 · —
- **Path:** `99 Vault Administration\History\2026-10-17 - Studio capability and graph expansion.md`
- **Gist:** Record of the studio playbook, 23 Claude profiles and the 25,745-note graph audit; no live-game changes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; a vault-growth and tooling record with no value, rule or shot that the cut can use.
- **Check:** —

### L08a-0039 · global
- **Path:** `99 Vault Administration\History\Decisions.md`
- **Gist:** Standing project decisions: Studio is the source of truth, backups before edits, truth.json after imports, QAUlt188 for ultimate tests, never require game modules from MCP calls.
- **Verdict:** CONSTRAINT
- **Applies to:** C7; C8; BeastUltPreview324; QA-CON-05
- **How:** Binding for Phase C: back up every edited script as `_pre324v`, no Rojo, apply truth.json to any FBX (none expected), and C8's harness never `require`s game modules that yield on the game clock. The "effects from Blender geometry" row is superseded by the 2026-10-17 non-mesh rule (brief §1.2-4).
- **Check:** QA-CON-05, QA-VFX-01

### L08a-0040 · —
- **Path:** `99 Vault Administration\History\INDEX.md`
- **Gist:** History hub linking the timeline, feedback log, decisions, open issues and dated research records.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; a navigation page whose linked notes are ledgered individually.
- **Check:** —

### L08a-0041 · B1, S04, FX-SUN
- **Path:** `99 Vault Administration\History\Open issues.md`
- **Gist:** Everything requested but unverified, including the BattleBeast281 open items and the 2026-10-17 finding that Edit captures never render particles and far stages do not render from the lobby.
- **Verdict:** APPLIED
- **Applies to:** C1; C4; C5; C8; FX-SUN; QA-VIS-01; QA-VIS-02; BeastStage324
- **How:** Three direct inputs: (1) BB281 left the sun direction against the skybox glow and the mace scale unverified, which brief §4.4 G1 and C2's sB measurement now close; (2) Edit captures never show particles and a lobby Play preview does not draw stages at about 90,000 studs, so QA-VIS effects stills need the owner's Play session (O324 is at that distance); (3) "craters about 5.7 studs, owner may prefer bigger" and "director restore lacks a generation token" are lessons for FX-CRASH size and the 17.80 restore.
- **Check:** QA-VIS-02, QA-LIF-03

### L08a-0042 · S05, S06, global
- **Path:** `99 Vault Administration\History\Owner feedback log.md`
- **Gist:** Owner feedback by topic with reversals marked: glowing characters, lingering craters and red crack effects rejected, "hard to tell what's going on", strikes need wind-ups.
- **Verdict:** CONSTRAINT
- **Applies to:** S05; S06; FX-CRASH; FX-BOOM; C2; C4; QA-VFX-06; QA-VFX-07
- **How:** Each old complaint maps to a guard here: no glowing actors (key light ≤ brief 9.8 caps, QA-VFX-06), no red or black crack decals (QA-VFX-07; FX-CRASH uses sand and the 281 crater meshes), craters clear fast (the cut ends before they need to), every strike gets anticipation (BB_LOAD, the haymaker draw), and S06 stays wide and readable. The 2026-10-07 weapon-grip audit of Battle Beast's mace is why C2 measures the mace before the release.
- **Check:** QA-VFX-06, QA-VFX-07, QA-ANI-18

### L08a-0043 · S05, S01, global
- **Path:** `99 Vault Administration\History\Timeline.md`
- **Gist:** Dated build log of every update, including every cutscene's install, preview fixes, fluidity passes, camera-shake and lighting lessons, and the BattleBeast281 stop.
- **Verdict:** APPLIED
- **Applies to:** S01; S05; S06; C1; C2; C4; C7; BeastDirector324; QA-CAM-08; QA-ANI-16
- **How:** Lessons carried in: camera shake runs about 6 Hz as a push, not 18 Hz buzz, and per-hit kicks were removed except one push on big impacts (S05: one directional push per hit); joint rotations slerp, never per-Euler lerp; a 3.5 % FOV punch and background-only DOF at contact; hero-tinted lights ≤ 3; hold black until the set is loaded (no grey opening, S00); end fade pure black. BB281's candidate used mace scale 0.667 on standard R6 and failed on mace clipping and >45° steps, which C2's release and QA-ANI-02 now guard.
- **Check:** QA-CAM-08, QA-ANI-02, QA-ANI-16, QA-LIF-06

## References

### L08a-0044 · —
- **Path:** `91 Shared References\Reference Collections\Hall of Justice references.md`
- **Gist:** Seven owner images of Hall of Justice facades, rotunda and round table for the lobby build.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; lobby architecture references with no bearing on the colosseum ruins at O324.
- **Check:** —

### L08a-0045 · —
- **Path:** `91 Shared References\Reference Collections\INDEX.md`
- **Gist:** Hub of reference collections: UI, owner screenshots, cutscene/VFX playbook, Wydkendrixk study, research library, deep dive and visual hunt.
- **Verdict:** REFERENCE
- **Applies to:** C6; M4; M5
- **How:** Routes C6 to the two quality-bar sources the brief names (M5 `Cutscene and VFX references.md`, the Wydkendrixk study) and the owner clip library (M4); it adds no value itself.
- **Check:** —

### L08a-0046 · —
- **Path:** `91 Shared References\Reference Collections\Thumbnail and icon references.md`
- **Gist:** Owner thumbnail/icon art direction (illustrated blocky bodies, rim light, foreshortening) and the rejected AI split-face icon.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI; marketing art direction, not cutscene staging; its foreshortening ideas are already covered by the S04 worm's-eye brief.
- **Check:** —

### L08a-0047 · —
- **Path:** `91 Shared References\Reference Collections\Vault design references.md`
- **Gist:** Owner's knowledge-graph screenshots and the request for genuinely connected vault growth.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; vault organisation guidance with no production value for the cut.
- **Check:** —

### L08a-0048 · FX-LAUNCH, FX-BOOM, FX-LAND1
- **Path:** `91 Shared References\Reference Collections\VFX visual reference hunt.md`
- **Gist:** 28 sampled VFX showcases and tutorials plus artist breakdowns, with observed versus proposed notes on portals, slashes, explosions, ground spikes and stomp impacts.
- **Verdict:** REFERENCE
- **Applies to:** FX-LAUNCH; FX-LAND1; FX-BOOM; FX-CRASH; S06; C4
- **How:** Three construction lessons for C4: rising rocks take the floor's colour and dust stays low at their base (FX-LAUNCH torn rocks in sand tone); stagger core, perimeter, sparks and smoke instead of fading together (Atif timing, FX-BOOM); the stomp tutorial's layer order shockwave → wind → ground → flare → smoke fits FX-LAND1 and FX-CRASH. Marumi's long whiteout is the counterexample for 9.30. Viewed frames `TQZQRr7DCWE_contact_sheet.jpg` (green spikes inherit floor colour, grey dust low at the base).
- **Check:** QA-VFX-02, QA-VFX-06

## Research \ Deep Archive

### L08a-0049 · —
- **Path:** `90 Research Archive\Campaigns\Deep Archive\INDEX.md`
- **Gist:** Deep Archive hub: 84 local videos, 32 studies, curricula, tools and validation for battlegrounds-genre research.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; a hub whose studies are ledgered individually; its "apply later" rules (G-only control, approved locomotion) are already brief constraints.
- **Check:** —

### L08a-0050 · —
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Media\INDEX.md`
- **Gist:** Catalog of 80 downloaded tutorials and showcases with durations and review scope, mostly metadata-only.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; a media list. The camera talks it names ("50 Game Camera Mistakes", "Juicing Your Cameras With Math") are unwatched, so nothing can be cited from them.
- **Check:** —

### L08a-0051 · —
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Media\TikTok\INDEX.md`
- **Gist:** 48 TikTok discovery leads, four downloaded clips and six sampled references, most leads metadata-only.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; a lead list. The one relevant title, a "Haymaker VFX showcase", failed to download and has no reviewable frames.
- **Check:** —

### L08a-0052 · —
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Records\Validation.md`
- **Gist:** Integrity audit of the archive: links, hashes and decode checks pass; full viewing is not claimed.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; file-integrity evidence with no production content for the cut.
- **Check:** —

### L08a-0053 · —
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Scope correction.md`
- **Gist:** The mistaken raw Poly Haven asset pack was moved out of the vault; research and reference videos are the chosen scope.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; confirms no raw asset packs may be imported, which the no-upload rule (brief §1.2-3) already covers.
- **Check:** —

### L08a-0054 · S05, S08b, S09
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\AN09 Sound and visual accents as one action language.md`
- **Gist:** Sound and picture must agree on each action phase; separate attempt from confirmed contact; voice lines need a place; silence is a tool.
- **Verdict:** APPLIED
- **Applies to:** S05; S08b; S09; C5; CinemaCues264.Q.Beast324; QA-AUD-02; QA-AUD-03
- **How:** Basis for C5's choices: the 9.18–9.30 hush before K-06 (silence as contrast), K-05 and K-06 as one escalating stack where only the decisive blow gets `sub`, and the S09 line "I was promised a true fight." placed after the consequence (14.65, after roarEnd). Review rule for C8: listen to silent picture, audio alone, then combined, as three passes of the owner checklist.
- **Check:** QA-AUD-02, QA-AUD-03

### L08a-0055 · S04, S05, S06
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\Battlegrounds showcase visual observations.md`
- **Gist:** Six sampled battlegrounds showcases: effect-shape hierarchy, setup/release/aftermath contrast, and close-intermediate-wide shots answering different questions.
- **Verdict:** REFERENCE
- **Applies to:** S04; S05; S06; C1; C4
- **How:** The KJ-trailer lesson maps onto our run of shots: close for intent (S04b fists), intermediate for the body action (S05 medium-wide), wide for the result's extent (S06 above y 40). The Hollow Purple sample's sparse reset after the peak backs S06 letting the sky and sand return before S07.
- **Check:** QA-VIS-02

### L08a-0056 · FX-CRASH, FX-PILLAR
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\BG03 Destructible arenas and fair multiplayer presentation.md`
- **Gist:** Separate lasting gameplay state from cosmetic fragments; validate contacts server-side; captured characters must be released and restored on interruption.
- **Verdict:** CONSTRAINT
- **Applies to:** C7; C8; BeastDirector324; FX-PILLAR; QA-LIF-03; QA-DMG-01
- **How:** The one damage event lives in `UltimateService101` at 9.30, never on a cosmetic path; the cracked column, slabs and crater are cosmetic props in the staged ruins. Interrupts at 1.0, 6.5, 8.99, 9.31 and 13.0 must restore camera, doubles and props (QA-LIF-03).
- **Check:** QA-LIF-03, QA-DMG-01

### L08a-0057 · global
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\BG04 Teaching skill and measuring battlegrounds game feel.md`
- **Gist:** Onboarding and learning-event measurement for battlegrounds; cinematic appeal and repeated-play quality need separate reviews.
- **Verdict:** REFERENCE
- **Applies to:** global; C8
- **How:** Supports the 18 s length (brief §3.4): a long cinematic loses value when it repeatedly interrupts a crowded match. Proposal for C8: the owner watches the cut twice in a row and says whether the second viewing still feels short.
- **Check:** —

### L08a-0058 · —
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\Combat\Moveset identity and mastery.md`
- **Gist:** Character identity as recurring decisions, option maps, skill floors and ceilings, and G-only control in an arena.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY; kit-design theory. Its cinematic clause (participants only, no global pause) is already brief §9.2.
- **Check:** —

### L08a-0059 · —
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\INDEX.md`
- **Gist:** Index of the archive's curricula and studies.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; navigation only, its studies are ledgered where they appear in batches.
- **Check:** —

### L08a-0060 · S04, S07, S08a
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\Modeling\Model and map QA playbook.md`
- **Gist:** Review order for models and maps: silhouette, closest cinematic view, lighting test, import fidelity, collision intent and measured performance.
- **Verdict:** REFERENCE
- **Applies to:** S04; S07; S08a; C1; C8; BeastStage324; QA-VIS-02
- **How:** The reused 281 meshes were built for a 40 s sunset cut, not for our closest lenses: S04 hangs `BB281_Debris`/`Slab` pieces near a worm's-eye lens, S07 sits near the floor and S08a looks out of the crater. Proposal for C8: a QA-VIS still at each of those lenses checks the debris and crater meshes for facets (owner smooth-forms rule) before sign-off.
- **Check:** QA-VIS-02

### L08a-0061 · —
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\Modeling\Smooth sculpted forms - retopology and export.md`
- **Gist:** How to make organic props genuinely round: contour vs normals, segment counts by view, remeshing, bevels, UVs and measured export.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER; the cut builds no new meshes (brief §4.2); the faceting check on reused 281 props is carried by L08a-0060.
- **Check:** —

### L08a-0062 · FX-CLASH, FX-BOOM
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\VE01 Sprite and flipbook authoring for nonmesh effects.md`
- **Gist:** Design the sprite and flipbook life cycle before adding particle count; test against dark, medium and bright backgrounds at combat distance.
- **Verdict:** REFERENCE
- **Applies to:** FX-CLASH; FX-BOOM; C4; C8; BeastFX324; QA-VFX-06
- **How:** We author no textures (bank ids only), but the review method applies: for FX-CLASH and FX-BOOM compare the main sprite alone, main plus fragments, then the full stack, against the bright sunlit sky and sand of S05/S06 and on Low graphics. If the full stack hides either body, remove layers.
- **Check:** QA-VFX-06, QA-VIS-02

### L08a-0063 · FX-BOOM, FX-CLASH
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\VE02 Lightning trails and beams with readable power paths.md`
- **Gist:** Power paths need a clear origin, route and end; airborne hits should not leave a floating ground ring; keep screen flashes separate from world effects.
- **Verdict:** APPLIED
- **Applies to:** FX-CLASH; FX-BOOM; FX-DIVE; C4; QA-VFX-02
- **How:** K-05 and K-06 happen at K, 28 studs above the sand, so no ring may appear on the floor at the contact frame. C4 §4.9 already does this: BOOM_GROUND starts at 9.60, after BOOM_FRONT reaches the floor (0.2333 τ-s), so it reads as the shock arriving, not a template ring; keep it. The two warm flashes stay a director overlay, separate from the world rings.
- **Check:** QA-VFX-02, QA-VIS-02

### L08a-0064 · —
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\VE03 Materialization shields and disappearance states.md`
- **Gist:** Shields and constructs need formation, stable, struck and collapse states, and every temporary state needs a clean exit on interruption.
- **Verdict:** REFERENCE
- **Applies to:** C7; BeastFX324; QA-LIF-03
- **How:** No shields or constructs here; only the interruption rule transfers: hanging rocks, the dust dome and the roar ring each need an owner and a teardown path if the scene stops at 6.5 or 9.31.
- **Check:** QA-LIF-03, QA-VFX-05

### L08a-0065 · —
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\VE06 Modular kits UV density and material consistency.md`
- **Gist:** Modular arena kits with consistent pivots, texel density and trim sheets that preserve playable clearances.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER; no modular kit or texture work in this cut; the 281 set is reused as built.
- **Check:** —

### L08a-0066 · FX-LAUNCH, FX-SPRINT
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\VE07 Kahndaq sand rock and organic terrain transitions.md`
- **Gist:** Dusty sand arenas read through mass, erosion and warm mineral variation; leave open sand so dust reads; group rocks by cause.
- **Verdict:** REFERENCE
- **Applies to:** FX-LAUNCH; FX-SPRINT; FX-CRASH; C4; BeastStage324
- **How:** The flat floor (radius 59.5) is exactly the open sand that lets FX-SPRINT puffs and the FX-BOOM dust ring read; torn rocks should cluster at the launch crater (their cause), never scatter evenly. Check the sand and sandstone palette under the S04 sun and under a neutral light, as the note asks.
- **Check:** QA-VIS-02

### L08a-0067 · —
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\VE08 Gotham and Metropolis arena composition and navigation.md`
- **Gist:** Arena composition for Gotham and Metropolis: playable, scenic and skyline bands, engagement networks and landmark orientation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY; map-navigation design for city arenas, not the staged colosseum.
- **Check:** —

### L08a-0068 · S00, S05
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\VE10 Arena runtime budgets collision destruction and VFX readability.md`
- **Gist:** Test overlap, destruction, remote effects and cinematic return together; never assume a far cinematic set is loaded; average fps hides a hitch at contact.
- **Verdict:** APPLIED
- **Applies to:** S00; S05; C7; C8; BeastStage324; BeastDirector324; QA-FPS-01; QA-LIF-06; QA-PERF-01
- **How:** O324 is far from every arena, so readiness must check that `Beast324Assets` is actually present before fading up (black hold ≤ 1.00 s, stand-ins otherwise). C8 records frame time around 9.00–9.37, not the cut's average. Low-tier FX keep the essential cues (contact flash, ring, dust-dome edge) and drop decoration only.
- **Check:** QA-LIF-06, QA-FPS-01, QA-PERF-01

### L08a-0069 · —
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\VFX modeling and map curriculum INDEX.md`
- **Gist:** Curriculum index for VFX, modeling and map studies with 27 metadata-only tutorial candidates.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; navigation and an unwatched video list.
- **Check:** —

### L08a-0070 · —
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Tools\Plugins and tools.md`
- **Gist:** Downloaded but not installed plugin packages (camera rigs, Rigi-All, luau-lsp, Wally, F3X) and unavailable tools.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER; none of these tools is part of the 324 pipeline (Eclipse, Forge, offline Lua only).
- **Check:** —

### L08a-0071 · C4, C7
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Tools\VFX bootstrap compatibility.md`
- **Gist:** The live Forge runtime differs from upstream and from the old bootstrap's hardcoded version; never fabricate or replace EmitModule.
- **Verdict:** CONSTRAINT
- **Applies to:** C4; C7; BeastFX324
- **How:** `BeastFX324` drives native ParticleEmitter and Beam objects directly (copied from `SpiderFX323U`) and does not depend on any EmitModule helper the live runtime may lack; Forge stays an authoring aid only.
- **Check:** QA-CON-05

## Research \ Development Showcase Studies, Research index

### L08a-0072 · —
- **Path:** `90 Research Archive\Campaigns\Development Showcase Studies 2026-10-15\Duvall Drive - material coherence and intentional wear.md`
- **Gist:** Official Duvall Drive images: coherent material families, wear that follows a cause, and layered ground detail; dark mood can hide combat targets.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER; material and wear authoring for new environments; the cut reuses the 281 set as built and adds no surfaces.
- **Check:** —

### L08a-0073 · —
- **Path:** `90 Research Archive\Campaigns\Development Showcase Studies 2026-10-15\Evidence and provenance.md`
- **Gist:** Provenance record for seven official images and a sampled VALORANT trailer used by the showcase studies.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; hashes and review scope only.
- **Check:** —

### L08a-0074 · —
- **Path:** `90 Research Archive\Campaigns\Development Showcase Studies 2026-10-15\INDEX.md`
- **Gist:** Index of three showcase studies (Beyond the Dark, Duvall Drive, Arcane VALORANT) with evidence limits.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; navigation only.
- **Check:** —

### L08a-0075 · —
- **Path:** `90 Research Archive\Campaigns\INDEX.md`
- **Gist:** Top-level research hub routing to every research campaign and atlas in the vault.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; navigation only; the campaigns it lists are covered by batches B02–B04, B08a and B08b.
- **Check:** —

## Research \ Intensive Research 2026-10-15

### L08a-0076 · C6, S02
- **Path:** `04 Characters and Pop Culture\Intensive Research\Characters\INDEX.md`
- **Gist:** Candidate video links for all 141 roster names; only 19 have sampled scene evidence, Thragg among them; Battle Beast and Invincible have search metadata only.
- **Verdict:** REFERENCE
- **Applies to:** C6; C2; S02; M3
- **How:** Confirms the evidence gap C6 must state: the vault holds no reviewed Battle Beast motion (only unreviewed "Invincible VS" trailer links), so his performance rests on the owner's comic description, his game kit and the M2 Viltrumite frames. Thragg's only reviewed source is the teaser (M3, 16 samples).
- **Check:** —

### L08a-0077 · —
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\FINAL REPORT.md`
- **Gist:** Audit of the four-hour research pass: 54 videos, sampled-only evidence, 19 roster entries with scene samples, and stated limits.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; its evidence-level rules (sampled is not continuous viewing) are already brief §1.2-9 and plan §3.5.
- **Check:** —

### L08a-0078 · —
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\INDEX.md`
- **Gist:** Index of the intensive pass's 9 prompts and 35 studies.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; navigation only.
- **Check:** —

### L08a-0079 · —
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Media\INDEX.md`
- **Gist:** Table of 54 downloaded references with their sampled-review scope, including the Thragg teaser and the Megumin explosion showcase.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; a media list. The relevant entries (`ZmXJnIGPNh8`, `c_6YHwMt2cU`, `soA4M7Xx4LA`) are carried by their studies, L08a-0083, L08a-0095 and L08a-0097.
- **Check:** —

### L08a-0080 · S04, S05, global
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Prompts\AAA production master prompt.md`
- **Gist:** Reusable AAA brief: shot purpose before movement, partial orbits around a suspended beat, restoration as a lifecycle, flipbook fallbacks, FIXED/IMPROVED/TESTED/FOUND/NEXT reporting.
- **Verdict:** APPLIED
- **Applies to:** S04; S05; C1; C4; C7; C8; BeastDirector324; QA-LIF-03
- **How:** Its orbit guidance is S04 exactly: a deliberate partial orbit (about 40°) around a suspended beat contrasts the moving lens with a near-still world, and must keep the opponent's side unambiguous (QA-CAM-06). Roblox may drop flipbooks under memory pressure, so FX-CLASH/FX-BOOM must still read without them. Its "keep the geometry-led effect body" line is superseded by the 2026-10-17 non-mesh rule.
- **Check:** QA-CAM-06, QA-LIF-03, QA-VFX-01

### L08a-0081 · FX-CLASH, FX-BOOM, FX-ROAR
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Prompts\Non-mesh VFX production and evidence.md`
- **Gist:** Non-mesh VFX brief: layered responsibilities, impact tied to the approved event, designed recovery, negative space at heads and hands, and evidence states.
- **Verdict:** APPLIED
- **Applies to:** FX-CLASH; FX-BOOM; FX-ROAR; C4; BeastFX324; QA-VFX-02
- **How:** Three rules for C4: no FX-CLASH or FX-BOOM particle may brighten before the contact frame (9.00/9.30), keep clear space around both heads and the meeting fists at K, and give FX-ROAR negative space at Battle Beast's face (brief: nothing hides his face). Recovery effects must not read as a new threat after 10.55.
- **Check:** QA-VFX-02, QA-VIS-02

### L08a-0082 · FX-CLASH, FX-BOOM
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Prompts\Showcase driven VFX brief.md`
- **Gist:** Effect brief method: one-sentence visual target, four-role layer hierarchy, timing table, review with a still camera first, reduced-detail tier, five-way evaluation.
- **Verdict:** REFERENCE
- **Applies to:** FX-CLASH; FX-BOOM; C4; C8; QA-VIS-01
- **How:** Gives C4 the review anchors: write one sentence per hit (K-05: a thin tawny ring across the axis with a dark rim, gone in 0.3 s; K-06: a bigger double ring and a dust dome rolling out), and C8 judges each hit with shake off first (QA-VIS-01's effects-off pass), then on. Its "authored geometry for the effect body" line is superseded by the non-mesh rule.
- **Check:** QA-VIS-01, QA-CAM-08

### L08a-0083 · B4, B5, FX-BOOM, S06
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Explosion contraction release and screen occupancy.md`
- **Gist:** A busy preparation, then a visibly quieter interval, then a larger release and a low scale view make an explosion feel bigger; screen occupancy is a design variable.
- **Verdict:** APPLIED
- **Applies to:** B4; B5; S04; S05; S06; FX-SLOW; FX-BOOM; C4; C5; QA-VFX-04
- **How:** Our structure is this lesson: the slow-motion window (6.60–8.50) is the quiet contraction, the 9.18–9.30 audio hush the last held breath, and K-06 the release, with S06 low or high and wide so the dome reads against small bodies. Proposal for C4: review FX-BOOM with bloom off first, and cap its peak screen coverage so both bodies stay visible on the hit frames.
- **Check:** QA-VFX-04, QA-VFX-06, QA-VIS-02

### L08a-0084 · S01, S06, S09
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Film action and creature spectacle.md`
- **Gist:** Sampled film clips: heavy hero silhouettes against legible spaces, ground-to-sky scale, establish-deliver-recover structure, isolate camera shake as a separate decision.
- **Verdict:** REFERENCE
- **Applies to:** S01; S06; S09; C1
- **How:** Establish, deliver, recover maps onto S01–S03, S04–S06 and S07–S09. The Man of Steel samples (tiny figure above a horizon) support S02's small foe high in a bright sky before the dive. Its advice to compare clean, restrained and final shake versions becomes a C8 review step for S05.
- **Check:** QA-CAM-08, QA-VIS-02

### L08a-0085 · S00, S09
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Jujutsu domain spectacle and transition ownership.md`
- **Gist:** Domain-clash montage: whole-context changes make spectacle readable, but every transition needs an owner, duration, purpose and return path; full-screen white hides everything.
- **Verdict:** REFERENCE
- **Applies to:** S00; S09; C1; C7; BeastDirector324; QA-LIF-02
- **How:** Proposal for C1/C8: storyboard four frames (last gameplay view, S01's first frame, the splash peak, the first restored gameplay view after 18.00) and check facing, screen side and camera return. The black S00 and 17.50–17.80 cover are our clean context change; no white frame anywhere.
- **Check:** QA-LIF-02, QA-VFX-06

### L08a-0086 · FX-CLASH, FX-BOOM
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Lightning and green energy showcase design.md`
- **Gist:** Lightning and green showcases: one dominant value peak per event, reserve the broadest form for the strongest beat, and test against pale backgrounds.
- **Verdict:** REFERENCE
- **Applies to:** FX-CLASH; FX-BOOM; C4; QA-VFX-06
- **How:** Supports the escalation: FX-CLASH (K-05) stays the smaller peak so FX-BOOM (K-06) has room to be the broadest form; each hit gets exactly one value peak. The sandstone and pale sky behind S05 are the "pale stone" case, so ring contrast comes from the dark rim, not more brightness.
- **Check:** QA-VFX-06

### L08a-0087 · —
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Loadout callouts and progressive disclosure.md`
- **Gist:** Sci-fi loadout UI: overview versus detail, leader-line callouts, state ownership for rapid selection.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI; menu design with no use in a HUD-hidden cutscene.
- **Check:** —

### L08a-0088 · —
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Magneto field effects and controlled gesture.md`
- **Gist:** Magneto spotlight: restrained gesture commanding large forces, visible metal separate from energy, cape not hiding the hand.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; magnetic identity work for another hero; no flight, clash or roar idea transfers beyond what L08a-0086 already carries.
- **Check:** —

### L08a-0089 · —
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Night city composition and arena map readability.md`
- **Gist:** Night city flythrough: light following routes, landmarks, clear ground planes for combat, character colour tests against the map.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY; Gotham arena readability, not the daylight colosseum set.
- **Check:** —

### L08a-0090 · B1, K-01
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Optimus Prime weight support and mechanical acting.md`
- **Gist:** Protective acting: weight shown through support, contact and attention, not slowness; a contact ledger for every support; rigid plates on believable pivots.
- **Verdict:** REFERENCE
- **Applies to:** B1; K-01; C2; C3
- **How:** Its contact-ledger rows (hand, surface, start, held interval, release condition) are what C2 needs for the mace: mace head on the sand 1.43–1.80, hand constraint to the grip until the release at 1.80, then the fist opens. "Weight without slowness" backs a fast heavy landing with a short settle rather than any slow motion outside B4.
- **Check:** QA-ANI-05

### L08a-0091 · FX-SUN, FX-SETTLE
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Portal structure and non-mesh atmosphere.md`
- **Gist:** Portal showcase: a stable solid anchor with slower outer rhythm, medium inner energy and fast small sparks; keep bright fragments off heads.
- **Verdict:** REFERENCE
- **Applies to:** FX-SUN; FX-SETTLE; FX-WIND; C4
- **How:** The rhythm hierarchy fits our persistent layers: FX-SUN is the stable anchor (near-static glow), haze drifts slowly, FX-WIND motes move fastest and smallest, so the sky never shimmers as one mass. Bright motes stay away from both heads in S09.
- **Check:** QA-VIS-02

### L08a-0092 · —
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Sebastian whale summon and water scale.md`
- **Gist:** Blue-whale component study for Sebastian's summon: silhouette first, a scale witness, and water as several events.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; creature and water design for another hero; the scale-witness idea is already in brief S06 (small bodies under the dome).
- **Check:** —

### L08a-0093 · —
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Sentry power states and Cyborg machinery.md`
- **Gist:** Sentry's gold and Void states and Cyborg's mechanical cannon sequence, with identity verification.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; power-state and machinery design for other heroes with no transferable flight, clash or impact staging.
- **Check:** —

### L08a-0094 · —
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Spatial inventory and readable world interfaces.md`
- **Gist:** Spatial inventory showcase: panel placement beside the character, stable reading rectangles, layout states.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI; inventory interface design, irrelevant to a cutscene with the HUD hidden.
- **Check:** —

### L08a-0095 · B2, S02, S04, S09
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Thragg presence and character identity discipline.md`
- **Gist:** Thragg teaser study: authority through staging (above a lower plane, one dominant silhouette, stillness broken by a chosen change), force without gore, identity discipline.
- **Verdict:** APPLIED
- **Applies to:** B2; S02; S03; S04; S09; C1; C3; C6; M3; QA-CAM-10
- **How:** Basis of TG_APEX: hold still high above the arena, one dominant silhouette (cape or broad shoulders) against a clean bright sky, a small head turn toward Battle Beast before the body commits (2.60–3.40), no shuffling. Force is told by trajectory, air and the crater, never injury. Viewed frames `ZmXJnIGPNh8-s4-overview-sheet.jpg`: 8.438 frontal flight with cape spread wide; 10.312 cape silhouette against a bright destroyed background; 17.812 a tiny red figure floating above broken columns and smoke, close to our S02 apex over the ruins (its red ground is not taken).
- **Check:** QA-CAM-10, QA-VIS-02

### L08a-0096 · —
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\TikTok showcases and layered effects.md`
- **Gist:** Four TikTok showcases and a method: name the strongest shape, find the quietest and loudest moments, evaluate at three distances.
- **Verdict:** REFERENCE
- **Applies to:** C4; C8; FX-BOOM
- **How:** Its three-distance review (beauty view, combat view, distant view) becomes for this cut the S05 medium, the S06 wide and the S04b close view of the same boom layers; its "one target and one risk per reference" format suits C6 receipts.
- **Check:** QA-VIS-02

### L08a-0097 · B1, K-01, B5
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Weapon mass and the twelve principles.md`
- **Gist:** Roblox weapon practice reel: a long hammer used as a temporary support and pivot; twelve principles as review questions for heavy weapons and grip releases.
- **Verdict:** APPLIED
- **Applies to:** B1; K-01; B5; C2; C4; QA-ANI-05; QA-ANI-12
- **How:** Direct precedent for the three-point landing on the mace head: block the head's ground contact first and pose the body around it, verify the head stays put over 1.43–1.80, and animate the release at 1.80 as a visible fist opening rather than a hand sliding off the grip. For the haymaker, track fist, pelvis and head arcs separately. Viewed frames `soA4M7Xx4LA-s5-target-sheet.jpg` (33.267–33.700 body raised on the shaft with the head planted; 34.133 low crouch beside the upright head).
- **Check:** QA-ANI-05, QA-ANI-12, QA-ANI-14

## Research \ Motion Manga and Character Atlas 2026-10-17

### L08a-0098 · B3, K-04, B7, K-08
- **Path:** `04 Characters and Pop Culture\Motion Atlas\Character Combat Profiles\Black Panther - poised pounces and kinetic punctuation.md`
- **Gist:** T'Challa profile: composed attention broken by selected pounces; a pounce needs compression, commitment, airborne interval and planned reception on rigid R6.
- **Verdict:** REFERENCE
- **Applies to:** B3; K-04; B7; K-08; C2; QA-ANI-08; QA-ANI-09
- **How:** The pounce grammar transfers to Battle Beast's launch and landing: BB_LOAD compresses by lowering the root and pitching the thighs into the torso (no splay), the launch at 6.20 commits along one visible line, and BB_FERAL_LAND at L2 is a planned reception, not a last airborne key dissolving into a crouch. A permanent crouch would erase the contrast, so he stands tall in S08–S09.
- **Check:** QA-ANI-08, QA-ANI-09

### L08a-0099 · B1, K-01
- **Path:** `04 Characters and Pop Culture\Motion Atlas\Character Combat Profiles\Captain America - shield ownership and grounded initiative.md`
- **Gist:** Steve Rogers profile: one persistent prop organizes the phrase; release, travel, return and recapture are separate ownership phases; cancellations must not delete the equipped prop.
- **Verdict:** REFERENCE
- **Applies to:** B1; K-01; C2; C7; BeastDirector324; QA-LIF-02
- **How:** The mace is our persistent prop with three ownership states: gripped (vault), gripped and planted (1.43–1.80), released and standing (1.80 onward). The detach happens on the double only and must never touch the real character's `MaceGrip135F` rig; a teardown or interrupt removes the anchored double mace without affecting the live hero's equipped mace (QA-LIF-02).
- **Check:** QA-LIF-02, QA-ANI-05

### L08a-0100 · —
- **Path:** `04 Characters and Pop Culture\Motion Atlas\Character Combat Profiles\INDEX.md`
- **Gist:** Index of six character combat profiles and the shared rules: rigid R6, whole-body kicks, non-mesh effects, G-only control denial.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; navigation; its shared rules are owner rules already in the brief (§1.2).
- **Check:** —

### L08a-0101 · —
- **Path:** `04 Characters and Pop Culture\Motion Atlas\Character Combat Profiles\Spider-Man - elastic routes and readable acrobatics.md`
- **Gist:** Peter Parker profile: route ingenuity through anchors, earned airborne silhouettes and clear landings; version boundaries against Miles and symbiote footage.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; web-route identity for Spider-Man; its landing and route ideas are carried for this cut by L08a-0098 and L08a-0118.
- **Check:** —

### L08a-0102 · —
- **Path:** `04 Characters and Pop Culture\Motion Atlas\Character Combat Profiles\Wolverine - compact claw pressure and deliberate recovery.md`
- **Gist:** Logan profile: compact pressure with distinct claw paths, footprints planned before each rake, no windmilling.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; claw-pressure identity for Wolverine, with no flight, clash or roar idea that transfers.
- **Check:** —

### L08a-0103 · —
- **Path:** `90 Research Archive\Campaigns\Motion Manga and Character Atlas 2026-10-17\Graph growth report.md`
- **Gist:** Audit of note, link and byte growth for the motion atlas campaign.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; vault metrics only.
- **Check:** —

### L08a-0104 · —
- **Path:** `90 Research Archive\Campaigns\Motion Manga and Character Atlas 2026-10-17\INDEX.md`
- **Gist:** Atlas home: real motion, manga/anime craft, combat profiles and Blender references, with current owner precedence.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; navigation; its owner-precedence block restates brief §1.2-4 and §1.2-7.
- **Check:** —

### L08a-0105 · S04, FX-DIVE, FX-SLOW
- **Path:** `02 R6 Animation\Motion Atlas\Manga Anime and Cartoon\02 Separate body action lines from speed-line decoration.md`
- **Gist:** Body action line, limb path and speed streaks are different objects; keep a protected-gap map; each effect layer has one job and one direction.
- **Verdict:** APPLIED
- **Applies to:** S04; S05; FX-DIVE; FX-SLOW; FX-LAUNCH; C1; C2; C4; QA-CAM-10
- **How:** Proposal for C1/C4: a protected-gap map for the splash frame (8.10–8.40): the gap between the two fists (with the sun just below it), Battle Beast's face clear of his drawn-back arm, and the foe's head clear of FX-DIVE streaks. FX-DIVE streaks align with the dive line, FX-SLOW wakes with each body's travel, and no streak crosses a face. These are spatial streaks in the world, never a comic speed-line overlay (brief §1.2-8).
- **Check:** QA-CAM-10, QA-VIS-02

### L08a-0106 · global, C7
- **Path:** `02 R6 Animation\Motion Atlas\Manga Anime and Cartoon\04 Turn exposure planning into an editable R6 performance ledger.md`
- **Gist:** Keep pose ids, semantic event ids, time with a declared clock, and channel groups separate so retiming moves every dependent event.
- **Verdict:** APPLIED
- **Applies to:** C2; C5; C7; BeastData324; CinemaCues264.Q.Beast324; QA-CON-02; QA-AUD-04
- **How:** Our event table already works this way: named events (§8.3) drive audio, flashes and FX, and C7's real-to-τ table declares both clocks. Applied rule: every cue, flash and FX row keys to an event name plus offset, never a bare time, so a C2 retime of land1 (F±0.08) moves its `dragonStep`, `sledge` and FX-LAND1 rows with it. Frame counts are stated at 60 fps.
- **Check:** QA-CON-02, QA-AUD-04

### L08a-0107 · B8, B9, S09
- **Path:** `02 R6 Animation\Motion Atlas\Manga Anime and Cartoon\05 Give rigid characters weight personality and scene cohesion.md`
- **Gist:** Weight and personality come from preparation, resistance and settle; design a scene key and three performance verbs; keep secondary motion subordinate.
- **Verdict:** APPLIED
- **Applies to:** B8; B9; S09; C1; C2; C4; FX-SETTLE
- **How:** Proposal for C2: Battle Beast's verbs are "sense, load, crush", each tied to a visible pose (head snap at 2.25, BB_LOAD at 5.85, BB_HAYMAKER at 9.30). S09 is the scene key: one silhouette on the rim against the sun, the foe below as second read; mane motion stays subordinate to the head (within the 2° noise cap) so it never competes with his face.
- **Check:** QA-ANI-16, QA-VIS-02

### L08a-0108 · —
- **Path:** `02 R6 Animation\Motion Atlas\Manga Anime and Cartoon\INDEX.md`
- **Gist:** Index of six manga, anime and cartoon production studies with their evidence limits.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; navigation only.
- **Check:** —

### L08a-0109 · —
- **Path:** `90 Research Archive\Campaigns\Motion Manga and Character Atlas 2026-10-17\Owner expansion brief.md`
- **Gist:** Owner request to grow the vault toward a dense graph with real motion, manga and character identity research.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; a research-scope record with no production value.
- **Check:** —

### L08a-0110 · K-01, K-03
- **Path:** `14 Studio Production\Motion Atlas\Production Bridges\01 Boxing support meets shield ownership.md`
- **Gist:** Ownership rows for prop, striking arm and support; a prop changes state exactly once; pivots, steps and slides are different contact modes.
- **Verdict:** REFERENCE
- **Applies to:** K-01; K-03; K-09; C2; QA-ANI-05
- **How:** Two transfers: the mace changes from attached to free exactly once (1.80), with the receiving pose (hand opening) beginning before the change; and every sprint plant (K-03) and rim step (K-09…K-11) is labelled pivot, step or declared slide, because a pin held through an intended step creates the root pop the owner dislikes.
- **Check:** QA-ANI-05, QA-ANI-06

### L08a-0111 · B2, B3, S03
- **Path:** `14 Studio Production\Motion Atlas\Production Bridges\02 Parkour support becomes a readable web route.md`
- **Gist:** Build a route card (start support, takeoff, anchor, release, landing) and an uncut diagnostic before choosing cinematic cuts.
- **Verdict:** REFERENCE
- **Applies to:** B2; B3; S02; S03; C1; C3; C8; QA-ANI-14
- **How:** Proposal for C8: before reviewing the cut version, render one uncut wide diagnostic of the whole approach (vault P0→L1, sprint, launch L→K and the dive Apex→K) from a fixed high camera, so a discontinuity hidden by the 2.60 or 4.40 cut is caught. Each route has a declared takeoff and landing region.
- **Check:** QA-ANI-14, QA-CAM-01

### L08a-0112 · K-04
- **Path:** `14 Studio Production\Motion Atlas\Production Bridges\03 A shield kick with a real chamber and a clear return.md`
- **Gist:** Kick phrase with a defensive prop: pose cards, support ledger, separate support, body and communication failures; close a planted interval at takeoff.
- **Verdict:** REFERENCE
- **Applies to:** K-04; B3; C2; QA-ANI-05
- **How:** One transfer: at the launch (6.20) the K-04 crouch plants end exactly at toe-off and an airborne interval begins; a plant left active into takeoff pushes the error into the torso as a pop. Tag the intended thigh-into-torso overlap of BB_LOAD so a generic anti-clipping pass does not remove it.
- **Check:** QA-ANI-05, QA-ANI-16

### L08a-0113 · FX-CLASH
- **Path:** `14 Studio Production\Motion Atlas\Production Bridges\04 Manga action paths become honest claw trails.md`
- **Gist:** Effects follow the real weapon path; contact accents sit at the verified contact region and are never the only evidence of a hit.
- **Verdict:** REFERENCE
- **Applies to:** FX-CLASH; FX-BOOM; K-05; K-06; C4; QA-ANI-10
- **How:** FX-CLASH is born at the K-05 knuckle point and FX-BOOM at the K-06 chest witness; review the poses one frame before and after each accent with effects hidden, so the fists visibly meet (≤ 0.2) without the flash doing the work.
- **Check:** QA-ANI-10, QA-VIS-01

### L08a-0114 · B5, B8
- **Path:** `14 Studio Production\Motion Atlas\Production Bridges\05 Character identity survives the same movement problem.md`
- **Gist:** Give heroes the same neutral problem and check that identity comes from motion, with textures and effects hidden, not from costume.
- **Verdict:** REFERENCE
- **Applies to:** C2; C3; C8; QA-VIS-01
- **How:** Proposal for C8's effects-off pass: a viewer describes the two bodies before naming them; Battle Beast should read as the heavier predator (forward-leaning, ground-loaded) and the foe as the cold flier (still, upright, then diving), even in grey.
- **Check:** QA-VIS-01

### L08a-0115 · —
- **Path:** `14 Studio Production\Motion Atlas\Production Bridges\INDEX.md`
- **Gist:** Index of six original production-bridge exercises.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; navigation only.
- **Check:** —

### L08a-0116 · B5, K-05, K-06, B9
- **Path:** `02 R6 Animation\Motion Atlas\Real Motion\01 Boxing guard and weight transfer as a readable R6 performance.md`
- **Gist:** Coach footage: one arm extends while the other guards, the trunk turns, a heel lifts; author five poses, one leading event, and a quiet guard rather than constant jitter.
- **Verdict:** APPLIED
- **Applies to:** B5; K-05; K-06; B9; C2; QA-ANI-16
- **How:** The two punches are planned as five-pose phrases (guard, commitment, extension, recoil, recovered): at K-05 the left fist leads while the right is already drawn back; at K-06 the trunk turns into the right haymaker while the left returns. No body shake at each peak. S09's stance uses one slow breathing influence and one attention change (the head turn to the sun), not noise on every joint.
- **Check:** QA-ANI-02, QA-ANI-16

### L08a-0117 · B3, B7
- **Path:** `02 R6 Animation\Motion Atlas\Real Motion\02 Kicking support rotation and recovery without imaginary knees.md`
- **Gist:** Kukkiwon kick samples: chamber, extension, refold and replacement step; R6 uses intended thigh-torso overlap, no imaginary knee; separate slide, penetration and facing errors.
- **Verdict:** REFERENCE
- **Applies to:** B3; B7; K-08; C2; QA-ANI-07; QA-ANI-09
- **How:** No kicks in this cut, but the R6 chamber construction is how BB_LOAD and BB_FERAL_LAND read as bent knees (owner standard); C2 checks those two poses for the three separate errors (support slide, sole penetration of the sand, facing detached from the target).
- **Check:** QA-ANI-07, QA-ANI-09

### L08a-0118 · B1, S01
- **Path:** `02 R6 Animation\Motion Atlas\Real Motion\05 Parkour trajectories and changing support for rigid avatars.md`
- **Gist:** Parkour run samples: write the support story first; separate root travel from body rotation; hand supports need entry, hold and release poses.
- **Verdict:** APPLIED
- **Applies to:** B1; S01; K-01; C2; QA-ANI-14
- **How:** The vault over the arcade wall (0.30–1.43) is a support story: release from the wall top before P0, a ballistic root on a clean parabola (gCine 60), body rotation (arms flung forward, legs tucked) authored on top of it, then the three-point reception at L1. Root travel stays one curve however the pose changes (QA-ANI-14).
- **Check:** QA-ANI-14, QA-ANI-03

### L08a-0119 · —
- **Path:** `02 R6 Animation\Motion Atlas\Real Motion\INDEX.md`
- **Gist:** Index of six real-motion studies and their source videos.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; navigation only.
- **Check:** —

## Research \ Non-mesh VFX Production 2026-10-16

### L08a-0120 · —
- **Path:** `03 VFX\Non-mesh Production\Completion and validation.md`
- **Gist:** Audit of the first non-mesh production pass: 20 notes, recipes, engine studies, five sampled references, an offline lifecycle lab.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; counts and validation; the usable content is in the notes ledgered below.
- **Check:** —

### L08a-0121 · FX-VAULT, FX-LAND1, FX-ROAR
- **Path:** `03 VFX\Non-mesh Production\Design Recipes\01 Hellfire tongues and detached smoke.md`
- **Gist:** Ghost Rider fire recipe: source-attached flame, detached world-space smoke and embers, separate textures per material, stop births before letting residue finish.
- **Verdict:** REFERENCE
- **Applies to:** FX-VAULT; FX-LAND1; FX-ROAR; C4; BeastFX324
- **How:** The source-locked versus detached choice is explicit per row: FX-VAULT sand peels off his moving body into world space (never locked to him, so it does not snap back when he lands), and FX-LAND1 and FX-ROAR dust are born at the contact and then stay in the arena. Stopping a row means stopping births first and letting the dust finish, unless the 17.80 restore forces a hard clear.
- **Check:** QA-VFX-05

### L08a-0122 · —
- **Path:** `03 VFX\Non-mesh Production\Design Recipes\04 Lightning with stable connections and brief branches.md`
- **Gist:** Thor/Flash lightning recipe: a seeded stable main path with subordinate brief branches, separated shape and brightness experiments.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; lightning networks for Thor and Flash; no lightning in this cut.
- **Check:** —

### L08a-0123 · —
- **Path:** `03 VFX\Non-mesh Production\Design Recipes\05 Spatial magic with an open center.md`
- **Gist:** Doctor Strange casting frame from world-space beam arcs with an open center; edge-on rings lose width.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; spatial magic for another hero. Its edge-on warning is already handled by C4, which intends FX-CLASH to read as a pale sheet edge-on from the S05 side lens.
- **Check:** —

### L08a-0124 · —
- **Path:** `03 VFX\Non-mesh Production\Design Recipes\INDEX.md`
- **Gist:** Index of six first-pass non-mesh recipes and the shared cancellation contract.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; navigation; the cancellation contract it points to is ledgered at L08a-0128.
- **Check:** —

### L08a-0125 · FX-SUN
- **Path:** `03 VFX\Non-mesh Production\Engine and Lifecycle\02 Beam paths need attachment axes and texture units.md`
- **Gist:** Beam paths come from attachment X axes and CurveSize; TextureSpeed is UV cycles per second; reset every property on reuse.
- **Verdict:** REFERENCE
- **Applies to:** FX-SUN; C4; C7; BeastFX324; QA-VFX-09
- **How:** C4 builds its rows from particles, not Beams. If FX-SUN or any later row uses a Beam, its TextureSpeed is in UV cycles per real second and ignores particle TimeScale, so inside the slow window it would keep flowing at full speed unless FX multiplies it by `C.Rate(t)` (FX-SUN is the one row meant to stay on real time).
- **Check:** QA-VFX-09

### L08a-0126 · FX-SLOW
- **Path:** `03 VFX\Non-mesh Production\Engine and Lifecycle\03 Trails preserve history until the lifecycle clears it.md`
- **Gist:** Trails record movement history; Lifetime, MinLength and WidthScale are distinct; teleports and pool reuse need disable, Clear and rebind.
- **Verdict:** CONSTRAINT
- **Applies to:** FX-SLOW; S04; C4; C7; BeastFX324; QA-VFX-09; QA-ANI-19
- **How:** Trail has no TimeScale: its segment Lifetime runs on real seconds, so a trail on a body during the 0.1-rate window would shrink to a stub and then smear on release. Keep C4's decision of no limb smears; any later trail must scale Lifetime by the rate or be off from 6.40 to 8.75. Doubles teleported to O324 must not carry a live trail across.
- **Check:** QA-VFX-09, QA-ANI-19

### L08a-0127 · FX-CLASH, FX-BOOM, FX-CRASH
- **Path:** `03 VFX\Non-mesh Production\Engine and Lifecycle\04 Flipbook lifetime and texture sampling change the performance.md`
- **Gist:** OneShot flipbooks spread over particle lifetime; clients may disable flipbooks under memory pressure; keep a meaningful static fallback.
- **Verdict:** CONSTRAINT
- **Applies to:** FX-CLASH; FX-BOOM; FX-CRASH; C4; BeastFX324; QA-VFX-03
- **How:** Any bank flipbook used (smoke, dust) runs OneShot over its lifetime, so the TimeScale slow-down stretches it correctly inside S04. Because flipbooks can be switched off on weak clients, the essential read of K-05 and K-06 (core, ring, dust edge) must come from non-flipbook rows.
- **Check:** QA-VFX-03, QA-VIS-02

### L08a-0128 · global
- **Path:** `03 VFX\Non-mesh Production\Engine and Lifecycle\05 Separate effect birth cancellation and replay authority.md`
- **Gist:** Every cast owns a lifetime with soft and hard stops; stale callbacks must not revive retired effects; late observers reconstruct the current phase instead of replaying missed births.
- **Verdict:** APPLIED
- **Applies to:** C4; C7; BeastFX324; BeastDirector324; QA-LIF-03; QA-LIF-04
- **How:** Backs three `BeastFX324` rules copied from 323: a burst fires only inside its (prev, cur] window with LATE 0.25 (a late client skips an expired burst rather than firing it now), re-arm only on rewind, and every row belongs to one director generation, so a stale callback after an interrupt at 9.31 cannot touch the next cast. Soft stop at normal end; hard clear at 17.80 or on interrupt.
- **Check:** QA-LIF-03, QA-LIF-04

### L08a-0129 · S05, global
- **Path:** `03 VFX\Non-mesh Production\Engine and Lifecycle\06 Measure non-mesh cost without erasing the attack.md`
- **Gist:** Non-mesh is not automatically cheap; measure frame-time distributions, warm versus first use, and build quality tiers around meaning.
- **Verdict:** APPLIED
- **Applies to:** S05; S06; C4; C8; BeastDirector324; QA-PERF-01; QA-FPS-01; QA-ACC-01
- **How:** C8 measures a cold first run (textures not yet cached) and a warm second run separately, and reads the worst frames around 9.00–9.60, where the boom, dome and ground ring overlap. Low tier keeps contact core, ring and dome edge; it drops peels, wakes and motes first (C4 §3.8).
- **Check:** QA-PERF-01, QA-FPS-01

### L08a-0130 · —
- **Path:** `03 VFX\Non-mesh Production\Engine and Lifecycle\07 Verify Forge editor runtime and export as separate contracts.md`
- **Gist:** Forge editor, export and runtime are separate contracts; Finished is not visual extinction; EmitDuration and speed curves are ambiguous.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE; carried by L08a-0071 (no EmitModule dependency in `BeastFX324`, Forge is an authoring bench only).
- **Check:** —

### L08a-0131 · —
- **Path:** `03 VFX\Non-mesh Production\Engine and Lifecycle\INDEX.md`
- **Gist:** Index of seven first-pass engine and lifecycle contracts.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; navigation only.
- **Check:** —

### L08a-0132 · —
- **Path:** `03 VFX\Non-mesh Production\Expansion 02\Completion and validation.md`
- **Gist:** Audit of the second non-mesh pass that doubled every tracked category.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; counts and limits only.
- **Check:** —

### L08a-0133 · —
- **Path:** `03 VFX\Non-mesh Production\Expansion 02\Design Recipes\01 Water momentum and frost deposition.md`
- **Gist:** Water and frost recipe: liquid spine, breaking crest, detached drops, contact foam, cold breath and frost growth with distinct grammars.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; Aquaman, Poseidon and Superman material studies; no water or frost in this cut.
- **Check:** —

### L08a-0134 · FX-DIVE, FX-SLOW, S02
- **Path:** `03 VFX\Non-mesh Production\Expansion 02\Design Recipes\03 Projectile wakes and air-pressure intervals.md`
- **Gist:** Wakes must stay behind the real path; pressure collars need a reason (departure, acceleration, close pass); build path frames that survive near-vertical travel.
- **Verdict:** APPLIED
- **Applies to:** FX-DIVE; FX-SLOW; FX-LAUNCH; S02; S03; S04; C4; C7; BeastFX324
- **How:** Two transfers. (1) Battle Beast rises at about 73° above horizontal from 6.20, so a velocity-aligned carrier built with a world-up look-at is near degenerate; Proposal for C7: build RISE_WAKE's frame with a fallback reference axis (A x) when |v̂·up| > 0.9. (2) Proposal for C4: let DIVE_WAKE shed its first strong ring at diveCommit (3.40) and one as he passes the S02 lens (4.30), then the steady stream, so the rings read as pressure events rather than a tunnel; no ground dust under a dive 30+ studs up.
- **Check:** QA-VIS-02, QA-ANI-14

### L08a-0135 · —
- **Path:** `03 VFX\Non-mesh Production\Expansion 02\Design Recipes\04 Poison acid and smoke with different visual grammar.md`
- **Gist:** Joker gas versus acid versus smoke: distinct material grammars, readable hazard boundaries, clouds with sightlines.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; hazard-cloud design for another hero; the dust dome's "frontier, not a wall" rule already sits in C4 §4.9.
- **Check:** —

### L08a-0136 · global
- **Path:** `03 VFX\Non-mesh Production\Expansion 02\Design Recipes\05 Teleport handoffs and honest dissolve illusions.md`
- **Gist:** Teleport handoffs: separate departure and arrival instances, never drag residue, and restore only the visibility changes this cast owns.
- **Verdict:** APPLIED
- **Applies to:** C7; BeastStage324; BeastDirector324; QA-LIF-02; QA-LIF-03
- **How:** The stage hides other players and dresses the doubles; restoration must save prior values and restore only what this cast changed, keyed to its generation, so an old cast's cleanup cannot reveal parts a newer cast or another system hid (the open "restore lacks a generation token" item, CLEANUP-07).
- **Check:** QA-LIF-02, QA-LIF-03

### L08a-0137 · FX-WIND, FX-SETTLE
- **Path:** `03 VFX\Non-mesh Production\Expansion 02\Design Recipes\06 Weather layers that respect the arena.md`
- **Gist:** Weather at three scales; local gusts use local particle motion, never Workspace.GlobalWind; camera-following birth regions must not drag live particles.
- **Verdict:** CONSTRAINT
- **Applies to:** FX-WIND; FX-SETTLE; FX-ROAR; C4; BeastStage324; QA-LIF-02
- **How:** FX-WIND and FX-ROAR push dust with particle acceleration and speed, never by writing `Workspace.GlobalWind` (a shared property outside the Lighting snapshot). If motes are born around the camera, the birth box moves but emitted motes stay world-space, checked on S04's moving orbit. `WindAffectsDrag` stays off.
- **Check:** QA-LIF-02, QA-VIS-02

### L08a-0138 · —
- **Path:** `03 VFX\Non-mesh Production\Expansion 02\Design Recipes\INDEX.md`
- **Gist:** Index of six expansion recipes (water, shield, wakes, poison, teleport, weather).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; navigation only.
- **Check:** —

### L08a-0139 · global
- **Path:** `03 VFX\Non-mesh Production\Expansion 02\Engine and Lifecycle\01 Texture alpha is a production contract not a glow fix.md`
- **Gist:** Alpha interpretation, silhouette and tint behaviour decide how a texture reads; a strongly coloured source resists a new tint.
- **Verdict:** APPLIED
- **Applies to:** C4; C8; BeastFX324; QA-VFX-07; QA-VFX-01
- **How:** Tint multiplies the texture, so a bank texture whose own pixels are red would still read red under a tawny `Color`. Proposal for C4/C8: use only neutral (white or grey) bank textures for every tinted row, and extend QA-VFX-07 to list each row's texture id with a note of its base hue, because the hue probe reads emitter colours only.
- **Check:** QA-VFX-07

### L08a-0140 · global
- **Path:** `03 VFX\Non-mesh Production\Expansion 02\Engine and Lifecycle\03 Own screen feedback lights and highlights without hijacking the scene.md`
- **Gist:** One owner per shared property, owned post-effect instances only, survive camera replacement, and never let screen treatment repair weak motion.
- **Verdict:** APPLIED
- **Applies to:** C4; C7; BeastDirector324; QA-LIF-02; QA-LIF-05; QA-ACC-01
- **How:** The director owns its own ColorCorrection, Bloom, DepthOfField and flash instances and removes only those at 17.80; Lighting values are restored from the snapshot, not to presumed defaults. Flash and shake read ReducedFlashes and CameraShake settings before they start (QA-CAM-08). Low graphics may drop post effects, so no information may live only in the grade.
- **Check:** QA-LIF-02, QA-LIF-05, QA-CAM-08

### L08a-0141 · S00
- **Path:** `03 VFX\Non-mesh Production\Expansion 02\Engine and Lifecycle\04 Prepare assets and streamed targets before the effect deadline.md`
- **Gist:** Readiness has four states; PreloadAsync reports per-asset status without erroring; suppress obsolete bursts instead of playing them late.
- **Verdict:** APPLIED
- **Applies to:** S00; C5; C7; BeastDirector324; QA-LIF-06
- **How:** The director preloads the cue ids and the texture ids of `Beast324Assets` and records each callback status; a failed texture selects the stand-in path, not a stall. If readiness ends late, the scene plays from the current server time (the readiness hold is black ≤ 1.00 s and the audio does not wait), never restarting from 0.
- **Check:** QA-LIF-06, QA-AUD-01

### L08a-0142 · global
- **Path:** `03 VFX\Non-mesh Production\Expansion 02\Engine and Lifecycle\05 Replicate approved effect intent without trusting cosmetic claims.md`
- **Gist:** Replicate a bounded approved effect meaning, never arbitrary commands; separate input intent from approved outcome; give late events a relevance policy.
- **Verdict:** CONSTRAINT
- **Applies to:** C7; BeastDirector324; UltimateConfig101; QA-CON-05
- **How:** The cut adds no remote: the server's existing `{caster, target, id}` payload is the approved intent, the client plays only effects from its local `BeastData324` catalog, and damage stays the server's single event at 9.30. Nothing in the effect path can move or damage a player.
- **Check:** QA-CON-05, QA-DMG-01

### L08a-0143 · —
- **Path:** `03 VFX\Non-mesh Production\Expansion 02\Engine and Lifecycle\INDEX.md`
- **Gist:** Index of seven expansion engine studies.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; navigation only.
- **Check:** —

### L08a-0144 · —
- **Path:** `03 VFX\Non-mesh Production\Expansion 02\INDEX.md`
- **Gist:** Expansion 02 hub routing production questions to recipes, engine studies, visual studies and the lab.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; navigation only.
- **Check:** —

### L08a-0145 · K-05, K-06
- **Path:** `03 VFX\Non-mesh Production\Expansion 02\Lab\Atlas integrity and temporal sampling counterexamples.md`
- **Gist:** Offline lab: a one-cell peak is missed at 30 Hz but seen at 60 Hz; essential cues must not live in one fragile frame.
- **Verdict:** APPLIED
- **Applies to:** K-05; K-06; C4; C7; QA-FPS-01; QA-VFX-03
- **How:** Our two essential beats are protected the right way: the hit-stop holds keep each contact frame on screen for 3 and 4 frames, and the warm flashes are latched like 323 so a 30 Hz client still shows them. QA-VFX-03 (30/60/144 Hz agree within 10 %) is the in-engine version of this counterexample.
- **Check:** QA-VFX-03, QA-FPS-01

### L08a-0146 · —
- **Path:** `03 VFX\Non-mesh Production\Expansion 02\Lab\INDEX.md`
- **Gist:** One-line index of the atlas integrity lab.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; navigation only.
- **Check:** —

### L08a-0147 · C8
- **Path:** `03 VFX\Non-mesh Production\Expansion 02\Prompts\Claude non-mesh failure-driven authoring protocol.md`
- **Gist:** Iterate from falsifiable visual questions, a hypothesis ledger, plain/essential/complete comparisons and the worst frame, not the best one.
- **Verdict:** APPLIED
- **Applies to:** C8; QA-VIS-01; QA-VIS-02; QA-VIS-03
- **How:** Proposal for C8's QA-VIS: one falsifiable question per shot (S04: are both torsos in their thirds with the sun between them? S05: do the fists meet before any flash? S06: is the foe readable through the dome by 10.20?) and a "worst frame" still beside the best one for each.
- **Check:** QA-VIS-02, QA-CAM-10

### L08a-0148 · —
- **Path:** `03 VFX\Non-mesh Production\Expansion 02\Prompts\INDEX.md`
- **Gist:** One-line index of the failure-driven protocol.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; navigation only.
- **Check:** —

### L08a-0149 · —
- **Path:** `03 VFX\Non-mesh Production\Expansion 02\References\INDEX.md`
- **Gist:** Receipt table for the five expansion visual references and one unavailable source.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; provenance only.
- **Check:** —

### L08a-0150 · —
- **Path:** `03 VFX\Non-mesh Production\Expansion 02\Visual Studies\01 Ice moveset separates gathering filaments from solid aftermath.md`
- **Gist:** Ice moveset samples: gathering filaments, a ground contact swirl, a bright vertical release, then persistent solid ice.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; frost-move design; its gather-release-residue phasing is already C4 §1.6.
- **Check:** —

### L08a-0151 · global
- **Path:** `03 VFX\Non-mesh Production\Expansion 02\Visual Studies\02 Flipbook library previews reveal contour and context differences.md`
- **Gist:** A flipbook catalog shows contour families (smoke, fire, lightning, water); choose textures by visual job, check the strongest cell is visible at the lifetime used.
- **Verdict:** REFERENCE
- **Applies to:** C4; BeastFX324; QA-VIS-02
- **How:** When C4 picks bank textures, choose by job (airborne sand dust, ground dust wall, chips, ring) rather than element name, and check each chosen flipbook's peak cell is actually visible at the row's lifetime and at TimeScale 0.1. A swirling texture on a moving particle doubles motion; keep rotation low on the hanging S04 dust.
- **Check:** QA-VIS-02

### L08a-0152 · —
- **Path:** `03 VFX\Non-mesh Production\Expansion 02\Visual Studies\03 Lightning flipbook authoring from path to engine preview.md`
- **Gist:** After Effects lightning strip authoring through export to a Studio ParticleEmitter.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER; offline texture authoring; the cut creates and uploads no textures (brief §1.2-3).
- **Check:** —

### L08a-0153 · —
- **Path:** `03 VFX\Non-mesh Production\Expansion 02\Visual Studies\05 Portal opening and collapse use different visual sentences.md`
- **Gist:** Unity portal samples: opening and collapse are different visual sentences, not mechanical reversals.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE; the portal staging lesson is carried by L08a-0091; no portal appears in this cut.
- **Check:** —

### L08a-0154 · —
- **Path:** `03 VFX\Non-mesh Production\Expansion 02\Visual Studies\INDEX.md`
- **Gist:** Index of five expansion visual studies.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; navigation only.
- **Check:** —

### L08a-0155 · —
- **Path:** `03 VFX\Non-mesh Production\INDEX.md`
- **Gist:** Non-mesh production atlas hub with a question-to-note routing table and evidence boundaries.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; navigation; its "non-mesh means no custom effect mesh, not no geometry" definition matches brief §1.2-4.
- **Check:** —

### L08a-0156 · global
- **Path:** `03 VFX\Non-mesh Production\Prompts\Claude non-mesh VFX production brief.md`
- **Gist:** Working brief: one-sentence required read per effect and a per-layer table of job, representation, carrier, space, orientation, timeline, hierarchy, lifecycle and reduced tier.
- **Verdict:** APPLIED
- **Applies to:** C4; BeastFX324; QA-VFX-01; QA-VFX-04
- **How:** C4's `fx` rows already carry most columns (carrier, space, orientation, τ window); this brief adds two the build sheet should keep per row: the one-sentence read (for example FX-CLASH "the lesser beat: a pale sheet between two fists") and the reduced-tier action (keep, halve or drop), so Low and ReducedFlashes behaviour is reviewable row by row.
- **Check:** QA-VFX-04, QA-ACC-01

### L08a-0157 · —
- **Path:** `03 VFX\Non-mesh Production\Visual Studies\01 Three beam treatments and their competing shapes.md`
- **Gist:** Three beam showcases differ in width, edge and terminal mass, not only colour; contact groups follow the real outcome.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE; no beams in this cut; the contact-at-real-outcome rule is carried by L08a-0113.
- **Check:** —

### L08a-0158 · K-05, K-06, S05
- **Path:** `03 VFX\Non-mesh Production\Visual Studies\03 Vxse phase changes revealed by targeted samples.md`
- **Gist:** Targeted 0.1 s samples caught a small held charge giving scale to a wide release that broad sampling missed; near-white frames are failure probes.
- **Verdict:** APPLIED
- **Applies to:** S05; K-05; K-06; FX-BOOM; C8; QA-VIS-02; QA-VFX-06
- **How:** Proposal for C8: capture the hits at frame spacing (8.95–9.40, every frame) rather than at the K-ids alone, since the decisive changes sit within a few frames. Compare FX-BOOM versions at equal peak brightness so a revision cannot pass by being brighter, and check no near-white frame appears when two clients or a slow client catch up.
- **Check:** QA-VIS-02, QA-VFX-06

### L08a-0159 · —
- **Path:** `03 VFX\Non-mesh Production\Visual Studies\04 Trail and Beam construction visible in the editor.md`
- **Gist:** Tutorial frames confirm native Trail and Beam construction; plain-surface tests before texture.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE; Trail and Beam lifecycle points for this cut are carried by L08a-0125 and L08a-0126.
- **Check:** —

### L08a-0160 · FX-BOOM, FX-ROAR
- **Path:** `03 VFX\Non-mesh Production\Visual Studies\05 Particle shape tests as controlled comparisons.md`
- **Gist:** Birth distribution (Disc ring) and velocity (outward) are different controls; reduced rates can turn a ring into a dotted bracelet.
- **Verdict:** APPLIED
- **Applies to:** FX-BOOM; FX-ROAR; FX-LAND1; C4; QA-ACC-01; QA-VFX-04
- **How:** BOOM_GROUND's dust wall and FX-ROAR's pressure ring are Disc births with outward speed; on Low (rates halved) check that the ring still reads as a continuous front, and if it beads, raise particle size or lower rate on secondary rows instead. Reset or relabel the population between test variants in the harness.
- **Check:** QA-ACC-01, QA-VIS-02

### L08a-0161 · —
- **Path:** `03 VFX\Non-mesh Production\Visual Studies\INDEX.md`
- **Gist:** Index of five first-pass visual studies.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; navigation only.
- **Check:** —

## Research \ Plugin Ecosystem and Game Studies 2026-10-17

### L08a-0162 · —
- **Path:** `90 Research Archive\Campaigns\Plugin Ecosystem and Game Studies 2026-10-17\Articles websites and source provenance.md`
- **Gist:** Source-handling method: separate observation, author claim and SMASH proposal; resolve tool identity; keep dates and versions with every conclusion.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; evidence-handling rules already required by plan §3.5 and the reference-receipt format of the chapters.
- **Check:** —

### L08a-0163 · C2
- **Path:** `90 Research Archive\Campaigns\Plugin Ecosystem and Game Studies 2026-10-17\Eclipse beginner tutorial visual study.md`
- **Gist:** Sampled Eclipse walkthrough: rig inclusion, FPS, mirroring, camera, IK/FK, easing and export; an editable project and an export are different deliverables.
- **Verdict:** REFERENCE
- **Applies to:** C2; C8; BeastData324
- **How:** Eclipse is the review and authoring bench for the poses (brief §1.2-10): declare 60 fps in the project before keying, and treat the Eclipse project and the values typed into `BeastData324` as separate artefacts, re-checking the three key poses (BB_LOAD, BB_RISE_PUNCH, BB_ROAR) after transfer.
- **Check:** QA-ANI-16

### L08a-0164 · —
- **Path:** `90 Research Archive\Campaigns\Plugin Ecosystem and Game Studies 2026-10-17\Eclipse community troubleshooting.md`
- **Gist:** Community reports of loop-seam pauses, mirror problems and camera jumps in Eclipse, with a diagnostic plan.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER; authoring-tool troubleshooting for loops and mirrored cycles; the cut has no loops and its camera is composer data, not an Eclipse camera.
- **Check:** —

### L08a-0165 · —
- **Path:** `90 Research Archive\Campaigns\Plugin Ecosystem and Game Studies 2026-10-17\Forge community integration troubleshooting.md`
- **Gist:** A Forge user's runtime emit problem and a one-change-at-a-time diagnostic sequence.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE; the no-EmitModule rule is carried by L08a-0071.
- **Check:** —

### L08a-0166 · FX-SLOW, B4
- **Path:** `90 Research Archive\Campaigns\Plugin Ecosystem and Game Studies 2026-10-17\GitHub releases and unmerged features.md`
- **Gist:** Release-note snapshot for Eclipse Video and Forge; Pause/Resume is an unmerged proposal; slow motion needs a stated behaviour for every separate clock.
- **Verdict:** APPLIED
- **Applies to:** B4; FX-SLOW; C4; C5; C7; BeastFX324; QA-FPS-02; QA-VFX-09
- **How:** The slow motion is built clock by clock, never with a pause call: bodies and particles on τ (TimeScale = rate), camera arc, flashes, shake and the server timeline on real t, audio on real t with slowed copies (C5 §4). Forge's proposed Pause/Resume is not used anywhere.
- **Check:** QA-FPS-02, QA-VFX-09

### L08a-0167 · FX-CLASH, FX-BOOM, FX-CRASH
- **Path:** `90 Research Archive\Campaigns\Plugin Ecosystem and Game Studies 2026-10-17\Heroes Battlegrounds kick and effect decay.md`
- **Gist:** Heroes Battlegrounds samples: a short dominant peak, a near-whiteout that hides the pose, then substantial clearing; the core should end before the residue.
- **Verdict:** REFERENCE
- **Applies to:** FX-CLASH; FX-BOOM; FX-CRASH; C4; QA-VFX-06
- **How:** Counterexample and model in one sheet: our K-06 peak must never reach the 39.8 s whiteout state that erased the kicker's body (QA-VFX-06 zebra ≤ 0.5 %); the core dies before the dust, and the frame is readable again within about a second, as in 40.85 s. The 37.0 s frame (tilted floor slabs around a downed target) is a good look for the FX-CRASH heaved slabs. Viewed frames `Media/heroes-kick-sheet.jpg` (37.0–42.95 s).
- **Check:** QA-VFX-06, QA-VIS-02

### L08a-0168 · —
- **Path:** `90 Research Archive\Campaigns\Plugin Ecosystem and Game Studies 2026-10-17\INDEX.md`
- **Gist:** Index of thirteen plugin-ecosystem and battleground studies with media records.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; navigation only.
- **Check:** —

### L08a-0169 · C8
- **Path:** `90 Research Archive\Campaigns\Plugin Ecosystem and Game Studies 2026-10-17\Non-mesh depth and readability lab.md`
- **Gist:** Six unrun experiments: depth from a second camera at right angles, cue timing ledger, readability by reviewers, budget, identity and lifecycle.
- **Verdict:** REFERENCE
- **Applies to:** C4; C8; QA-VIS-02
- **How:** Two experiments fit C8's effects review: view FX-CLASH and FX-BOOM from S05 and from a second camera at right angles (S04's orbit end gives one) to catch planes that vanish edge-on; and ask a reviewer to name origin, direction and the moment each hit's effect has ended. Battle Beast's identity cue is sand and pressure, not a recoloured generic ring.
- **Check:** QA-VIS-02

### L08a-0170 · C2, C4
- **Path:** `90 Research Archive\Campaigns\Plugin Ecosystem and Game Studies 2026-10-17\Reference driven Eclipse and Forge prompt.md`
- **Gist:** Reusable Eclipse and Forge production instruction: block with effects off and a fixed camera, minimal readable effect first, then cinematography; no assumed tool APIs.
- **Verdict:** REFERENCE
- **Applies to:** C2; C4; C1; QA-VIS-01
- **How:** Matches brief §9.9's build order (camera-only pass with mannequins, bodies with effects off, then VFX). Its explicit warning "do not hide contact behind a sustained whiteout" is the K-06 rule; its no-afterimage and G-only reminders hold for this cut too.
- **Check:** QA-VIS-01, QA-VFX-06

### L08a-0171 · —
- **Path:** `90 Research Archive\Campaigns\Plugin Ecosystem and Game Studies 2026-10-17\TikTok creator tests and showcase leads.md`
- **Gist:** Browser snapshots of Eclipse and Forge TikTok tests; downloads failed; attribution separated from appearance.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; discovery leads and attribution notes with no staging or effect idea for this cut.
- **Check:** —

## Research \ Quality Expansion

### L08a-0172 · —
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\Character index.md`
- **Gist:** Index of the per-hero quality-expansion dossiers with their shared evidence limits.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; navigation only; the relevant dossiers are ledgered individually below.
- **Check:** —

### L08a-0173 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Aang.md`
- **Gist:** Aang dossier: airbending flow, glider and Avatar State staging for his own kit.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; elemental air grammar with no flight, clash or impact idea this cut needs.
- **Check:** —

### L08a-0174 · K-07, K-08, FX-LAND1, FX-LAND2
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Ant-Man.md`
- **Gist:** Ant-Man dossier: size-change readability; a giant stomp must show the foot at impact and dust must not hide the contact.
- **Verdict:** REFERENCE
- **Applies to:** FX-LAND1; FX-LAND2; S01; S07; QA-VFX-08
- **How:** The stomp rule transfers to Battle Beast's landings: at 1.43 (S01) and the S07 landing the feet and the planted mace stay readable at the contact frame, and FX-LAND sand rises after the foot plants, staying below knee height for its first frames.
- **Check:** QA-VFX-08

### L08a-0175 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Aquaman.md`
- **Gist:** Aquaman dossier: trident handling, water summons and ocean-king authority.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; water and trident grammar; nothing transfers to a desert sky clash.
- **Check:** —

### L08a-0176 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Arman Tsarukyan.md`
- **Gist:** Real fighter dossier: grappling, takedowns and separating biography from game fiction.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; real-athlete grappling notes with no aerial or roar idea for this cut.
- **Check:** —

### L08a-0177 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Ash Ketchum.md`
- **Gist:** Ash Ketchum dossier: trainer-and-partner staging, Pokémon summons, earnest voice.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; trainer-companion staging; no single-body clash or impact lesson applies.
- **Check:** —

### L08a-0178 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\A-Train.md`
- **Gist:** A-Train dossier: super-speed streaks, ground-level running and arrogance in voice.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; speedster streak grammar; BB_SPRINT is a heavy sprint, not a blur.
- **Check:** —

### L08a-0179 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Atrocitus.md`
- **Gist:** Atrocitus dossier: Red Lantern rage plasma, constructs and red-dominant palette.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; red rage-plasma look is barred here by QA-VFX-07 anyway.
- **Check:** —

### L08a-0180 · S05, K-06
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Bane.md`
- **Gist:** Bane dossier: heavy blows read through support, torso then arm; keep both bodies in frame before cutting closer.
- **Verdict:** REFERENCE
- **Applies to:** S05; K-05; K-06; BB_HAYMAKER; QA-VIS-02
- **How:** BB_HAYMAKER should drive from the planted support through torso rotation before the arm extends, so the 9.30 blow reads as mass; S05 keeps both bodies in frame (pair 22.5 studs at 9.00) and the cut stays wide rather than inserting a closer lens before K-06.
- **Check:** QA-VIS-02

### L08a-0181 · S04
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Batman.md`
- **Gist:** Batman dossier: cape silhouette, glide and gadget staging; show the cape underside or side before orbiting.
- **Verdict:** REFERENCE
- **Applies to:** S04; QA-VIS-01
- **How:** When the opponent wears a cape, the S04 orbit should reveal it from the side before passing behind, so the cloth reads as a shape instead of a flat sheet facing camera. Add a caped target to the C8 target matrix.
- **Check:** QA-VIS-01

### L08a-0182 · S01, S08b, B8, global
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Battle Beast.md`
- **Gist:** Battle Beast dossier: forward lean without collapsing the spine, readable face, grouped mane masses, roar as pressure, Bloodlust as posture not red aura.
- **Verdict:** APPLIED
- **Applies to:** BB_SPRINT; BB_LOAD; BB_ROAR; FX-ROAR; S08b; B8; BeastData324; QA-VIS-01; QA-VFX-07
- **How:** Lean comes from hips and shoulders with the neck kept long; the mouth stays closed until BB_ROAR at 13.30, so the roar is a contrast, not a permanent face. Mane is grouped masses with sky visible around jaw and shoulders; FX-ROAR is a pressure ring plus displaced sand, never a red aura. Validate mane clearance and grip against small and tall opponents. The dossier's original line is unrecorded, so it is not used.
- **Check:** QA-VIS-01, QA-VFX-07

### L08a-0183 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Beast Boy.md`
- **Gist:** Beast Boy dossier: animal transformations, green palette and comic timing.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; shape-shifting transitions; nothing transfers to a non-transforming beast fighter.
- **Check:** —

### L08a-0184 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Ben 10.md`
- **Gist:** Ben 10 dossier: Omnitrix transformation flash, alien forms and kid-hero voice.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; transformation-flash grammar with no clash, flight or roar lesson.
- **Check:** —

### L08a-0185 · TG_APEX, S02
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Black Adam.md`
- **Gist:** Black Adam dossier: lightning, divine authority, and a hover that reads as intentional suspension with no foot scraping.
- **Verdict:** REFERENCE
- **Applies to:** TG_APEX; S02; QA-VIS-01
- **How:** For flying targets, the TG_APEX hold in S02 should look chosen: feet relaxed below the body, no paddling and no floor-seeking toes, so the later tip-over into TG_DIVE reads as a decision.
- **Check:** QA-VIS-01

### L08a-0186 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Black Panther.md`
- **Gist:** Black Panther dossier: vibranium kinetic absorption, agile claws, royal poise.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; kinetic-release suit grammar; the cut's impact is pure muscle, not stored energy.
- **Check:** —

### L08a-0187 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Blue Beetle.md`
- **Gist:** Blue Beetle dossier: scarab armour weapons, blue energy and teenage voice.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; armour-weapon morphing with no transferable staging for this cut.
- **Check:** —

### L08a-0188 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Boba Fett.md`
- **Gist:** Boba Fett dossier: jetpack hops, blaster and gadget staging, terse voice.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; jetpack and ranged gadget grammar; no unpowered leap or clash lesson.
- **Check:** —

### L08a-0189 · S01, B8
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Bowser.md`
- **Gist:** Bowser dossier: heavy body, shell and fire; keep feet and hands visible at landings; quiet anticipation makes a later roar land.
- **Verdict:** REFERENCE
- **Applies to:** S01; S07; B8; BB_FERAL_LAND; BB_ROAR
- **How:** Supports two existing choices: BB_FERAL_LAND keeps hands and feet in frame at 1.43, and the hush from 9.18 through the S07 rise keeps vocal effort low so the 13.30 roar is the loudest voice event.
- **Check:** QA-AUD-03

### L08a-0190 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Captain America.md`
- **Gist:** Captain America dossier: shield throws, ricochets, disciplined soldier stance.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; shield projectile and ricochet grammar; nothing transfers to bare-fist clash.
- **Check:** —

### L08a-0191 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Carnage.md`
- **Gist:** Carnage dossier: symbiote tendrils, chaotic red forms and horror tone.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; red tendril horror imagery conflicts with QA-VFX-07 and transfers nothing.
- **Check:** —

### L08a-0192 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Chainsaw Man.md`
- **Gist:** Chainsaw Man dossier: blade-limb transformation, ripcord cue and gore limits.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; chainsaw-limb and gore grammar; this cut is bloodless and blade-free.
- **Check:** —

### L08a-0193 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Cristiano Ronaldo.md`
- **Gist:** Real footballer dossier: free-kick stance, ball contact and celebration separation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; real-athlete ball mechanics; no flight, clash or roar idea applies.
- **Check:** —

### L08a-0194 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Cyborg.md`
- **Gist:** Cyborg dossier: sonic cannon, tech interfaces and half-machine silhouette.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; cannon and interface grammar with nothing for a melee beast cut.
- **Check:** —

### L08a-0195 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Cyclops.md`
- **Gist:** Cyclops dossier: optic blast origin at the visor, tactical leadership voice.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; beam-from-visor grammar; this cut has no beams.
- **Check:** —

### L08a-0196 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Daredevil.md`
- **Gist:** Daredevil dossier: radar-sense visualisation, billy clubs and close-quarters rhythm.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; sense-visualisation and street-fight grammar; no transferable aerial clash idea.
- **Check:** —

### L08a-0197 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Darkseid.md`
- **Gist:** Darkseid dossier: Omega Beams, tyrant stillness and cosmic menace.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; beam-and-stillness tyranny; Thragg's authority is covered by Thragg's own notes.
- **Check:** —

### L08a-0198 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Darth Maul.md`
- **Gist:** Darth Maul dossier: double-bladed saber choreography and acrobatic aggression.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; saber choreography; no weapon clash exists in this cut.
- **Check:** —

### L08a-0199 · S09, S08b
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Darth Vader.md`
- **Gist:** Darth Vader dossier: measured menace; frame beside a strong vertical architectural edge with open space toward the opponent.
- **Verdict:** REFERENCE
- **Applies to:** S09; S08b; QA-CAM-05
- **How:** S09's end frame can place Battle Beast against a standing column edge with the open side of frame toward the downed target, so the composition points at the opponent; confirm against S09's existing column and rim layout before changing anything.
- **Check:** QA-CAM-05

### L08a-0200 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Deadpool.md`
- **Gist:** Deadpool dossier: fourth-wall comedy, katanas and guns, irreverent voice.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; comedic fourth-wall staging opposes this cut's serious honour tone.
- **Check:** —

### L08a-0201 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Deathstroke.md`
- **Gist:** Deathstroke dossier: tactical mercenary, sword and firearm precision.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; precise weapon choreography; nothing transfers to bare-fisted aerial combat.
- **Check:** —

### L08a-0202 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Dexter Morgan.md`
- **Gist:** Dexter Morgan dossier: restrained menace, procedural ritual, violence limits.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; procedural-thriller tone and limits; no combat staging this cut can use.
- **Check:** —

### L08a-0203 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Doctor Doom.md`
- **Gist:** Doctor Doom dossier: armoured sorcerer-monarch, mystic and tech blasts.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; mystic-tech blast grammar with no melee or flight lesson.
- **Check:** —

### L08a-0204 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Doctor Octopus.md`
- **Gist:** Doctor Octopus dossier: four mechanical arms, independent limb timing.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; extra-limb choreography; irrelevant to two humanoid fighters.
- **Check:** —

### L08a-0205 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Doctor Strange.md`
- **Gist:** Doctor Strange dossier: spell geometry, portals and mystic gestures.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; spell-geometry graphics; this cut forbids glyph-style rings.
- **Check:** —

### L08a-0206 · FX-LAUNCH, FX-LAND1, FX-CRASH
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Doomsday.md`
- **Gist:** Doomsday dossier: brute impacts; ground effects only at real contact, few substantial fragments, largest fragments kept below the face.
- **Verdict:** REFERENCE
- **Applies to:** FX-LAUNCH; FX-LAND1; FX-LAND2; FX-CRASH; QA-VFX-08
- **How:** Fits C4's rock budgets: FX-LAUNCH and FX-CRASH emit at the actual foot or body contact, with a few large chunks rather than a cloud of chips, and the biggest pieces fly low so faces stay clear in S03 and S07.
- **Check:** QA-VFX-08

### L08a-0207 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Elon Musk.md`
- **Gist:** Real-person dossier: tech-entrepreneur parody limits and fictional gadget staging.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; real-person likeness and gadget notes; nothing transfers to this cut.
- **Check:** —

### L08a-0208 · S06, FX-BOOM
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Eren Yeager.md`
- **Gist:** Eren dossier: Titan scale; vapour at the ankles measures size but a continuous sheet erases reference; keep a stable architectural anchor.
- **Verdict:** REFERENCE
- **Applies to:** S06; FX-BOOM; FX-SETTLE; QA-VIS-01
- **How:** In S06 the BOOM_DOME and ground ring must stay broken enough that the columns and gate remain visible as scale anchors; FX-SETTLE haze stays at ankle height rather than a full sheet.
- **Check:** QA-VIS-01

### L08a-0209 · FX-LAUNCH, FX-LAND1, FX-SETTLE
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Gaara.md`
- **Gist:** Gaara dossier: sand at three scales (mass, breakup, sparse grains); highlights only on key-lit edges; uniformly bright sand reads as energy.
- **Verdict:** REFERENCE
- **Applies to:** FX-LAND1; FX-LAUNCH; FX-LAND2; FX-SETTLE; FX-ROAR; BeastFX324; QA-VIS-01
- **How:** Every sand emitter in BeastFX324 keeps LightEmission low and pairs a dense primary puff with medium clumps and a few grains, lit by the low sun from A −x; sand that glows evenly would read as magic, breaking the desert's physical palette.
- **Check:** QA-VIS-01

### L08a-0210 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Garou.md`
- **Gist:** Garou dossier: martial-arts flow, monster-awakening escalation, hunter attitude.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; flowing water-stream technique; no flight, clash or roar lesson.
- **Check:** —

### L08a-0211 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\General Grievous.md`
- **Gist:** General Grievous dossier: four-arm saber spin and cough-voiced villain.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; multi-saber spinning; irrelevant to this two-body fist clash.
- **Check:** —

### L08a-0212 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\George Washington.md`
- **Gist:** Historical-figure dossier: dignified parody limits and period-weapon staging.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; historical-person adaptation limits; nothing transfers to this cut.
- **Check:** —

### L08a-0213 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Ghost Rider.md`
- **Gist:** Ghost Rider dossier: hellfire skull, chain whip and motorcycle staging.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; fire-and-chain grammar; this cut uses no fire or chains.
- **Check:** —

### L08a-0214 · S06, FX-BOOM
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Godzilla.md`
- **Gist:** Godzilla dossier: wide views essential to judge scale; atomic pulse with a clear start boundary and expanding front.
- **Verdict:** REFERENCE
- **Applies to:** S06; FX-BOOM; QA-VFX-08
- **How:** Confirms FX-BOOM's design: BOOM_FRONT starts at K-06 with a crisp leading edge and expands, and S06's 72-stud wide gives the scale read; avoid a soft, edgeless bloom.
- **Check:** QA-VFX-08

### L08a-0215 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Goku.md`
- **Gist:** Goku dossier: ki charge, Kamehameha beam, flight auras and transformation hair.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; aura-flight and beam grammar is what this cut avoids; Viltrumite flight has no aura.
- **Check:** —

### L08a-0216 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Gordon Ramsay.md`
- **Gist:** Real chef dossier: kitchen-prop comedy, temper voice and parody limits.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; kitchen-prop comedy has no staging use for this cut.
- **Check:** —

### L08a-0217 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Green Arrow.md`
- **Gist:** Green Arrow dossier: archery draw, trick arrows and release timing.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; bow draw and projectile grammar; no transferable melee or flight idea.
- **Check:** —

### L08a-0218 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Green Lantern.md`
- **Gist:** Green Lantern dossier: ring constructs, willpower glow and flight aura.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; glowing construct grammar contradicts the cut's physical-only effects.
- **Check:** —

### L08a-0219 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Hades.md`
- **Gist:** Hades dossier: underworld flame hair, souls and god-of-death menace.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; underworld fire imagery with nothing for a desert honour duel.
- **Check:** —

### L08a-0220 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Harley Quinn.md`
- **Gist:** Harley Quinn dossier: mallet slapstick, acrobatics and chaotic voice.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; slapstick mallet comedy opposes this cut's serious tone.
- **Check:** —

### L08a-0221 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Harry Potter.md`
- **Gist:** Harry Potter dossier: wand duels, spell colours and young-wizard voice.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; wand-beam duel grammar; no physical clash lesson.
- **Check:** —

### L08a-0222 · TG_APEX, S02
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Homelander.md`
- **Gist:** Homelander dossier: laser eyes, cape, and a controlled upright rise or hover before aggressive travel.
- **Verdict:** REFERENCE
- **Applies to:** TG_APEX; TG_DIVE; S02; QA-VIS-01
- **How:** Supports S02: the opponent holds upright at TG_APEX, then visibly tips the torso before TG_DIVE accelerates, instead of starting the dive from a horizontal plank. Homelander also belongs in the K-05 comparison set for caped fliers.
- **Check:** QA-VIS-01

### L08a-0223 · FX-CLASH, K-07, K-08
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Hulk.md`
- **Gist:** Hulk dossier: weight via support, not slow playback; Thunderclap effect must not emit before hands meet; landings are contact, compression, recovery.
- **Verdict:** REFERENCE
- **Applies to:** FX-CLASH; K-05; K-07; K-08; BB_FERAL_LAND; QA-VFX-08; QA-ANI-18
- **How:** FX-CLASH emits on the K-05 contact frame at 9.00, never in anticipation; the slow window is a time device, not the source of weight. Landings at K-07/K-08 go contact, knee compression, recovery, with any crater or ring appearing after contact.
- **Check:** QA-VFX-08, QA-ANI-18

### L08a-0224 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Ichigo Kurosaki.md`
- **Gist:** Ichigo dossier: Zangetsu sword, Getsuga wave and Bankai reveal.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; sword-wave grammar; no unarmed aerial clash idea transfers.
- **Check:** —

### L08a-0225 · S02, S04, K-05, K-06, global
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Invincible.md`
- **Gist:** Invincible dossier: flight states differ (accelerate, turn, impact, brake), not a rigid plank; attacker compresses at contact; reaction starts from the struck region.
- **Verdict:** APPLIED
- **Applies to:** TG_DIVE; TG_RECOIL; TG_HIT; S02; S04; K-05; K-06; BeastChoreography324; QA-ANI-18; QA-VIS-02
- **How:** TG_DIVE keeps legs working as steering rather than locked straight; at K-05 Battle Beast's arm and shoulder compress to show the opponent's resistance; at K-06 TG_HIT leads from the struck jaw and chest before the whole body follows. Review the clash beside Superman and Homelander with effects off, so the pose alone reads as Viltrumite flight.
- **Check:** QA-ANI-18, QA-VIS-02

### L08a-0226 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Iron Man.md`
- **Gist:** Iron Man dossier: repulsor thrust flight, armour HUD and unibeam.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; thrust-driven flight differs from Viltrumite flight; no transferable idea.
- **Check:** —

### L08a-0227 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Isagi Yoichi.md`
- **Gist:** Isagi dossier: spatial-awareness visualisation and direct-shot football timing.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; football perception grammar; nothing for a beast clash.
- **Check:** —

### L08a-0228 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Itachi Uchiha.md`
- **Gist:** Itachi dossier: Sharingan genjutsu, crows and calm restraint.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; illusion and crow imagery; no physical staging lesson for this cut.
- **Check:** —

### L08a-0229 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\John Constantine.md`
- **Gist:** Constantine dossier: occult sigils, cigarette-noir voice and exorcism staging.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; occult sigil graphics; no flight, clash or roar idea applies.
- **Check:** —

### L08a-0230 · S04, FX-SLOW
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\John Wick.md`
- **Gist:** John Wick dossier: slowed-time beat should be selective, a few suspended particles and restrained environment motion, no repeated flashes, stable medium shot.
- **Verdict:** REFERENCE
- **Applies to:** S04; FX-SLOW; B4; QA-VFX-09; QA-VIS-03; QA-FPS-02
- **How:** Matches the 6.40–8.75 slow window: FX-SLOW suspends only a sparse set of sand grains and banner motion, with no repeated strobe flashes, and S04's orbit keeps both bodies readable rather than freezing a broken tableau.
- **Check:** QA-VFX-09, QA-VIS-03

### L08a-0231 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Johnny Lawrence.md`
- **Gist:** Johnny Lawrence dossier: karate kata, eighties attitude and sensei voice.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; grounded karate grammar; no aerial clash or roar lesson.
- **Check:** —

### L08a-0232 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Joker.md`
- **Gist:** Joker dossier: theatrical chaos, gags and unsettling laughter.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; comic-villain theatrics opposes this honour duel's tone.
- **Check:** —

### L08a-0233 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Kakashi.md`
- **Gist:** Kakashi dossier: Chidori, Sharingan copy and laid-back ninja poise.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; lightning-hand and ninja grammar; nothing transfers to this cut.
- **Check:** —

### L08a-0234 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Knuckles.md`
- **Gist:** Knuckles dossier: glide, wall-climb and spiked-fist punches.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; cartoon glide and climb grammar; no clash or roar idea applies.
- **Check:** —

### L08a-0235 · S04, S05, K-05
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Kratos.md`
- **Gist:** Kratos dossier: power as control of mass; rising hits must track opponent height, wide ascent view, one closer insert, valid landing arrangement.
- **Verdict:** REFERENCE
- **Applies to:** S03; S04; S05; K-05; BB_RISE_PUNCH; QA-CAM-05
- **How:** The Skyfall rule fits B3–B5: the opponent's height is tracked from TG_DIVE to K-05 so no contact needs an invisible snap; the rise is shown wide in S04 before S05's closer view. Its "quiet warning over constant roaring" note supports holding BB_ROAR for 13.30.
- **Check:** QA-CAM-05

### L08a-0236 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Kunigami.md`
- **Gist:** Kunigami dossier: left-footed shot contact, flame-wake ball and earnest voice.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; football shot and flame-ball grammar; nothing for this cut.
- **Check:** —

### L08a-0237 · K-05, BB_RISE_PUNCH
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\LeBron James.md`
- **Gist:** Real-athlete dossier: chase-down block where jump arc and arm reach must agree; never stretch the arm toward a target the root failed to approach.
- **Verdict:** REFERENCE
- **Applies to:** K-05; BB_RISE_PUNCH; BeastChoreography324; QA-ANI-10
- **How:** At K-05 the rising root path must carry Battle Beast close enough that BB_RISE_PUNCH meets TG_DIVE's fist with a natural reach; for tall or small opponents adjust the root path, not the arm length or joint angles.
- **Check:** QA-ANI-10

## Verdict counts

| Verdict | Entries |
|---|---|
| APPLIED | 43 |
| CONSTRAINT | 10 |
| REFERENCE | 56 |
| SUPERSEDED | 0 |
| NOT-APPLICABLE | 128 |
| **Total** | **237** |

NOT-APPLICABLE by reason: NA-OTHER-HERO 59, NA-RECORD 40, NA-GAMEPLAY 13, NA-BLENDER 6, NA-UI 5, NA-DUPLICATE 5. Counts checked after each append (50, 71, 97, 119, 161, 171, 237) against the batch order; every path matches `batch_08a.txt` line for line.

## Open questions for the lead

1. **Voice clips and the 2026-10-22 bans.** C5 reuses existing Battle Beast `Ability2` and Thragg `Kill_2` clips, which are voice-clone recordings. *Default:* reuse only ids already live, upload nothing new, keep the `BEAST324_VO` gate so the lead can switch VO off.
2. **Effects stills need Play.** Edit captures do not render particles and the lobby preview does not draw stages near O324 (Open issues 2026-10-17). *Default:* QA-VIS-01…04 effects stills come from one owner Play recording session with a checklist.
3. **Reused BB281 debris and crater meshes** may look faceted at the close S03, S07 and S08a lenses. *Default:* a QA-VIS-01 still per shot; hide offending pieces rather than replace them.
4. **RISE_WAKE orientation** is near-degenerate when the rise velocity is almost vertical. *Default:* fall back to a fixed world axis below a threshold angle.
5. **Beams and Trails ignore TimeScale.** *Default:* particles only inside the 6.40–8.75 slow window (QA-VFX-09).
6. **QA-VFX-07 checks colours, not textures.** A warm-hued emitter could still carry a reddish texture. *Default:* neutral greyscale textures only, listed by id in C4's receipt.
7. **Interrupt restore without a generation token** (CLEANUP-07 history). *Default:* restore keyed by the cut's generation, so a late cleanup from an old run cannot undo a new one.
8. **No reviewed Battle Beast motion evidence** exists in the vault. *Default:* pose from the comic description, the existing kit and M2, with the owner's QA-ANI-09 sign-off.
9. **DestructionRadius and Damage** in the new config block. *Default:* copy the roster default; the server damage path stays unchanged (QA-CON-04, QA-DMG-01).
10. **Workspace.GlobalWind.** *Default:* leave it alone; banner and sand motion come from our own emitters.
11. **Caped and very tall or small opponents** (L08a-0181, 0182, 0237). *Default:* add one caped target and the smallest and tallest roster rigs to the C8 target matrix for K-05, K-06 and mane clearance.

