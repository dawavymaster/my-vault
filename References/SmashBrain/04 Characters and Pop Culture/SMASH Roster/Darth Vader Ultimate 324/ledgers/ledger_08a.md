---
title: "Darth Vader Ultimate 324 — Ledger B08a"
tags: [darth-vader, ultimate, cutscene, phase-b, ledger, update-324]
date: 2026-10-24
status: phase-b-ledger
implementation: false
---

# Ledger B08a

Batch: `ledger_batches/batch_08a.txt` (240 paths: Game, Heroes incl. Darth Vader and the Star Wars roster, History, References, Research up to `Quality Expansion/Characters/LeBron James.md`). Prior ledger: `04 Characters and Pop Culture/SMASH Roster/Battle Beast Ultimate 324/ledgers/ledger_08a.md` (accurate gists reused; every verdict, "Applies to", "How" and "Check" written fresh for THE HALLWAY). Notes opened in full for this pass: all Game notes that carry a verdict above NA, every Heroes note (Vader and the six Star Wars records), the History records, the four Star Wars dossiers in this batch (Vader, Maul, Boba Fett, Grievous), and every research note marked APPLIED or CONSTRAINT here or touching darkness, light, blades, projectiles, Force gestures, intimidation, breath, slow motion or two-actor contact. Other heroes' dossiers were keyword-scanned for those topics and opened where a hit transferred. Ids are those of the [master brief](../00%20Master%20brief.md) and chapters C1–C8. Media claims say "viewed frames" only where the image was opened in this pass (two contact sheets).

**Counts:** 240 entries = 240 batch lines (order verified against the batch file). APPLIED 56 · CONSTRAINT 10 · REFERENCE 60 · SUPERSEDED 0 · NOT-APPLICABLE 114 (NA-OTHER-HERO 47, NA-RECORD 43, NA-GAMEPLAY 13, NA-UI 5, NA-BLENDER 4, NA-DUPLICATE 2). Proposals: 14 `Proposal for Cn` items in 13 entries. Open questions for the lead: 9 (end of file).

## Game

### L08a-0001 · C8
- **Path:** `08 Scripting and APIs\SMASH Production\Admin tools.md`
- **Gist:** Owner-only F8 panel with server-checked actions (God, Freeze, Control, NPC spawns) and Studio QA drivers including the headless QAUlt188 director runner.
- **Verdict:** REFERENCE
- **Applies to:** C8; VaderUltPreview324; QA-LIF-01
- **How:** `ServerStorage.QAUlt188` can give a second, errors-only smoke run of `VaderDirector324.new` beside our own harness. In the owner's Play checklist, `Freeze` holds an arena bot still so Session A's target stands at a known spot when the ultimate fires.
- **Check:** QA-LIF-01

### L08a-0002 · C3, C8
- **Path:** `07 Game Design and Combat\SMASH Systems\Arena AI.md`
- **Gist:** Six FFA filler bots with personalities and parries; humans replace them; bots never cast cinematic ultimates but human ultimates can target them.
- **Verdict:** APPLIED
- **Applies to:** C3; C8 Session A; VaderDirector324; QA-LIF-01; QA-ANI-10
- **How:** The likeliest real opponent is a bot of any public hero, so `CinematicActors104.new(payload.target)` must clone a bot rig exactly like a player (costume, weapon, cape kept). The bot pauses during global cinematics and cannot leave, so the single server damage at 19.30 must land on it; Session A casts on a bot first.
- **Check:** QA-LIF-01, QA-ANI-10

### L08a-0003 · —
- **Path:** `07 Game Design and Combat\SMASH Systems\Campaign.md`
- **Gist:** Story mode on the duel engine with saved hero levels and ranks.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY; campaign runs on DuelService158, where arena ultimates never run.
- **Check:** —

### L08a-0004 · C7
- **Path:** `08 Scripting and APIs\SMASH Production\Code map.md`
- **Gist:** Inventory of every server, client and shared script with its header purpose, incl. ultimate service, client, Vader's kit and cutscene module naming.
- **Verdict:** APPLIED
- **Applies to:** C7; UltimateConfig101; UltimateClient101; QA-CON-04; QA-CON-05
- **How:** Confirms what C7 touches and what it must leave byte-identical: `UltimateService101` (live service; `UltimateServer101` is the older one, never edit it by mistake), `ServerScriptService.DarthVader` (his kit, protected), `UltimateClient101`. `CopyNative133` already "enforces no saber trails", a second in-game guard matching SaberTrailPolicy133: our blade must never be a Trail.
- **Check:** QA-CON-04, QA-CON-05, QA-VFX-01

### L08a-0005 · —
- **Path:** `07 Game Design and Combat\SMASH Systems\Daily and weekly quests.md`
- **Gist:** Rotating daily and weekly goals; ultimate activations count from accepted charge-consuming ultimates.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY; counting hooks `UltimateService101`, which stays byte-identical, so quests keep counting his ultimate.
- **Check:** —

### L08a-0006 · —
- **Path:** `07 Game Design and Combat\SMASH Systems\Daily shop and character packs.md`
- **Gist:** Revolving skin shop, pack odds, tear-and-reveal animation and credit packs.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY; shop and pack presentation never meet an in-match ultimate.
- **Check:** —

### L08a-0007 · —
- **Path:** `09 Physics and Networking\SMASH Production\Data and persistence.md`
- **Gist:** DataStore layout, session leases, autosave and write-token safety.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY; the cutscene writes no saved data and touches no DataStore.
- **Check:** —

### L08a-0008 · C7, FX-STROKE
- **Path:** `07 Game Design and Combat\SMASH Systems\Destruction.md`
- **Gist:** Server destruction API for map walls and props; ultimates default to DestructionRadius 20 and DestructionDamage 145; damaged maps reset after the match.
- **Verdict:** REFERENCE
- **Applies to:** C7; C4; UltimateConfig101; FX-STROKE; FX-IMPACT-WALL
- **How:** The scorched crate C2, wall hits K-04 and ceiling dust K-03 are staged effects and props at O, never `CityDestruction` calls. C7's `-- 324y` block keeps the existing Destruction values of `Config.Heroes.DarthVader` so the arena-side response at the real target is unchanged.
- **Check:** QA-CON-01

### L08a-0009 · —
- **Path:** `07 Game Design and Combat\SMASH Systems\Duels.md`
- **Gist:** Server-authoritative 2D duel mode with Super Moves and Clashes; the Duel158 attribute blocks arena ultimates.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY; duels block arena ultimates; Vader's duel kit values are not this cut's data.
- **Check:** —

### L08a-0010 · C3, C8
- **Path:** `07 Game Design and Combat\SMASH Systems\Economy shop and skins.md`
- **Gist:** Credits economy and skin catalog; SkinService builds a `SkinVisuals` model on the equipped hero; client never trusted.
- **Verdict:** REFERENCE
- **Applies to:** C3; C7; C8 Session A; QA-VIS
- **How:** Skins arrive as a separate `SkinVisuals` model, so both doubles may carry one: the opponent's skin must survive cloning (brief §3.3), and Vader's own public skin (Anakin Skywalker, Skin133, see L08a-0020) changes the caster's look. C8 adds one skinned target and one Anakin-skinned caster to Session A.
- **Check:** QA-VIS

### L08a-0011 · C2, C3
- **Path:** `05 Models and Materials\SMASH Production\Hero looks and costumes.md`
- **Gist:** Where hero catalogs (scale, colour, speeds), motion pose tables and cape springs live.
- **Verdict:** REFERENCE
- **Applies to:** C2; C3; C7; QA-ANI-10; QA-ANI-12
- **How:** Catalog `scale` is the nominal source of sV and the opponent scale the solver reads; Motion097/LocomotionMotion178 hold Vader's poses and walk as read-only data (brief §9.4). `CapeSpring100` drives capes, so his double's cape and a caped opponent will swing; C2's V_PIN and V_CATCH must clear the cape attachment.
- **Check:** QA-ANI-12

### L08a-0012 · S10, C5
- **Path:** `12 Audio and Voice\SMASH Production\Hero voice lines.md`
- **Gist:** Every installed gameplay line by hero; batch 4 gives Vader six lines (two Spawn takes, Hit, Kill, X, C) as `HeroVO_DarthVader_*` attributes.
- **Verdict:** APPLIED
- **Applies to:** C5; S10; CinemaCues264.Q.Vader324; QA-AUD-01; QA-AUD-02; QA-AUD-05
- **How:** Exact texts for any caption: Ability2 "There is no safe distance from me." (C5's gated line at 15.20), Spawn_2 "I sense a disturbance in the Force. I sense defiance.", Kill "Your resistance achieved nothing, your sacrifice was for no cause, and you wasted my time." The Kill take is 7.97 s (C5 §9) and cannot fit S12 between breaths 20.60 and 22.40, which supports C5's no-voice default.
- **Check:** QA-AUD-01, QA-AUD-02, QA-AUD-05

### L08a-0013 · K-01, K-05, S11
- **Path:** `07 Game Design and Combat\SMASH Systems\INDEX.md`
- **Gist:** Game overview: 0.9 ability-damage multiplier that also hits cinematic ultimates; M1 feel pass 311 timing (4–8 frame snaps, 0.03–0.12 s impact holds).
- **Verdict:** APPLIED
- **Applies to:** K-01; K-05; S11; C2; C7; UltimateConfig101; QA-ANI-02; QA-FPS-02
- **How:** C7 copies the existing damage value and never compensates for `SpiderCombat.Hit`'s 0.9. House timing fits the brief: the 7-frame stroke (19.18–19.30) sits in 4–8 frames; K-01 hold 0.050 s and K-05 hold 0.067 s sit inside the 0.03–0.12 s range, K-05 at finisher weight. The pass's own receipt says an impact hold is a held pose, not slow motion: holds stay τ-stops.
- **Check:** QA-ANI-02, QA-FPS-02

### L08a-0014 · —
- **Path:** `07 Game Design and Combat\SMASH Systems\Leaderboards.md`
- **Gist:** Hall of Legends boards fed by a server event and ordered DataStores.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY; knockouts come from the server damage path, unchanged by the cut.
- **Check:** —

### L08a-0015 · —
- **Path:** `11 UI and UX\SMASH Production\Loading screen.md`
- **Gist:** Join loading screen preloading UI and lobby assets in batches before SKIP.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI; our preload belongs to the director (brief §9.7), not the join screen.
- **Check:** —

### L08a-0016 · —
- **Path:** `07 Game Design and Combat\SMASH Systems\Match flow.md`
- **Gist:** Round phases, map vote, pre-placed maps with offsets, spawn protection and rewards.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY; O at (−90000, 1600, −90000) is far from every map offset; round flow is untouched.
- **Check:** —

### L08a-0017 · —
- **Path:** `11 UI and UX\SMASH Production\Menus and UI.md`
- **Gist:** Menu tabs, hold-TAB scoreboard, slanted health and ultimate fills; `HeroMenuOpen` blocks ultimates.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI; the director hides the HUD; casting is already gated upstream.
- **Check:** —

### L08a-0018 · B3, B6, C2
- **Path:** `07 Game Design and Combat\SMASH Systems\Movement and speed tiers.md`
- **Gist:** Shared walk/sprint speeds and tiers; Vader has his own tier (walk 12, sprint 18) and keeps a signature "behind/vader" gait outside Loco190.
- **Verdict:** APPLIED
- **Applies to:** B3; B6; S05; S10; C2; C3; K-07; K-09
- **How:** His cinematic walk is deliberately slower than gameplay: V0→VA is 9.5 studs over five steps (≈2.5 studs/s, ≈1.9-stud strides at 0.75 s) against a gameplay walk of 12; C2 should author strides from the signature Vader gait shape, not a sped-down Loco190 walk. The opponent's charge (TG0 z 39 to take-off z 33.5 in 0.5 s ≈ 11 studs/s) is under the default sprint 26; C3 should give it a sprint posture so it still reads desperate.
- **Check:** QA-ANI-05, QA-ANI-06

### L08a-0019 · FX-AURA-HAZE, FX-IGNITE
- **Path:** `07 Game Design and Combat\SMASH Systems\Portals 322.md`
- **Gist:** Lobby portals rebuilt non-mesh (70 Beams, 8 emitters, 1 light); LightEmission ≤ 0.75, map Bloom thresholds 1.35+, low graphics halves rates, a dark fog layer keeps the tunnel dark.
- **Verdict:** REFERENCE
- **Applies to:** C4; FX-AURA-HAZE; FX-IGNITE; VaderFX324; QA-VFX-04; QA-VFX-06
- **How:** Newest in-game non-mesh precedent: textures from VFXTextures181/165 only, halved rates on low quality (matches brief 9.8), and `FogDark` (a dark, non-emissive particle that darkens even a white room) is the house precedent for C4's AURA_SHADOW. Proposal for C4: the house values are LightEmission ≤ 0.75 and Bloom threshold ≥ 1.35; C4's blade core at LightEmission 1 under a 1.30 threshold is a deliberate single exception and should be justified against these numbers at G1 or brought to 1.35.
- **Check:** QA-VFX-04, QA-VFX-06

### L08a-0020 · C3, C8
- **Path:** `07 Game Design and Combat\SMASH Systems\Public release.md`
- **Gist:** The 60 public heroes (Vader among them), two maps, FFA only, ten public skins including "Anakin Skywalker (Vader)".
- **Verdict:** APPLIED
- **Applies to:** C3; C4; C8 Session A; QA-ANI-10; QA-VIS
- **How:** Public targets are these 60 (Stormtrooper, Maul, Luke, Grievous, Yoda and Boba Fett are staff-only), so the scale matrix covers them plus bots. The Anakin skin is public, so a public caster may wear robes and the kit's blue-blade tint; the cut's blade stays red unless the lead decides otherwise (open question 1). Session A adds an Anakin-skinned cast.
- **Check:** QA-ANI-10, QA-VIS

### L08a-0021 · global
- **Path:** `07 Game Design and Combat\SMASH Systems\Q dash.md`
- **Gist:** Every Q is a no-damage dash with a hero-themed effect kit; Vader's is a plain directional dash; avatar copies and generic afterimages were rejected.
- **Verdict:** REFERENCE
- **Applies to:** S08; S09; C4
- **How:** The owner rejected avatar copies and afterimage rings; nothing in the cut (the slow-motion leap in S08, the throw in S09) may use afterimages or ghost clones to sell speed. Motion is sold by the body arc, light sliding across the face and suspended dust.
- **Check:** QA-VFX-01

### L08a-0022 · C7
- **Path:** `09 Physics and Networking\SMASH Production\Remotes and events.md`
- **Gist:** Every RemoteEvent, bindable and shared attribute, incl. the `Ultimate101` payload remote and the `CinematicUntil` character attribute.
- **Verdict:** REFERENCE
- **Applies to:** C7; VaderDirector324; QA-CON-05
- **How:** The cut adds no remote: the payload arrives on `Ultimate101` and protection is the existing `CinematicUntil`. QA-CON-05's "no new remotes" scan uses this table as its baseline.
- **Check:** QA-CON-05

### L08a-0023 · C5, C7
- **Path:** `07 Game Design and Combat\SMASH Systems\SMASH Backstretch.md`
- **Gist:** Racing mode; notes that the client attribute `Cinematic101Active` stands down the shoulder camera, HUDs, voice lines and weather, as in ultimate cutscenes.
- **Verdict:** APPLIED
- **Applies to:** C5; C7; VaderDirector324; AU-BREATH; QA-AUD-05; QA-LIF-02
- **How:** While `Cinematic101Active` is set, `HeroVoice200` barks stay silent, so no arena voice line can land on the breath rhythm or the 19.18–19.30 hush. C8 confirms the attribute clears at the 24.60 restore so voice and weather return.
- **Check:** QA-AUD-05, QA-LIF-02

### L08a-0024 · —
- **Path:** `07 Game Design and Combat\SMASH Systems\SMASH Ricochet.md`
- **Gist:** Separate bouncing hero-ball mode; Vader there has choke plus saber.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY; a separate mode with no ultimates or cutscene staging.
- **Check:** —

### L08a-0025 · —
- **Path:** `07 Game Design and Combat\SMASH Systems\Training AI.md`
- **Gist:** Training dummy bot, now removed on the public maps.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY; no dummy on public maps, so Session A targets arena bots.
- **Check:** —

### L08a-0026 · C8
- **Path:** `07 Game Design and Combat\SMASH Systems\Tutorial.md`
- **Gist:** Batcave tutorial whose last step lets a never-anchored 1,000,000 HP Joker take the player's ultimate; the step completes when the scene deals damage or ends.
- **Verdict:** APPLIED
- **Applies to:** C8; QA-LIF-01
- **How:** An optional owner test: Vader's ultimate on the tutorial Joker must deal its one hit at 19.30 so the step completes, and the 24.60 restore must hand the camera back so Joker's get-up line plays. The harness treats anchored targets as disabled, so test rigs are never anchored.
- **Check:** QA-LIF-01

### L08a-0027 · global
- **Path:** `03 VFX\SMASH Production\VFX pipeline.md`
- **Gist:** FX135/Cues/VFX181 layers; VFX brief rules (no saber trails, no gore, light ≤ 3); HitFeedback198 flashes damaged rigs with a red Highlight.
- **Verdict:** CONSTRAINT
- **Applies to:** C4; C8; VaderFX324; FX-STROKE; QA-VFX-01; QA-VFX-04; QA-VFX-07
- **How:** Binding: no saber trails, no gore, no text in textures, `F.light` ≤ 3 (ours: ≤ 3 FX lights, brightness ≤ 2), never `require` FX135/Cues from an MCP call. HitFeedback198 tints damaged rigs red: C8 confirms no red Highlight reaches either double at 19.30 (it would read as blood and break "characters must not glow"). The geometry-only taste line is superseded by the 2026-10-17 non-mesh rule.
- **Check:** QA-VFX-01, QA-VFX-04, QA-VFX-07

### L08a-0028 · C5
- **Path:** `12 Audio and Voice\SMASH Production\Voice lines remaining 25 draft.md`
- **Gist:** Written, unrecorded draft cues for 25 heroes with delivery notes; Vader's direction is "measured authority, controlled breath; never hurried".
- **Verdict:** REFERENCE
- **Applies to:** C5; AU-BREATH; QA-AUD-02
- **How:** The draft's direction for Vader matches the breath rhythm's job (in 1.2 s, out 1.6 s, never yielding to action). Draft texts differ from the installed takes ("Your defiance has brought me here." was never recorded), so captions must use the installed `VoiceLines214` text only.
- **Check:** QA-AUD-02

### L08a-0029 · —
- **Path:** `07 Game Design and Combat\SMASH Systems\Zombies survival.md`
- **Gist:** Co-op wave mode, hidden from the public.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY; no bearing on the cutscene.
- **Check:** —

## Heroes

### L08a-0030 · global, B2–B7, FX-PIN, FX-CATCH, FX-HOLD
- **Path:** `04 Characters and Pop Culture\SMASH Roster\Darth Vader.md`
- **Gist:** Vader's record: FORCE JUGGERNAUT, 255/69/62, vader tier 12/18, v120 THE HALLWAY and v264 DARK LORD histories, Anakin skin, and the 324x kit upgrade with a reworked choke.
- **Verdict:** APPLIED
- **Applies to:** global; S02–S12; FX-PIN; FX-CATCH; FX-HOLD; FX-BLADE; C2; C4; C7; QA-CON-05; QA-VFX-01
- **How:** v120's beats (pin, push, strike in a part-built corridor) and its fault (a capsule core in three nested glow shells reading as a tube) are why C4's blade is Beams with a pale-red core. The 324x choke defines the gameplay Force grammar players now know: contracting dark rings, a near-clear distortion ripple, a dark-red grip line, a short victim grade/blur squeeze. Proposal for C4: build FX-PIN, FX-CATCH and FX-HOLD from that vocabulary, never a glowing sphere. Proposal for C7: add `Vader324x`, `VaderFX324x`, `VaderMotion324x` to the protected list and use exact-name lookups only (`VaderFX324` is a prefix of `VaderFX324x`).
- **Check:** QA-CON-05, QA-VFX-01, QA-VIS

### L08a-0031 · C7
- **Path:** `04 Characters and Pop Culture\SMASH Roster\INDEX.md`
- **Gist:** Heroes hub: statues, the list of 23 cinematic ultimates (Darth Vader included) and links to all hero notes.
- **Verdict:** REFERENCE
- **Applies to:** C7; Cutscenes324; QA-CON-03
- **How:** Vader already counts among the cinematic ultimates; 324 replaces the first director and keeps the name THE HALLWAY, so after Phase C the hub needs no new entry, only the owner badge via `Cutscenes324`.
- **Check:** QA-CON-03

### L08a-0032 · C3
- **Path:** `04 Characters and Pop Culture\SMASH Roster\Other.md`
- **Gist:** Table of non-DC/Marvel heroes; Vader "yes: THE HALLWAY"; the other Star Wars heroes have no cinematic.
- **Verdict:** REFERENCE
- **Applies to:** C3; C8; QA-ANI-10
- **How:** The roster C3's identity rules must cover (any of these can be the opponent, including large ones such as Godzilla or Optimus near the scale ceiling). The table's "THE HALLWAY" stays correct after 324.
- **Check:** QA-ANI-10

### L08a-0033 · T1–T5, S01, S04, C3, C7
- **Path:** `04 Characters and Pop Culture\SMASH Roster\Stormtrooper.md`
- **Gist:** IMPERIAL INFANTRY in white 235/242/244, blaster-lane kit, staff-only; research session 7 added the Tantive IV corridor study (32 sampled timestamps).
- **Verdict:** APPLIED
- **Applies to:** T1–T5; S01; S04; C3; C7; VaderStage324; M2; QA-VIS
- **How:** Stormtroopers are Vader's own side; our defenders are rebels (brief §7.5, dark grey palette). Proposal for C7: `WardrobeTemplates089.Stormtrooper` (listed in brief §2 as a trooper source) may lend rig structure or a blaster part only, never its white armour, or the scene would show Vader cutting down his own troops. The corridor study (M2) remains the receipt for the defenders' alternating layout and narrow bolts.
- **Check:** QA-VIS

### L08a-0034 · C3, M5
- **Path:** `04 Characters and Pop Culture\SMASH Roster\Darth Maul.md`
- **Gist:** SITH ACROBAT, red 255/62/67, double-saber kit with choke and throw, staff-only; session 4 added the Maul performance and weapon-contact study (48 stills).
- **Verdict:** APPLIED
- **Applies to:** C3; C8; K-01; K-05; M5; QA-ANI-12
- **How:** Maul is the hardest weapon-holder target: his costume double-saber stays on the double, so its two red blades must clear Vader's blade at K-01 (no blade-on-blade intersection in the clash frame) and both ends must clear the floor in TG_COLLAPSED. Red against red also tests that our blade still reads as Vader's at 14.05. Staff-only, so C8 tests it in Edit.
- **Check:** QA-ANI-12, QA-CAM-10

### L08a-0035 · C3, K-01
- **Path:** `04 Characters and Pop Culture\SMASH Roster\Luke Skywalker.md`
- **Gist:** JEDI DUELIST, green 108/234/113, saber throw, Force pull, Jedi Deflection, staff-only; Red Five pilot skin.
- **Verdict:** APPLIED
- **Applies to:** C3; K-01; S08; QA-CAM-10; QA-ANI-12
- **How:** Luke as opponent is the canonical matchup: his green costume saber is kept, so the clash frame holds a red and a green blade. TG_LEAP_STRIKE must cock his saber arm so its tip stays ≥ 1.0 from our blade at K-01, and the green blade must not cross Vader's palm (nothing occludes the palm, QA-CAM-10).
- **Check:** QA-CAM-10, QA-ANI-12

### L08a-0036 · C3
- **Path:** `04 Characters and Pop Culture\SMASH Roster\Boba Fett.md`
- **Gist:** MANDALORIAN HUNTER, rockets, flamethrower, jetpack RMB, own 32 s ultimate NO ESCAPE (BobaDirector132); staff-only.
- **Verdict:** APPLIED
- **Applies to:** C3; C8; K-09; QA-ANI-10
- **How:** As opponent, Boba keeps rifle, gauntlets and jetpack on the double; his leap at 12.75 is a ballistic jump (no flight toggle), so no exhaust may fire from the costume pack. NO ESCAPE ending with a walk out of smoke is a precedent that a walk-out reads well, which S10b also uses. Its note "smoke trails may look medium grey" warns C4 to check haze value against black.
- **Check:** QA-ANI-10

### L08a-0037 · C3, K-01
- **Path:** `04 Characters and Pop Culture\SMASH Roster\General Grievous.md`
- **Gist:** FOUR-ARMED JEDI HUNTER, four-saber kit (wheel, pounce and pin, onslaught), staff-only.
- **Verdict:** APPLIED
- **Applies to:** C3; K-01; K-05; QA-ANI-10; QA-ANI-12
- **How:** Four costume sabers break a fist-only K-01 witness. Proposal for C3: for weapon-holding opponents, K-01's "striking fist ≥ 1.0 from the blade" also applies to the leading weapon tip (and all costume blades), measured every frame 14.05–14.65; K-05's guard witness uses the raised weapon. Grievous also tests the 2.0+ scale report.
- **Check:** QA-ANI-10, QA-ANI-12

### L08a-0038 · C3, FX-PUSH
- **Path:** `04 Characters and Pop Culture\SMASH Roster\Yoda.md`
- **Gist:** ACROBATIC JEDI MASTER: open-palm Force Push cone, Force Absorption, a lift-hold-slam G, corkscrew leap; staff-only.
- **Verdict:** APPLIED
- **Applies to:** C3; FX-PUSH; QA-ANI-10
- **How:** Yoda's X ("an open palm and a wave of the Force") is a second in-game reference for the push grammar: palm first, then a travelling wave, which FX-PUSH follows. As opponent he is probably the smallest rig; C3 must confirm his catalog scale against the 0.8 lower bound of QA-ANI-10 and report if below it.
- **Check:** QA-ANI-10

## History

### L08a-0039 · —
- **Path:** `99 Vault Administration\History\2026-10-16 - Finished showcase studies and non-mesh VFX lab.md`
- **Gist:** Session summary: 22 notes, 249 samples and an offline sprite lab.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; a session log with no value for the hallway.
- **Check:** —

### L08a-0040 · C4, C7
- **Path:** `99 Vault Administration\History\2026-10-17 - Eclipse and Forge training.md`
- **Gist:** Record of the Eclipse and Forge training; the live Forge module emits with Finished but no Clear; runtime compatibility unverified.
- **Verdict:** CONSTRAINT
- **Applies to:** C4; C7; VaderFX324; QA-VFX-05
- **How:** Forge is authoring-only (brief §1.2-10): C4's values are typed into `VaderFX324`, and teardown disables and destroys our own emitters and beams rather than calling a Clear the live EmitModule lacks.
- **Check:** QA-VFX-05

### L08a-0041 · —
- **Path:** `99 Vault Administration\History\2026-10-17 - Studio capability and graph expansion.md`
- **Gist:** Record of the studio playbook, Claude profiles and graph audit; no game changes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; vault growth record with no production value here.
- **Check:** —

### L08a-0042 · global
- **Path:** `99 Vault Administration\History\Decisions.md`
- **Gist:** Standing decisions: Studio is the source of truth, backups before edits, no Rojo, QAUlt188 for ultimate tests, never require game modules from MCP.
- **Verdict:** CONSTRAINT
- **Applies to:** C7; C8; VaderUltPreview324; QA-CON-05
- **How:** Binding for Phase C: back up every edited script as `_pre324y`, no Rojo, and the harness never `require`s modules that yield on the game clock. The "effects from Blender geometry" row is superseded by the 2026-10-17 non-mesh rule (brief §1.2-4).
- **Check:** QA-CON-05, QA-VFX-01

### L08a-0043 · —
- **Path:** `99 Vault Administration\History\INDEX.md`
- **Gist:** History hub linking timeline, feedback log, decisions and open issues.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; navigation page; linked notes ledgered individually.
- **Check:** —

### L08a-0044 · AU-BREATH, AU-HUM, C8
- **Path:** `99 Vault Administration\History\Open issues.md`
- **Gist:** Everything unverified: lightsaber and Vader-breath bank gaps since 2026-10-16, cape doubling on Vader, Edit captures never render particles, far stages invisible from the lobby, a missing restore generation token, the unplayed 324x kit.
- **Verdict:** APPLIED
- **Applies to:** C5; C2; C4; C7; C8; AU-BREATH; AU-HUM; QA-VIS; QA-LIF-03
- **How:** (1) `B.saber`/`B.vaderBreath` are nil, so C5's approximations are the only route. (2) "Vader cape doubling with avatar capes": C2/C7 check his double carries one cape. (3) Edit captures never draw particles and O at 90,000 studs is not drawn from the lobby, so aura and blade stills need the owner's Play session. (4) The director restore uses a generation token (Flash CLEANUP-07). (5) 324x is untested in Play; read it as data only.
- **Check:** QA-VIS, QA-LIF-03, QA-VFX-08

### L08a-0045 · global
- **Path:** `99 Vault Administration\History\Owner feedback log.md`
- **Gist:** Owner feedback by topic: glowing characters rejected, red and black crack effects removed, lingering heat vision, "hard to tell what's going on", strikes need wind-ups, projectiles must be physical.
- **Verdict:** CONSTRAINT
- **Applies to:** S11; FX-BOLT; FX-STROKE; FX-IMPACT-WALL; C2; C4; QA-VFX-06; QA-VFX-07
- **How:** Guards here: no actor glow (no Highlight, rim light only from the blade and strobes); no red or black crack decals (scorch marks only as the existing `Scorch` prop, briefly); bolt impacts clear fast; the stroke keeps a readable 0.73 s wind-up (18.45–19.18); the dark hall must stay readable (backdrop audit, C1 §6). "Physical projectiles" is now met by Beam bolts with a lit head under the non-mesh rule.
- **Check:** QA-VFX-06, QA-VFX-07, QA-ANI-18

### L08a-0046 · global, S08, C7
- **Path:** `99 Vault Administration\History\Timeline.md`
- **Gist:** Dated build log incl. v264's install and fluidity pass, house camera lessons, the 323/324 cutscenes, Vader 324x and Flash 324 (time-slice orbit, shared-script edits).
- **Verdict:** APPLIED
- **Applies to:** S08; S11; C1; C2; C7; QA-CAM-08; QA-ANI-01; QA-CON-05
- **How:** Carried lessons: shake as a ~6 Hz push, slerped rotations, 3.5 % FOV punch and background-only DOF at contact, cuts off contacts, black until the set is in. v264 removed tremors as twitch, so any declared tremor must be slow. Flash 324 (same day) also edited `Cutscenes324` and `AssetStreaming310.Data322` and used a real-time orbit: Proposal for C7: QA-CON-05's before/after baseline must include Flash 324's rows, not only Battle Beast's.
- **Check:** QA-CON-05, QA-CAM-08, QA-ANI-16

## References

### L08a-0047 · —
- **Path:** `91 Shared References\Reference Collections\Hall of Justice references.md`
- **Gist:** Owner images of Hall of Justice facades and rotunda for the lobby.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; lobby architecture with no bearing on the starship corridor.
- **Check:** —

### L08a-0048 · M6
- **Path:** `91 Shared References\Reference Collections\INDEX.md`
- **Gist:** Hub of reference collections: UI, owner screenshots, cutscene/VFX playbook, Wydkendrixk study, research library, deep dive and visual hunt.
- **Verdict:** REFERENCE
- **Applies to:** C6; M6
- **How:** Routes C6 to the quality-bar sources the brief names as M6 (`Cutscene and VFX references.md`, the Wydkendrixk study, the owner clip library); no value of its own.
- **Check:** —

### L08a-0049 · —
- **Path:** `91 Shared References\Reference Collections\Thumbnail and icon references.md`
- **Gist:** Owner direction for thumbnail and icon art; AI split-face icon rejected.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI; marketing art direction, not cutscene staging.
- **Check:** —

### L08a-0050 · —
- **Path:** `91 Shared References\Reference Collections\Vault design references.md`
- **Gist:** Owner's knowledge-graph screenshots and the connected-vault request.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; vault organisation guidance only.
- **Check:** —

### L08a-0051 · FX-STROKE, FX-AURA-HAZE, QA-VFX-07
- **Path:** `91 Shared References\Reference Collections\VFX visual reference hunt.md`
- **Gist:** 28 sampled VFX showcases and tutorials (red/black slashes, dark portals, explosions, stomps) with observed-versus-proposed notes and owner-palette rankings.
- **Verdict:** REFERENCE
- **Applies to:** C4; FX-STROKE; FX-AURA-HAZE; FX-DEFLECT; QA-VFX-07; QA-VFX-02
- **How:** Viewed frames `O4HsffGHArw_contact_sheet.jpg` (0.31–9.58 s): a dense red/black ball throws red droplets that read as blood, and its dark core vanishes against the darker floor at 9.58 s. Two rules for C4: no red particle may fly off at K-05 or the deflections (sparks orange-yellow, QA-VFX-07), and AURA_SHADOW only reads against lit backgrounds (door spill, strobe haze). The owner-liked red/black palette stays a palette, not a gore cue.
- **Check:** QA-VFX-07, QA-VFX-02

## Research \ Deep Archive

### L08a-0052 · —
- **Path:** `90 Research Archive\Campaigns\Deep Archive\INDEX.md`
- **Gist:** Deep Archive hub: local videos, studies, curricula, tools and validation for battlegrounds research.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; navigation hub; studies ledgered individually.
- **Check:** —

### L08a-0053 · —
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Media\INDEX.md`
- **Gist:** Catalog of downloaded tutorials and showcases, mostly metadata-only review.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; no Star Wars, saber or corridor source in the list.
- **Check:** —

### L08a-0054 · —
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Media\TikTok\INDEX.md`
- **Gist:** TikTok discovery leads, four downloaded clips, six sampled references.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; discovery leads with no hallway-relevant sample.
- **Check:** —

### L08a-0055 · —
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Records\Validation.md`
- **Gist:** Integrity audit of the archive: links, hashes and decode checks pass; full viewing not claimed.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; archive integrity record.
- **Check:** —

### L08a-0056 · —
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Scope correction.md`
- **Gist:** Mistaken raw asset pack moved out of the vault; research plus reference video is the scope.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; scope housekeeping.
- **Check:** —

### L08a-0057 · AU-BREATH, AU-HUM, K-05, D1–D5
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\AN09 Sound and visual accents as one action language.md`
- **Gist:** Sound and image must agree on each action phase; separate attempt from confirmed contact; voice lines need a place; silence is a tool; review silent, audio-only and combined.
- **Verdict:** APPLIED
- **Applies to:** C5; AU-BREATH; AU-HUM; D1–D5; K-05; QA-AUD-03; QA-AUD-04
- **How:** Deflections D1–D5 get a contact layer (clash ping) at the deflection frame; bolts that pass him or hit walls get only a whiz and a wall hit, never the clash layer. The silence before 19.30 (beds silent 19.18–19.30) is the "quiet before release" this note asks for. C5's listening pass uses the three-way review (picture only, audio only, combined) on S04–S05 and S11.
- **Check:** QA-AUD-03, QA-AUD-04

### L08a-0058 · S11, S12
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\Battlegrounds showcase visual observations.md`
- **Gist:** Six sampled battlegrounds showcases: effect-shape hierarchy, setup/release/aftermath contrast, close, intermediate and wide shots answering different questions.
- **Verdict:** REFERENCE
- **Applies to:** C1; S11; S12
- **How:** Supports S11's medium-wide choice (both full bodies read at the stroke: the "what happened" shot) and S12's wide aftermath; close shots (S03) answer "who", not "what". Look for one shape owning each phase when reviewing the stroke stills.
- **Check:** QA-VIS

### L08a-0059 · C7, C8
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\BG03 Destructible arenas and fair multiplayer presentation.md`
- **Gist:** Separate lasting gameplay state from cosmetic fragments; validate contacts server-side; captured characters must be released and restored on interruption.
- **Verdict:** CONSTRAINT
- **Applies to:** C7; C8; VaderDirector324; QA-LIF-03
- **How:** The doubles and T1–T5 are cosmetic; the server owns the one hit at 19.30. Every interrupt point (2.0, 4.31, 13.2, 14.07, 19.31, 23.0) must restore camera, lighting, hidden players and the costume saber; an interrupt inside the K-01 hold (14.07) must not leave the double frozen in mid-air.
- **Check:** QA-LIF-03

### L08a-0060 · —
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\BG04 Teaching skill and measuring battlegrounds game feel.md`
- **Gist:** Onboarding and game-feel measurement for battlegrounds games.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY; player teaching and repeated-play metrics.
- **Check:** —

### L08a-0061 · —
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\Combat\Moveset identity and mastery.md`
- **Gist:** Character identity as recurring decisions, option maps and skill ranges in an arena.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY; moveset design, not cutscene staging.
- **Check:** —

### L08a-0062 · —
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\INDEX.md`
- **Gist:** Index of the archive's curricula and studies.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; navigation page.
- **Check:** —

### L08a-0063 · C7, G1
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\Modeling\Model and map QA playbook.md`
- **Gist:** Review order for models and maps: silhouette, closest cinematic view, lighting test, import fidelity, collision intent, measured performance.
- **Verdict:** REFERENCE
- **Applies to:** C7; VaderStage324; S03; S12; QA-VIS
- **How:** G1's look-dev of the v120 hall at O should follow this order: silhouette of ribs and door against the spill, then the closest lens (S03 at the mask, S06 under the ceiling) for exposed part seams, then the dark lighting test before any animation.
- **Check:** QA-VIS

### L08a-0064 · —
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\Modeling\Smooth sculpted forms - retopology and export.md`
- **Gist:** How to make organic props genuinely round: segments, remeshing, bevels, export.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER; the hall and crates are hard-surface Parts; no new model is made.
- **Check:** —

### L08a-0065 · FX-AURA-HAZE
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\VE01 Sprite and flipbook authoring for nonmesh effects.md`
- **Gist:** Design the sprite and its life cycle before adding count; test against dark, medium and bright backgrounds at combat distance.
- **Verdict:** APPLIED
- **Applies to:** C4; FX-AURA-HAZE; FX-STROKE; QA-VIS
- **How:** The haze texture choice is tested on the three backgrounds this hall really has: black (S02 before ignition), strobe-red haze (S05, S10) and the cold door spill (S01, S12). A smoke sprite that only reads on one of them fails. Uniform rotation and scale are avoided so the haze does not stamp a repeated flower around his feet.
- **Check:** QA-VIS, QA-VFX-08

### L08a-0066 · FX-BOLT, FX-PIN, FX-CATCH
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\VE02 Lightning trails and beams with readable power paths.md`
- **Gist:** Power paths need a clear origin, route and end; airborne hits should not leave a floating ground ring; weapon arcs follow the real weapon; screen flashes stay separate from world effects.
- **Verdict:** APPLIED
- **Applies to:** C4; FX-BOLT; FX-DEFLECT; FX-PIN; FX-CATCH; QA-VFX-02; QA-CAM-08
- **How:** Each bolt reads muzzle → deflection point on the blade → outgoing end (brief §9.3 item 9). FX-CATCH's ring is centred on the palm and the opponent in mid-air, with dust only on the floor below, never a ground ring under an airborne body. No free-floating crescent or arc sheet; the 14.05 dark pulse stays a separate screen layer so ReducedFlashes can drop it alone.
- **Check:** QA-VFX-02, QA-CAM-08

### L08a-0067 · FX-IGNITE, FX-DEACTIVATE
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\VE03 Materialization shields and disappearance states.md`
- **Gist:** Constructs need forming, stable, struck and collapse states; every temporary state needs a clean exit on interruption.
- **Verdict:** APPLIED
- **Applies to:** C4; FX-IGNITE; FX-DEACTIVATE; FX-BLADE; QA-LIF-03
- **How:** The blade is a state machine: forming (4.30, 0.18 s growth from the emitter), stable (flicker ±12 % at 7–11 Hz), struck (deflection flares), collapsing (22.80, 0.15 s). The stable state must stay below the flare's brightness so deflections have headroom. The interrupt at 4.31 must end the blade cleanly, never leave a half-length blade.
- **Check:** QA-LIF-03

### L08a-0068 · —
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\VE06 Modular kits UV density and material consistency.md`
- **Gist:** Modular arena kits with consistent pivots, texel density and trim sheets.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER; the hall reuses v120's Part builder; no new kit or UV work.
- **Check:** —

### L08a-0069 · —
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\VE07 Kahndaq sand rock and organic terrain transitions.md`
- **Gist:** Dusty sand arenas read through mass, erosion and warm mineral variation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER; terrain and map material authoring for Kahndaq, not a steel corridor.
- **Check:** —

### L08a-0070 · —
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\VE08 Gotham and Metropolis arena composition and navigation.md`
- **Gist:** Arena composition bands, engagement networks and landmarks for Gotham and Metropolis.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY; playable map layout, not the remote cinematic set.
- **Check:** —

### L08a-0071 · C7, C8, K-05
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\VE10 Arena runtime budgets collision destruction and VFX readability.md`
- **Gist:** Test overlap, destruction, remote effects and cinematic return together; never assume a far set is loaded; average frame rate hides a hitch at contact.
- **Verdict:** APPLIED
- **Applies to:** C7; C8; VaderStage324; K-01; K-05; QA-LIF-06; brief 9.8
- **How:** The ~600-part hall at O must be ready before the 1.00 s black hold ends (stand-ins otherwise). Performance is judged on the worst frames at 4.30 (ignition), 14.05 (catch pulse) and 19.30 (stroke stack), not averages. Cosmetic debris and residual haze carry bounded lifetimes and leave nothing after teardown.
- **Check:** QA-LIF-06, QA-VFX-05

### L08a-0072 · —
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\VFX modeling and map curriculum INDEX.md`
- **Gist:** Curriculum index with metadata-only tutorial candidates.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; index page.
- **Check:** —

### L08a-0073 · —
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Tools\Plugins and tools.md`
- **Gist:** Downloaded but not installed plugin packages and unavailable tools.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; the cut installs no plugin.
- **Check:** —

### L08a-0074 · C4, C7
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Tools\VFX bootstrap compatibility.md`
- **Gist:** The live Forge runtime differs from upstream and from an old bootstrap's hardcoded version; never fabricate or replace EmitModule; never save for the owner.
- **Verdict:** CONSTRAINT
- **Applies to:** C4; C7; VaderFX324; QA-CON-05
- **How:** `VaderFX324` builds native Beams, emitters and lights itself and calls no EmitModule API, so no runtime version question arises; nothing may replace or wrap `ReplicatedStorage.EmitModule`. Phase C ends with "Ctrl+S, then Publish" for the owner.
- **Check:** QA-CON-05

## Research \ Development Showcase Studies

### L08a-0075 · S10, S11, S12
- **Path:** `90 Research Archive\Campaigns\Development Showcase Studies 2026-10-15\Duvall Drive - material coherence and intentional wear.md`
- **Gist:** Official Duvall Drive images: coherent material families, wear that follows a cause; dark mood can merge a combat target with its background.
- **Verdict:** REFERENCE
- **Applies to:** C1; C4; S10a; S11; S12; QA-VIS
- **How:** The warning applies directly: in a near-black hall a dark-costumed opponent (Batman, Venom, Vader himself) can merge with the walls. C1's backdrop audit must place the door spill or a strobe behind the opponent in S10a and S11. Any dressing wear (Vents, PanelCavity) follows a cause (scorch near a lamp, scuffs at floor level).
- **Check:** QA-VIS, QA-CAM-05

### L08a-0076 · —
- **Path:** `90 Research Archive\Campaigns\Development Showcase Studies 2026-10-15\Evidence and provenance.md`
- **Gist:** Provenance for seven official images and a sampled trailer.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; provenance table.
- **Check:** —

### L08a-0077 · —
- **Path:** `90 Research Archive\Campaigns\Development Showcase Studies 2026-10-15\INDEX.md`
- **Gist:** Index of three showcase studies with evidence limits.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; index page.
- **Check:** —

## Research \ Intensive Research 2026-10-15

### L08a-0078 · —
- **Path:** `90 Research Archive\Campaigns\INDEX.md`
- **Gist:** Top-level research hub routing to every campaign.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; navigation hub.
- **Check:** —

### L08a-0079 · M1, M2, M5, C6
- **Path:** `04 Characters and Pop Culture\Intensive Research\Characters\INDEX.md`
- **Gist:** Candidate video links for all roster names; only 19 have sampled evidence; Vader's Rogue One hallway link is search metadata only; Stormtrooper and Maul have sampled studies.
- **Verdict:** APPLIED
- **Applies to:** C6; M1; M2; M5; QA-VIS
- **How:** Confirms in the vault's own words that the Rogue One hallway clip (9Z8mgkqjq90) is "search metadata only": no local file, so M1 receipts are `memory`/`description`, and no download is allowed in this phase. M2 (zg7mHDRg5WY, 32 timestamps) and M5 (Maul, 48 stills) are the only Star Wars motion evidence C6 can cite as sampled frames.
- **Check:** QA-VIS

### L08a-0080 · —
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\FINAL REPORT.md`
- **Gist:** Audit of the four-hour pass: 54 videos, sampled-only evidence, 19 roster entries with scene samples.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE; its Star Wars coverage facts are carried by L08a-0079.
- **Check:** —

### L08a-0081 · —
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\INDEX.md`
- **Gist:** Index of the pass's prompts and studies.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; index page.
- **Check:** —

### L08a-0082 · M2, M5
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Media\INDEX.md`
- **Gist:** Table of 54 downloaded references with sampled-review scope, including the Tantive IV corridor and the Maul vs Ahsoka production feature.
- **Verdict:** REFERENCE
- **Applies to:** C6; M2; M5
- **How:** Gives C6 the local paths for its receipts: `Media/Tutorials/zg7mHDRg5WY.mp4` (Stormtroopers assault Tantive IV, 32 sampled timestamps) and `Media/Tutorials/-k5lHp6g77s.mp4` (Maul vs Ahsoka, 48 sampled timestamps); both marked "not continuous viewing", which receipts must repeat.
- **Check:** QA-VIS

### L08a-0083 · S08, global
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Prompts\AAA production master prompt.md`
- **Gist:** Reusable AAA brief: shot purpose before movement, partial orbits around a suspended beat, restoration as a lifecycle, flipbook fallbacks, a deliberate palette, FIXED/IMPROVED/TESTED/FOUND/NEXT reports.
- **Verdict:** APPLIED
- **Applies to:** S08; C1; C4; C7; C8; QA-CAM-10; QA-LIF-03
- **How:** S08 is exactly its "partial orbit around a suspended beat": about 50° on the −x half, arriving on the clash frame, not a full revolution. Palette per its rule: dominant near-black steel, supporting deep red (strobes), brightest accent the blade core, darkest separator AURA_SHADOW. Restore runs on finish, target loss, reset and cancel; the report uses its five headings.
- **Check:** QA-CAM-10, QA-LIF-03

### L08a-0084 · K-01, S03, global
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Prompts\Non-mesh VFX production and evidence.md`
- **Gist:** Non-mesh brief: layered responsibilities, impact tied to the approved event, designed recovery, negative space at heads and hands, evidence states.
- **Verdict:** APPLIED
- **Applies to:** C4; FX-AURA-HAZE; FX-CATCH; FX-STROKE; S03; S08; QA-CAM-10
- **How:** Protected gaps: the mask in S03 (haze curls off the shoulders, never across the visor), the palm at K-01 (nothing brighter than the blade crosses it), the blade-to-chest contact at 19.30. FX-STROKE's spark burst is tied to the 19.30 event only. Weapon-attached effects follow the hilt's authored axis.
- **Check:** QA-CAM-10, QA-VFX-08

### L08a-0085 · C4
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Prompts\Showcase driven VFX brief.md`
- **Gist:** Effect brief method: one-sentence visual target, four-role layer hierarchy, timing table, still-camera review first, reduced-detail tier.
- **Verdict:** REFERENCE
- **Applies to:** C4; C8; QA-VFX-04
- **How:** Each C4 effect row should open with a one-sentence target (for FX-STROKE: "a narrow blade flare at the chest witness throws orange sparks down and away, then clears to smoke within 0.6 s, both bodies readable"). Low tier removes motes and embers before the bolt head or the blade.
- **Check:** QA-VFX-04

### L08a-0086 · S02, S11, B7
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Explosion contraction release and screen occupancy.md`
- **Gist:** A busy preparation, a quieter interval, then a larger release and a low scale view make a release feel bigger; screen occupancy is a design variable.
- **Verdict:** APPLIED
- **Applies to:** B2; B7; S02; S07; S11; C4; C5; QA-AUD-03
- **How:** Two quiet intervals carry the cut's releases: the blackness of B2 before the ignition at 4.30, and the hush 19.18–19.30 before the stroke. FX-PUSH keeps low screen occupancy (low-alpha ripples travelling down the hall) so the bodies, not the wave, carry the push. Each release is reviewed with bloom disabled first.
- **Check:** QA-AUD-03, QA-VFX-06

### L08a-0087 · S12
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Film action and creature spectacle.md`
- **Gist:** Sampled film clips: heavy simple silhouettes against legible industrial spaces; establish-deliver-recover; camera shake as a separate decision.
- **Verdict:** REFERENCE
- **Applies to:** C1; S11; S12
- **How:** The Batman warehouse stills (dark broad back against a legible industrial room) describe S12: Vader as a simple dark mass against the strobing corridor. Shake is chosen per shot (only S09 and S11 punches), compared clean against restrained.
- **Check:** QA-CAM-08

### L08a-0088 · S00, S01, S12
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Jujutsu domain spectacle and transition ownership.md`
- **Gist:** Whole-context changes make spectacle readable, but every transition needs an owner, duration, purpose and return path; full-screen white hides everything.
- **Verdict:** REFERENCE
- **Applies to:** C1; C7; S00; S01; S12
- **How:** Our "domain change" is the blackout (panels dying 1.10–2.70); it is owned by the stage's light programme and ends in the restore under black at 24.60. No white transition exists anywhere; the only full-frame change is to black.
- **Check:** QA-LIF-02, QA-VFX-02

### L08a-0089 · S02, S11
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Lightning and green energy showcase design.md`
- **Gist:** One dominant value peak per event; reserve the broadest form for the strongest beat; test against pale backgrounds.
- **Verdict:** REFERENCE
- **Applies to:** C4; FX-IGNITE; FX-DEFLECT; FX-STROKE
- **How:** One peak per event: the ignition frame (QA-CAM-11), each deflection's small flare, the stroke. The broadest form is reserved for 19.30; D1–D5 flares stay small so the stroke escalates. The pale background here is the door spill (S01, S12).
- **Check:** QA-CAM-11, QA-VFX-06

### L08a-0090 · —
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Loadout callouts and progressive disclosure.md`
- **Gist:** Sci-fi loadout UI with callouts and state ownership.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI; menu design.
- **Check:** —

### L08a-0091 · S06, S07, S08, K-01
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Magneto field effects and controlled gesture.md`
- **Gist:** Magneto spotlight: a restrained gesture commands large forces, the hand is the source, matter separate from energy, the cape must not hide the release hand.
- **Verdict:** APPLIED
- **Applies to:** S06; S07; S08; K-01; V_PIN; V_PUSH; V_CATCH; C2; C4; QA-CAM-10
- **How:** The Force grammar in one note: a calm torso, a deliberate shoulder-to-hand path, a small gesture and a large response (T3 lifted, T4/T5 thrown, the opponent stopped). C2 keeps a visible gap between the left arm and torso in V_PIN, V_PUSH and V_CATCH from the shot's lens, and his cape never covers the palm. C4 checks the ripples with glow off: the bodies' motion must explain the push.
- **Check:** QA-CAM-10, QA-ANI-18

### L08a-0092 · S10, S11
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Night city composition and arena map readability.md`
- **Gist:** Night city flythrough: light following routes, landmarks, very dark regions where a small character can vanish, character colour tests against the map.
- **Verdict:** REFERENCE
- **Applies to:** C1; C4; S04; S10a; S11
- **How:** The emergency lamps E1–E8 alternate walls along the corridor like streetlights along a route, so the lane reads even in black. Its warning about very dark regions applies to dark-costumed opponents; test a dark (Batman) and a pale target in S10a/S11.
- **Check:** QA-VIS

### L08a-0093 · B3, B6, C2
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Optimus Prime weight support and mechanical acting.md`
- **Gist:** Weight is shown through support, contact and attention, not slowness; a contact ledger for every support; rigid plates on believable pivots.
- **Verdict:** REFERENCE
- **Applies to:** C2; B3; B6; K-07
- **How:** Vader's weight comes from fully planted soles (K-07, ≥ 3 frames each), the weight transfer onto the front foot in V_PUSH and the head directing attention, not from slowing his playback; his walk is slow by choice of stride, while each step's contact and transfer stay crisp.
- **Check:** QA-ANI-05

### L08a-0094 · FX-AURA-HAZE, FX-AURA-FLICKER
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Portal structure and non-mesh atmosphere.md`
- **Gist:** A stable solid anchor, slower outer rhythm, medium inner energy and fast small sparks; keep bright fragments off heads.
- **Verdict:** REFERENCE
- **Applies to:** C4; FX-AURA-HAZE; FX-AURA-RIM; FX-AURA-FLICKER
- **How:** The same three rhythms structure the aura: the silhouette is the stable anchor, the haze moves slowly (rise 0.3–0.8 studs/s), the blade light flickers at 7–11 Hz, sparks are fast and rare. Nothing bright crosses the mask.
- **Check:** QA-VFX-08

### L08a-0095 · —
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Sebastian whale summon and water scale.md`
- **Gist:** Whale summon component study.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; summon scale study with nothing for the hallway.
- **Check:** —

### L08a-0096 · —
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Sentry power states and Cyborg machinery.md`
- **Gist:** Sentry and Cyborg power states.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; other heroes' power states.
- **Check:** —

### L08a-0097 · —
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Spatial inventory and readable world interfaces.md`
- **Gist:** Spatial inventory panel placement.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI; interface layout.
- **Check:** —

### L08a-0098 · S03, S12, B7
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Thragg presence and character identity discipline.md`
- **Gist:** Thragg teaser study: authority through staging, one dominant silhouette, stillness broken by a chosen change, force without gore, identity discipline.
- **Verdict:** APPLIED
- **Applies to:** S03; S10b; S12; C1; C2; QA-VFX-07
- **How:** "A small head turn can precede a large bodily commitment": the head turn at 5.60 in S03 precedes the fire and the walk. S12 lets him stand still while the strobes and haze move around him. Recovery after the stroke leaves him in V_FINAL, an intentional destination, not a drift. Force reads through trajectory and sparks, never injury.
- **Check:** QA-VFX-07, QA-ANI-16

### L08a-0099 · S04
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\TikTok showcases and layered effects.md`
- **Gist:** Four TikTok showcases and a method: name the strongest shape, find the quietest and loudest moments, evaluate at three distances.
- **Verdict:** REFERENCE
- **Applies to:** C4; S04; FX-BOLT
- **How:** Bolts are judged at three distances: at the muzzle (S04 near lens), mid-hall, and at the deflection 10–20 studs away, where the bolt head must still read as a narrow streak. Strongest shape named: "a red streak meets the blade and leaves at an angle".
- **Check:** QA-VIS

### L08a-0100 · S11, K-05, C2
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Weapon mass and the twelve principles.md`
- **Gist:** Roblox weapon practice reel: a long weapon magnifies rotation errors at its tip; twelve principles as review questions for heavy weapons and grip changes.
- **Verdict:** APPLIED
- **Applies to:** C2; S11; K-05; V_WINDUP; V_STROKE_END; QA-ANI-12; QA-ANI-14
- **How:** The blade (nominal 2.8·sV, v264's length, ⟂C2) magnifies wrist errors at its tip, so C2 tracks hilt, tip, both hands and pelvis separately through the wind-up and stroke. The left hand joins the hilt at 18.45 and never slides along it; the body absorbs follow-through after 19.37 while the grip holds. The tip's arc is checked between key poses, not only at them.
- **Check:** QA-ANI-12, QA-ANI-14

## Research \ Motion Manga and Character Atlas 2026-10-17

### L08a-0101 · B5, K-09, C3
- **Path:** `04 Characters and Pop Culture\Motion Atlas\Character Combat Profiles\Black Panther - poised pounces and kinetic punctuation.md`
- **Gist:** T'Challa profile: composed attention broken by selected pounces; a pounce needs compression, commitment, an airborne interval and a planned reception on rigid R6.
- **Verdict:** REFERENCE
- **Applies to:** C3; B5; K-09; TG_CHARGE; TG_LEAP_STRIKE
- **How:** The opponent's leap is a pounce with an unplanned reception: compression on the last charge stride (12.70, thigh tucked, no splits), commitment at take-off 12.75, the airborne interval (slowed), and the reception replaced by K-01. Look at the compression pose: without it the leap reads as a float.
- **Check:** QA-ANI-09, QA-ANI-14

### L08a-0102 · C2, C3
- **Path:** `04 Characters and Pop Culture\Motion Atlas\Character Combat Profiles\Captain America - shield ownership and grounded initiative.md`
- **Gist:** Steve Rogers profile: one persistent prop organises the phrase; release, travel, return and recapture are separate ownership phases.
- **Verdict:** REFERENCE
- **Applies to:** C2; C3; FX-BLADE; QA-ANI-12
- **How:** The hilt has exactly two ownership phases: welded to the right hand (from S02), then right-plus-left grip for the wind-up and stroke (18.45–19.80), then right only. An opponent's shield or weapon stays attached through the throw and collapse; never left floating at the catch point.
- **Check:** QA-ANI-12

### L08a-0103 · —
- **Path:** `04 Characters and Pop Culture\Motion Atlas\Character Combat Profiles\INDEX.md`
- **Gist:** Index of six combat profiles and their shared rules.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; index page.
- **Check:** —

### L08a-0104 · —
- **Path:** `04 Characters and Pop Culture\Motion Atlas\Character Combat Profiles\Spider-Man - elastic routes and readable acrobatics.md`
- **Gist:** Peter Parker profile: route ingenuity, earned airborne silhouettes, clear landings.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; his acrobatic route language is not this opponent performance.
- **Check:** —

### L08a-0105 · —
- **Path:** `04 Characters and Pop Culture\Motion Atlas\Character Combat Profiles\Wolverine - compact claw pressure and deliberate recovery.md`
- **Gist:** Logan profile: compact pressure with distinct claw paths, no windmilling.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; claw choreography.
- **Check:** —

### L08a-0106 · —
- **Path:** `90 Research Archive\Campaigns\Motion Manga and Character Atlas 2026-10-17\Graph growth report.md`
- **Gist:** Audit of note, link and byte growth.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; growth metrics.
- **Check:** —

### L08a-0107 · —
- **Path:** `90 Research Archive\Campaigns\Motion Manga and Character Atlas 2026-10-17\INDEX.md`
- **Gist:** Atlas home with current owner precedence.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; navigation hub.
- **Check:** —

### L08a-0108 · S07, S08, FX-PUSH
- **Path:** `02 R6 Animation\Motion Atlas\Manga Anime and Cartoon\02 Separate body action lines from speed-line decoration.md`
- **Gist:** Body action line, limb path and speed streaks are different objects; keep a protected-gap map; each effect layer has one job and one direction.
- **Verdict:** APPLIED
- **Applies to:** C1; C2; C4; S07; S08; FX-PUSH; FX-THROW; QA-CAM-10
- **How:** Protected-gap map for the clash frame (14.05): palm to the opponent's torso, mask to the blade, blade to the opponent's weapon. FX-PUSH's ripples have one job (the wave travelling +z) and never cross the mask; FX-THROW's dust follows the body's real path. V_PUSH's action line runs from rear foot through the palm, the torso twist capped at 25°.
- **Check:** QA-CAM-10

### L08a-0109 · C7, global
- **Path:** `02 R6 Animation\Motion Atlas\Manga Anime and Cartoon\04 Turn exposure planning into an editable R6 performance ledger.md`
- **Gist:** Keep pose ids, semantic event ids, time with a declared clock and channel groups separate, so retiming moves every dependent event.
- **Verdict:** APPLIED
- **Applies to:** C2; C3; C4; C7; VaderData324; QA-CON-02
- **How:** The brief already does this: pose names (§7.4), event names (§8.3), a declared clock per row (τ for bodies, real t for camera, audio, strobes). C7's conversion table must make a retime of `catch` move K-01's FX, pulse and hold together, while the strobe programme (real t) does not follow it.
- **Check:** QA-CON-02, QA-FPS-02

### L08a-0110 · C2, B3–B7
- **Path:** `02 R6 Animation\Motion Atlas\Manga Anime and Cartoon\05 Give rigid characters weight personality and scene cohesion.md`
- **Gist:** Weight and personality come from preparation, resistance and settle; design a scene key and three performance verbs; keep secondary motion subordinate.
- **Verdict:** APPLIED
- **Applies to:** C2; C4; B3–B7; S03; S12
- **How:** Three verbs for Vader: notice (head turn), decide (still beat), execute (economical gesture). Scene key for the cut: S12's still, a dark silhouette in red haze with the blade low. Cape and breath stay subordinate: chest rise ≤ 2°, cape motion never larger than his gesture.
- **Check:** QA-ANI-16, QA-VIS

### L08a-0111 · —
- **Path:** `02 R6 Animation\Motion Atlas\Manga Anime and Cartoon\INDEX.md`
- **Gist:** Index of six manga, anime and cartoon studies.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; index page.
- **Check:** —

### L08a-0112 · —
- **Path:** `90 Research Archive\Campaigns\Motion Manga and Character Atlas 2026-10-17\Owner expansion brief.md`
- **Gist:** Owner request to grow the vault with real motion, manga and identity research.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; research mandate, no production value.
- **Check:** —

### L08a-0113 · B5, C2
- **Path:** `14 Studio Production\Motion Atlas\Production Bridges\01 Boxing support meets shield ownership.md`
- **Gist:** Ownership rows for prop, striking arm and support; a prop changes state exactly once; pivots, steps and slides are different contact modes.
- **Verdict:** REFERENCE
- **Applies to:** C2; C3; K-07; K-06
- **How:** Vader's turn to square to the charge (12.60) is a declared pivot on a planted sole, not a slide; the opponent's landing skid (K-06, 1.0 along +z) is a declared slide with entry and exit. Each mode gets its own row so QA-ANI-05 exempts only what is declared.
- **Check:** QA-ANI-05, QA-ANI-06

### L08a-0114 · B5, B6, C3, C8
- **Path:** `14 Studio Production\Motion Atlas\Production Bridges\02 Parkour support becomes a readable web route.md`
- **Gist:** Build a route card (start support, take-off, anchor, release, landing) and an uncut diagnostic before choosing cuts.
- **Verdict:** REFERENCE
- **Applies to:** C3; C8; B5; B6; K-01; K-06
- **How:** The opponent's route card: TG0 → charge plants → take-off (0.4, 0, 33.5) at 12.75 → "anchor" KC at 14.05 (held by the Force) → release 14.65 → landing TL 15.00 → rest 15.35. C8 renders it once uncut from a fixed side lens with effects off before the shot cameras are judged.
- **Check:** QA-ANI-14, QA-VIS

### L08a-0115 · —
- **Path:** `14 Studio Production\Motion Atlas\Production Bridges\03 A shield kick with a real chamber and a clear return.md`
- **Gist:** Kick phrase with a defensive prop: chamber, support ledger, closed planted interval at take-off.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; the cut has no kick.
- **Check:** —

### L08a-0116 · D1–D5, K-05, FX-DEFLECT
- **Path:** `14 Studio Production\Motion Atlas\Production Bridges\04 Manga action paths become honest claw trails.md`
- **Gist:** Effects follow the real weapon path; contact accents sit at the verified contact region and are never the only evidence of a hit.
- **Verdict:** APPLIED
- **Applies to:** C4; FX-DEFLECT; FX-STROKE; D1–D5; K-05; QA-VFX-07
- **How:** Each deflection flare sits at the computed meeting point on the blade segment (≤ 0.15, brief §7.3) and the outgoing bolt starts there; K-05's sparks sit at the chest/guard witness and the floor. The opponent's TG_STRUCK pose must sell the hit without the sparks. Weapon history is never drawn as a Trail (SaberTrailPolicy133).
- **Check:** QA-VFX-01, QA-VFX-07

### L08a-0117 · C8
- **Path:** `14 Studio Production\Motion Atlas\Production Bridges\05 Character identity survives the same movement problem.md`
- **Gist:** Give heroes the same neutral problem and check that identity comes from motion, with textures and effects hidden.
- **Verdict:** REFERENCE
- **Applies to:** C8; C2; QA-VIS
- **How:** C8's effects-off pass (brief §10, QA-VIS) is this test: with blade, haze and strobes hidden, Vader's walk and gestures must still read as him (vertical body, economical hands, stable head), distinct from the opponent's frantic charge.
- **Check:** QA-VIS

### L08a-0118 · —
- **Path:** `14 Studio Production\Motion Atlas\Production Bridges\INDEX.md`
- **Gist:** Index of six production-bridge exercises.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; index page.
- **Check:** —

### L08a-0119 · B1, C2, C3
- **Path:** `02 R6 Animation\Motion Atlas\Real Motion\01 Boxing guard and weight transfer as a readable R6 performance.md`
- **Gist:** Coach footage: one arm extends while the other guards, the trunk turns, a heel lifts; author key poses and a quiet guard rather than constant jitter.
- **Verdict:** APPLIED
- **Applies to:** C2; C3; B1; TG_GUARD; TR_AIM_STAND; V_DARK_STAND; QA-ANI-16
- **How:** "One slow breathing influence, one deliberate attention change" replaces jitter: the opponent's TG_GUARD (0.30–12.25) gets a breath layer and a scanning head turn, not ≤ 2° noise on every joint; the troopers likewise. Proposal for C3: express the brief's "≤ 2° noise" as breath plus scan only. Vader's dark stand is the same, slower.
- **Check:** QA-ANI-16

### L08a-0120 · B6, C3
- **Path:** `02 R6 Animation\Motion Atlas\Real Motion\02 Kicking support rotation and recovery without imaginary knees.md`
- **Gist:** Kukkiwon kick samples: chamber, extension, refold, replacement step; R6 uses intended thigh-torso overlap, no imaginary knee.
- **Verdict:** REFERENCE
- **Applies to:** C3; TG_KNEEL_RISE; T1; T2; K-10; QA-ANI-09
- **How:** No kick here, but its R6 rule governs every kneel: the opponent's rise to one knee (16.20–16.90) and T1/T2's kneeling aim pitch the thigh into the torso, never splay sideways; hip roll ≤ 20°.
- **Check:** QA-ANI-08, QA-ANI-09

### L08a-0121 · B5, B6, K-06
- **Path:** `02 R6 Animation\Motion Atlas\Real Motion\05 Parkour trajectories and changing support for rigid avatars.md`
- **Gist:** Write the support story first; separate root travel from body rotation; supports need entry, hold and release poses.
- **Verdict:** APPLIED
- **Applies to:** C3; B5; B6; K-03; K-06; K-09; QA-ANI-14
- **How:** The opponent's leap and throw are ballistic roots in τ with body rotation as a separate layer, so pose changes never wobble the arc. T3's pin has entry (10.55 back meets y 14), hold and release (12.20) poses; the landing at TL has entry (back and hip at 15.00), skid, and rest.
- **Check:** QA-ANI-14, QA-ANI-06

### L08a-0122 · —
- **Path:** `02 R6 Animation\Motion Atlas\Real Motion\INDEX.md`
- **Gist:** Index of six real-motion studies.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; index page.
- **Check:** —

## Research \ Non-mesh VFX Production 2026-10-16

### L08a-0123 · —
- **Path:** `03 VFX\Non-mesh Production\Completion and validation.md`
- **Gist:** Audit of the first non-mesh pass.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; completion audit.
- **Check:** —

### L08a-0124 · FX-AURA-HAZE, FX-IGNITE, FX-DEACTIVATE
- **Path:** `03 VFX\Non-mesh Production\Design Recipes\01 Hellfire tongues and detached smoke.md`
- **Gist:** Fire recipe: source-attached flame, detached world-space smoke and embers, separate textures per material, stop births before letting residue finish.
- **Verdict:** APPLIED
- **Applies to:** C4; FX-AURA-HAZE; FX-IGNITE; FX-DEACTIVATE; FX-STROKE; QA-VFX-08
- **How:** Proposal for C4: aura haze is born at body and cape attachments but lives in world space (not locked to the part), so as he walks it peels off behind him instead of riding along; it must not snap back when he stops. At 22.80 births stop and existing haze finishes (residual haze allowed after 22.95, QA-VFX-08). The ignition shows its source (emitter flare) before the blade length.
- **Check:** QA-VFX-08

### L08a-0125 · —
- **Path:** `03 VFX\Non-mesh Production\Design Recipes\04 Lightning with stable connections and brief branches.md`
- **Gist:** Thor/Flash lightning: a stable main path with brief subordinate branches.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; lightning recipe; no lightning in this cut.
- **Check:** —

### L08a-0126 · FX-CATCH, S08
- **Path:** `03 VFX\Non-mesh Production\Design Recipes\05 Spatial magic with an open center.md`
- **Gist:** Doctor Strange casting frame from world-space beam arcs with an open centre; edge-on rings lose width.
- **Verdict:** REFERENCE
- **Applies to:** C4; C1; FX-CATCH; FX-PUSH; S08
- **How:** FX-CATCH's dark ring bursts at 14.05 while the S08 lens is still orbiting; a ring perpendicular to the palm-to-opponent axis may be nearly edge-on to the lens. Proposal for C4/C1: orient or tilt the ring plane so it faces the 14.05 lens by at least 30°, keeping an open centre so the palm stays visible.
- **Check:** QA-CAM-10

### L08a-0127 · —
- **Path:** `03 VFX\Non-mesh Production\Design Recipes\INDEX.md`
- **Gist:** Index of six first-pass recipes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; index page.
- **Check:** —

### L08a-0128 · FX-BLADE, FX-BOLT
- **Path:** `03 VFX\Non-mesh Production\Engine and Lifecycle\02 Beam paths need attachment axes and texture units.md`
- **Gist:** Beam paths come from attachment X axes and CurveSize; TextureSpeed is UV cycles per second; reset every property on reuse.
- **Verdict:** APPLIED
- **Applies to:** C4; C7; FX-BLADE; FX-BOLT; VaderFX324; QA-ANI-12
- **How:** The blade's Beams run between the emitter attachment and a tip attachment with CurveSize0/1 = 0, so the blade is a straight line whatever the attachment axes; its line is the one QA-ANI-12 tests against bodies. Bolt beams reuse two attachments per bolt; if pooled, every property (width, transparency, enabled) is reset before reuse so no bolt flashes at an old position.
- **Check:** QA-ANI-12, QA-VFX-05

### L08a-0129 · global
- **Path:** `03 VFX\Non-mesh Production\Engine and Lifecycle\03 Trails preserve history until the lifecycle clears it.md`
- **Gist:** Trails record movement history; Lifetime, MinLength and WidthScale are distinct; teleports and pool reuse need disable, Clear and rebind.
- **Verdict:** CONSTRAINT
- **Applies to:** C4; VaderFX324; QA-VFX-01; QA-CON-05
- **How:** The cut uses no Trail at all (brief §1.2-4, SaberTrailPolicy133), including bolts and the thrown opponent. This note is the reason: a Trail on a double placed at O would also draw a sheet from its last position. QA-VFX-01 scans for `Trail` instances under our folders.
- **Check:** QA-VFX-01, QA-CON-05

### L08a-0130 · global
- **Path:** `03 VFX\Non-mesh Production\Engine and Lifecycle\04 Flipbook lifetime and texture sampling change the performance.md`
- **Gist:** OneShot flipbooks spread over particle lifetime; clients may disable flipbooks under memory pressure; keep a meaningful static fallback.
- **Verdict:** CONSTRAINT
- **Applies to:** C4; FX-AURA-HAZE; FX-STROKE; QA-VFX-04
- **How:** Any flipbook (smoke, sparks) must still read as a static image if the client drops flipbooks; a OneShot sheet's strongest cell is placed relative to the particle lifetime C4 sets, not its frame rate.
- **Check:** QA-VFX-04

### L08a-0131 · C7, QA-LIF-03
- **Path:** `03 VFX\Non-mesh Production\Engine and Lifecycle\05 Separate effect birth cancellation and replay authority.md`
- **Gist:** Every cast owns a lifetime with soft and hard stops; stale callbacks must not revive retired effects; late observers reconstruct the current phase.
- **Verdict:** APPLIED
- **Applies to:** C4; C7; VaderFX324; VaderDirector324; QA-LIF-03; QA-FPS-03
- **How:** Hard stop on interrupts (2.0, 4.31, 13.2, 14.07, 19.31, 23.0): everything destroyed at once. Soft stop at 22.80: no new births, residue fades. FX is evaluated from τ every frame (C4 rows keyed in time), so random-order sampling gives the same picture (QA-FPS-03) and no delayed callback can revive a retired effect.
- **Check:** QA-LIF-03, QA-FPS-03

### L08a-0132 · C7, C8
- **Path:** `03 VFX\Non-mesh Production\Engine and Lifecycle\06 Measure non-mesh cost without erasing the attack.md`
- **Gist:** Non-mesh is not automatically cheap; measure frame-time distributions, warm versus first use, and build quality tiers around meaning.
- **Verdict:** APPLIED
- **Applies to:** C7; C8; VaderFX324; brief 9.8; QA-VFX-04
- **How:** Brief 9.8's budgets (director ≤ 0.6 ms average, ≤ 1.5 ms worst, ≤ 600 particles) are measured as a distribution with the worst frame named (expected 19.30), on a first run and a warm run. The low tier keeps the bolt heads, the blade and the K-05 sparks; it drops motes, embers and secondary haze.
- **Check:** QA-VFX-04

### L08a-0133 · C4
- **Path:** `03 VFX\Non-mesh Production\Engine and Lifecycle\07 Verify Forge editor runtime and export as separate contracts.md`
- **Gist:** Forge editor, export and runtime are separate contracts; Finished is not visual extinction; EmitDuration and speed curves are ambiguous.
- **Verdict:** REFERENCE
- **Applies to:** C4; VaderFX324
- **How:** Explains why VFX Forge stays an authoring tool here: C4 reads values off Forge presets and types them into native emitters; nothing in the cut waits on a Forge "Finished" signal.
- **Check:** QA-VFX-05

### L08a-0134 · —
- **Path:** `03 VFX\Non-mesh Production\Engine and Lifecycle\INDEX.md`
- **Gist:** Index of seven engine and lifecycle contracts.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; index page.
- **Check:** —

### L08a-0135 · —
- **Path:** `03 VFX\Non-mesh Production\Expansion 02\Completion and validation.md`
- **Gist:** Audit of the second non-mesh pass.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; completion audit.
- **Check:** —

### L08a-0136 · —
- **Path:** `03 VFX\Non-mesh Production\Expansion 02\Design Recipes\01 Water momentum and frost deposition.md`
- **Gist:** Water and frost recipe with distinct grammars.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; no water or frost here.
- **Check:** —

### L08a-0137 · FX-BOLT, D1–D5
- **Path:** `03 VFX\Non-mesh Production\Expansion 02\Design Recipes\03 Projectile wakes and air-pressure intervals.md`
- **Gist:** The head stays on the authoritative path, the wake explains past motion, contact ends or transforms it; pressure collars need a reason; stable path frames near vertical.
- **Verdict:** APPLIED
- **Applies to:** C3; C4; FX-BOLT; FX-DEFLECT; D1–D5; K-02; QA-ANI-14
- **How:** Bolt heads ride `C.Bolt(id, τ)`; the tail is clamped to the muzzle for its first 2.4 studs (C4) and is truncated at the deflection point, where the outgoing bolt is a new beam. No pressure collars on bolts (no reason for them). Outgoing directions that go steeply up toward the ceiling need a frame that does not flip; C3 tests one near-vertical rebound.
- **Check:** QA-ANI-14, QA-VIS

### L08a-0138 · FX-AURA-HAZE
- **Path:** `03 VFX\Non-mesh Production\Expansion 02\Design Recipes\04 Poison acid and smoke with different visual grammar.md`
- **Gist:** Gas, acid and smoke need distinct material grammars, readable boundaries and clouds that keep sightlines.
- **Verdict:** REFERENCE
- **Applies to:** C4; FX-AURA-HAZE; FX-STROKE
- **How:** The aura haze (slow, dark, rising, light-catching) must look different from the stroke's smoke (fast, warm-grey, short) and the Atmosphere haze (uniform depth). The aura keeps sightlines: it never fills the space between him and the opponent in S10b.
- **Check:** QA-VFX-08

### L08a-0139 · C7, QA-LIF-02
- **Path:** `03 VFX\Non-mesh Production\Expansion 02\Design Recipes\05 Teleport handoffs and honest dissolve illusions.md`
- **Gist:** Departure and arrival are separate instances; never drag residue; restore only the visibility changes this cast owns.
- **Verdict:** APPLIED
- **Applies to:** C7; VaderDirector324; VaderStage324; QA-LIF-02
- **How:** The director hides other players and (through the 310 filter) the costume saber; restore puts back exactly the values it saved, never "make every descendant visible", which would reveal accessories the game hides on purpose.
- **Check:** QA-LIF-02

### L08a-0140 · global
- **Path:** `03 VFX\Non-mesh Production\Expansion 02\Design Recipes\06 Weather layers that respect the arena.md`
- **Gist:** Weather at three scales; local gusts use local particle motion, never Workspace.GlobalWind; camera-following births must not drag live particles.
- **Verdict:** CONSTRAINT
- **Applies to:** C4; VaderStage324; FX-PUSH; FX-AURA-HAZE; QA-LIF-02
- **How:** FX-PUSH's swept dust and the haze drift use their own emitter velocities; `Workspace.GlobalWind` is never touched. The hall's Atmosphere density is set by the stage and saved and restored with Lighting. No emitter follows the camera.
- **Check:** QA-LIF-02

### L08a-0141 · —
- **Path:** `03 VFX\Non-mesh Production\Expansion 02\Design Recipes\INDEX.md`
- **Gist:** Index of six expansion recipes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; index page.
- **Check:** —

### L08a-0142 · FX-AURA-HAZE
- **Path:** `03 VFX\Non-mesh Production\Expansion 02\Engine and Lifecycle\01 Texture alpha is a production contract not a glow fix.md`
- **Gist:** Alpha interpretation, silhouette and tint behaviour decide how a texture reads; a strongly coloured source resists a new tint.
- **Verdict:** APPLIED
- **Applies to:** C4; FX-AURA-HAZE; FX-BOLT; QA-VFX-01
- **How:** The haze must come from a neutral (grey) smoke texture in `VFXTextures181` so C4's mid-grey with LightInfluence can be lit red; a pre-coloured texture would fight the tint. Each texture's job is written beside its id, and edges are checked on black and on the cold spill, the two extremes of this hall.
- **Check:** QA-VFX-01

### L08a-0143 · GRADE-PRESSURE, K-01
- **Path:** `03 VFX\Non-mesh Production\Expansion 02\Engine and Lifecycle\03 Own screen feedback lights and highlights without hijacking the scene.md`
- **Gist:** One owner per shared property, owned post-effect instances only, survive camera replacement, never let screen treatment repair weak motion.
- **Verdict:** APPLIED
- **Applies to:** C4; C7; GRADE-PRESSURE; FX-CATCH; FX-STROKE; QA-LIF-02; QA-LIF-05
- **How:** The director creates its own ColorCorrection, Blur and Bloom instances and owns them alone; it never tweens the map's. The −0.02 exhale dip, the 14.05 dark pulse and the 19.30 warm flash are additive requests on those owned instances. A foreign camera lease (QA-LIF-05) leaves them restorable.
- **Check:** QA-LIF-02, QA-LIF-05

### L08a-0144 · C7, S00
- **Path:** `03 VFX\Non-mesh Production\Expansion 02\Engine and Lifecycle\04 Prepare assets and streamed targets before the effect deadline.md`
- **Gist:** Readiness has four states; PreloadAsync reports per-asset status without erroring; suppress obsolete bursts instead of playing them late.
- **Verdict:** APPLIED
- **Applies to:** C7; VaderDirector324; S00; QA-LIF-06
- **How:** The director preloads its texture and sound ids during the black hold (≤ 1.00 s) and records each status. If a texture is not ready by 4.30, the ignition still plays (untextured Beam core plus light), never late. A missed deflection flare is dropped, not replayed after its bolt has left.
- **Check:** QA-LIF-06

### L08a-0145 · C7
- **Path:** `03 VFX\Non-mesh Production\Expansion 02\Engine and Lifecycle\05 Replicate approved effect intent without trusting cosmetic claims.md`
- **Gist:** Replicate a bounded approved effect meaning, never arbitrary commands; separate input intent from approved outcome.
- **Verdict:** CONSTRAINT
- **Applies to:** C7; VaderDirector324; QA-CON-05
- **How:** The cut adds no remote and accepts nothing from clients: every participant runs the same spec from the server payload `{caster, target, id}`; the server owns the damage at 19.30.
- **Check:** QA-CON-05

### L08a-0146 · —
- **Path:** `03 VFX\Non-mesh Production\Expansion 02\Engine and Lifecycle\INDEX.md`
- **Gist:** Index of seven expansion engine studies.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; index page.
- **Check:** —

### L08a-0147 · —
- **Path:** `03 VFX\Non-mesh Production\Expansion 02\INDEX.md`
- **Gist:** Expansion 02 hub.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; navigation hub.
- **Check:** —

### L08a-0148 · FX-AURA-FLICKER, K-01
- **Path:** `03 VFX\Non-mesh Production\Expansion 02\Lab\Atlas integrity and temporal sampling counterexamples.md`
- **Gist:** Offline lab: a one-cell peak is missed at 30 Hz but seen at 60 Hz; essential cues must not live in one fragile frame.
- **Verdict:** APPLIED
- **Applies to:** C4; FX-AURA-FLICKER; FX-AURA-RIM; FX-CATCH; QA-VFX-03
- **How:** Proposal for C4: every essential peak lasts at least 2 frames at 30 Hz (≥ 0.067 s): each strobe flash crest, each deflection flare, the 14.05 dark pulse. The blade flicker at 7–11 Hz stays a smooth curve sampled from real t, so 30, 60 and 144 Hz show the same flicker within 10 %.
- **Check:** QA-VFX-03

### L08a-0149 · —
- **Path:** `03 VFX\Non-mesh Production\Expansion 02\Lab\INDEX.md`
- **Gist:** One-line index of the atlas lab.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; index page.
- **Check:** —

### L08a-0150 · C4, C8
- **Path:** `03 VFX\Non-mesh Production\Expansion 02\Prompts\Claude non-mesh failure-driven authoring protocol.md`
- **Gist:** Iterate from falsifiable visual questions, a hypothesis ledger, plain/essential/complete comparisons and the worst frame.
- **Verdict:** APPLIED
- **Applies to:** C4; C8; QA-VIS
- **How:** QA-VIS reviews each effect as three matched captures (plain, essential, complete) from the shot camera, and states falsifiable questions: "does the bolt bend at the blade within 0.15?", "does the haze read as darkness against the spill in S01?". The worst frame is reported, not the best.
- **Check:** QA-VIS

### L08a-0151 · —
- **Path:** `03 VFX\Non-mesh Production\Expansion 02\Prompts\INDEX.md`
- **Gist:** One-line index of the failure-driven protocol.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; index page.
- **Check:** —

### L08a-0152 · —
- **Path:** `03 VFX\Non-mesh Production\Expansion 02\References\INDEX.md`
- **Gist:** Receipt table for five expansion visual references.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; receipt list; the studies are ledgered individually.
- **Check:** —

### L08a-0153 · —
- **Path:** `03 VFX\Non-mesh Production\Expansion 02\Visual Studies\01 Ice moveset separates gathering filaments from solid aftermath.md`
- **Gist:** Ice moveset samples: gathering filaments, a contact swirl, a bright release, then solid ice.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; ice construction with no transfer to the hall.
- **Check:** —

### L08a-0154 · FX-AURA-HAZE, FX-STROKE
- **Path:** `03 VFX\Non-mesh Production\Expansion 02\Visual Studies\02 Flipbook library previews reveal contour and context differences.md`
- **Gist:** A flipbook catalog shows contour families (smoke, fire, lightning, water); choose textures by visual job; check the strongest cell is visible at the lifetime used.
- **Verdict:** REFERENCE
- **Applies to:** C4; FX-AURA-HAZE; FX-STROKE; FX-IMPACT-WALL
- **How:** C4 picks textures by job: a soft filled smoke contour for the aura, a ragged short puff for the stroke and wall impacts, a dot or streak for sparks. A catalog row looks different from the hall, so each candidate is checked in the dark hall at the S10b distance.
- **Check:** QA-VIS

### L08a-0155 · —
- **Path:** `03 VFX\Non-mesh Production\Expansion 02\Visual Studies\03 Lightning flipbook authoring from path to engine preview.md`
- **Gist:** After Effects lightning strip authoring through export to a Studio emitter.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER; an external texture-authoring pipeline; this cut uploads nothing.
- **Check:** —

### L08a-0156 · FX-IGNITE, FX-DEACTIVATE
- **Path:** `03 VFX\Non-mesh Production\Expansion 02\Visual Studies\05 Portal opening and collapse use different visual sentences.md`
- **Gist:** Opening and closing are different visual sentences, not mechanical reversals; test interruption in each state.
- **Verdict:** APPLIED
- **Applies to:** C4; C2; FX-IGNITE; FX-DEACTIVATE; S02; S12; QA-LIF-03
- **How:** Ignition (4.30) and retraction (22.80) must not be one animation reversed: ignition opens with the emitter flare, grows 0.18 s base to tip, then settles to flicker; retraction withdraws tip to hilt in 0.15 s with no flare, the blade light dies with it and only the strobes remain. Interrupts at 4.31 and 23.0 test both states.
- **Check:** QA-LIF-03, QA-CAM-11

### L08a-0157 · —
- **Path:** `03 VFX\Non-mesh Production\Expansion 02\Visual Studies\INDEX.md`
- **Gist:** Index of five expansion visual studies.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; index page.
- **Check:** —

### L08a-0158 · —
- **Path:** `03 VFX\Non-mesh Production\INDEX.md`
- **Gist:** Non-mesh production atlas hub with a question-to-note routing table.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; navigation hub.
- **Check:** —

### L08a-0159 · C4, global
- **Path:** `03 VFX\Non-mesh Production\Prompts\Claude non-mesh VFX production brief.md`
- **Gist:** Working brief: a one-sentence required read per effect and a per-layer table of job, representation, carrier, space, orientation, timeline, hierarchy, lifecycle and reduced tier.
- **Verdict:** APPLIED
- **Applies to:** C4; VaderFX324; QA-VFX-04; QA-VFX-05
- **How:** Every C4 `fx` row carries these columns; required reads, e.g. FX-BOLT "where the shot travels and where it turns", FX-PIN "which hand lifts T3", FX-AURA-HAZE "darkness leaving his body". A layer with no stated job is cut. Forge settings and native properties are recorded separately.
- **Check:** QA-VFX-04, QA-VFX-05

### L08a-0160 · FX-BLADE, QA-VFX-07
- **Path:** `03 VFX\Non-mesh Production\Visual Studies\01 Three beam treatments and their competing shapes.md`
- **Gist:** Three beam showcases differ in width, edge and terminal mass, not only colour; contact groups follow the real outcome.
- **Verdict:** APPLIED
- **Applies to:** C4; FX-BLADE; FX-BOLT; QA-VFX-07; QA-CAM-11
- **How:** Viewed frames `References/Frames/3mBxqOO8C3c/overview.jpg` (0–24 s): the thin straight pink beam with a pale core and a soft glow reads as directed light; the deep-red ragged strand reads as dark clumps that drip on the dark floor. The blade copies the first (narrow core, controlled glow, crisp ends); no dark ragged red layer goes near a body (gore reading). The pink core is near-white, so ours stays pale red.
- **Check:** QA-VFX-07, QA-CAM-11

### L08a-0161 · FX-IGNITE, QA-VFX-06
- **Path:** `03 VFX\Non-mesh Production\Visual Studies\03 Vxse phase changes revealed by targeted samples.md`
- **Gist:** Targeted 0.1 s samples caught a small held charge giving scale to a wide release; near-white frames are failure probes.
- **Verdict:** APPLIED
- **Applies to:** C4; FX-IGNITE; FX-STROKE; QA-VFX-06; QA-CAM-11
- **How:** The emitter flare (0.12 s, 0.9 studs) is the small charge that gives the blade its scale; C8 samples the ignition at 0.1 s spacing (4.30, 4.40, 4.50) for QA-CAM-11 and treats any near-white frame at 4.30 or 19.30 as a zebra failure (QA-VFX-06).
- **Check:** QA-CAM-11, QA-VFX-06

### L08a-0162 · —
- **Path:** `03 VFX\Non-mesh Production\Visual Studies\04 Trail and Beam construction visible in the editor.md`
- **Gist:** Tutorial frames confirm native Trail and Beam construction; plain-surface tests before texture.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE; the Beam construction rules are carried by L08a-0128; Trails are forbidden here.
- **Check:** —

### L08a-0163 · FX-CATCH, FX-PUSH
- **Path:** `03 VFX\Non-mesh Production\Visual Studies\05 Particle shape tests as controlled comparisons.md`
- **Gist:** Birth distribution and velocity are different controls; reduced rates can turn a ring into a dotted bracelet.
- **Verdict:** APPLIED
- **Applies to:** C4; FX-CATCH; FX-PUSH; QA-VFX-04
- **How:** The K-01 ring and the push ripples are built from a few ring-shaped particles (or curved beams), not a circumference of many dots, so the low tier's halved rates keep a continuous ring. C4 states birth shape and velocity separately for each.
- **Check:** QA-VFX-04

### L08a-0164 · —
- **Path:** `03 VFX\Non-mesh Production\Visual Studies\INDEX.md`
- **Gist:** Index of five first-pass visual studies.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; index page.
- **Check:** —

## Research \ Plugin Ecosystem and Game Studies 2026-10-17

### L08a-0165 · —
- **Path:** `90 Research Archive\Campaigns\Plugin Ecosystem and Game Studies 2026-10-17\Articles websites and source provenance.md`
- **Gist:** Source-handling method separating observation, author claim and proposal.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; provenance method, already the receipt rule in the chapter plan.
- **Check:** —

### L08a-0166 · C2
- **Path:** `90 Research Archive\Campaigns\Plugin Ecosystem and Game Studies 2026-10-17\Eclipse beginner tutorial visual study.md`
- **Gist:** Sampled Eclipse walkthrough: rig inclusion, FPS, IK/FK, easing, export; an editable project and an export are different deliverables.
- **Verdict:** REFERENCE
- **Applies to:** C2; C8
- **How:** Eclipse is the review tool for the composed motion (brief §1.2-10); the composer data in `VaderData324` stays the deliverable, and any Eclipse review notes its FPS (60) and is not an exported Animation asset.
- **Check:** QA-CON-05

### L08a-0167 · —
- **Path:** `90 Research Archive\Campaigns\Plugin Ecosystem and Game Studies 2026-10-17\Eclipse community troubleshooting.md`
- **Gist:** Community reports of loop pauses, mirror problems and camera jumps in Eclipse.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; tool troubleshooting; no Eclipse export is used.
- **Check:** —

### L08a-0168 · —
- **Path:** `90 Research Archive\Campaigns\Plugin Ecosystem and Game Studies 2026-10-17\Forge community integration troubleshooting.md`
- **Gist:** A Forge runtime emit problem and a diagnostic sequence.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; the cut does not call the Forge runtime.
- **Check:** —

### L08a-0169 · S08, B5
- **Path:** `90 Research Archive\Campaigns\Plugin Ecosystem and Game Studies 2026-10-17\GitHub releases and unmerged features.md`
- **Gist:** Release-note snapshot for Eclipse Video and Forge; Pause/Resume is an unmerged proposal; slow motion needs a stated behaviour for every separate clock.
- **Verdict:** APPLIED
- **Applies to:** S08; B5; C4; C5; C7; QA-FPS-02; QA-ANI-19
- **How:** For 12.85–13.90 each clock is stated: bodies and bolts on τ; particle `TimeScale` = r(t); Beam `TextureSpeed` and the blade flicker scaled by r(t) (flicker slows in the slow window, no buzzing at full speed); camera orbit, shake, audio, strobes on real t. Proposal for C4: list TextureSpeed and flicker in the rate-mapped set. No Forge Pause is assumed.
- **Check:** QA-FPS-02, QA-ANI-19

### L08a-0170 · FX-STROKE
- **Path:** `90 Research Archive\Campaigns\Plugin Ecosystem and Game Studies 2026-10-17\Heroes Battlegrounds kick and effect decay.md`
- **Gist:** Battlegrounds samples: a short dominant peak, a near-whiteout that hides the pose, then substantial clearing; the core should end before the residue.
- **Verdict:** REFERENCE
- **Applies to:** C4; FX-STROKE; QA-VFX-06
- **How:** At 19.30 the warm flash and blade flare core end within the 4-frame hold plus a few frames, before the embers and smoke finish; the opponent's struck pose is never hidden by a whiteout (transparency ≥ 0.75, QA-VFX-02).
- **Check:** QA-VFX-02, QA-VFX-06

### L08a-0171 · —
- **Path:** `90 Research Archive\Campaigns\Plugin Ecosystem and Game Studies 2026-10-17\INDEX.md`
- **Gist:** Index of thirteen plugin-ecosystem studies.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; index page.
- **Check:** —

### L08a-0172 · C8
- **Path:** `90 Research Archive\Campaigns\Plugin Ecosystem and Game Studies 2026-10-17\Non-mesh depth and readability lab.md`
- **Gist:** Six unrun experiments: depth from a second camera at right angles, cue timing ledger, readability by reviewers, budget, identity, lifecycle.
- **Verdict:** REFERENCE
- **Applies to:** C8; FX-BOLT; FX-BLADE; QA-VIS
- **How:** C8 adds a top-down or side probe camera for the bolts and the blade: a bolt that looks right from S04 may pass beside the blade in depth. Reviewers name origin, direction and end of each bolt from the stills.
- **Check:** QA-VIS

### L08a-0173 · C8, brief 9.9
- **Path:** `90 Research Archive\Campaigns\Plugin Ecosystem and Game Studies 2026-10-17\Reference driven Eclipse and Forge prompt.md`
- **Gist:** Reusable production instruction: block with effects off and a fixed camera, minimal readable effect first, then cinematography; no assumed tool APIs.
- **Verdict:** REFERENCE
- **Applies to:** C7; C8; brief 9.9
- **How:** Matches the brief's build order (camera-only pass with mannequins, bodies with effects off, then VFX). Its refusal to assume an Eclipse automation API backs the decision to keep motion as composer data.
- **Check:** QA-VIS

### L08a-0174 · —
- **Path:** `90 Research Archive\Campaigns\Plugin Ecosystem and Game Studies 2026-10-17\TikTok creator tests and showcase leads.md`
- **Gist:** Browser snapshots of Eclipse and Forge TikTok tests; downloads failed.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; leads without inspectable media.
- **Check:** —

## Research \ Quality Expansion

### L08a-0175 · —
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\Character index.md`
- **Gist:** Index of the per-hero dossiers with shared evidence limits.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD; index page; the Star Wars dossiers are ledgered individually.
- **Check:** —

### L08a-0176 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Aang.md`
- **Gist:** Aang dossier: airbending flow, glider, Avatar State.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; no staging, saber or Force idea transfers.
- **Check:** —

### L08a-0177 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Ant-Man.md`
- **Gist:** Ant-Man dossier: size-change readability.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; size-change staging; as a target he is a standard-scale double.
- **Check:** —

### L08a-0178 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Aquaman.md`
- **Gist:** Aquaman dossier: trident handling and water summons.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; water kit.
- **Check:** —

### L08a-0179 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Arman Tsarukyan.md`
- **Gist:** Real fighter dossier: grappling and biography limits.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; grappling.
- **Check:** —

### L08a-0180 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Ash Ketchum.md`
- **Gist:** Ash dossier: trainer-partner staging, command gestures.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; the gesture point is carried better by L08a-0091.
- **Check:** —

### L08a-0181 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\A-Train.md`
- **Gist:** A-Train dossier: speed streaks and lane commitments.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; speedster kit.
- **Check:** —

### L08a-0182 · S02, S12
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Atrocitus.md`
- **Gist:** Atrocitus dossier: rage without extreme gore; still forward-facing preparation builds menace; a brief dark silhouette against red reads better than a long overexposed view.
- **Verdict:** REFERENCE
- **Applies to:** C1; C4; S02; S12; QA-VFX-07
- **How:** Supports S02 and S12: a dark silhouette against red (strobe-lit haze, the blade's spill) carries more identity than lighting him fully; he stays still while the environment moves. Its gore boundary matches ours.
- **Check:** QA-VFX-06, QA-VFX-07

### L08a-0183 · S11, K-05
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Bane.md`
- **Gist:** Bane dossier: heavy blows read through support, torso then arm; both bodies in frame before cutting closer; heavy breathing must not drown lines.
- **Verdict:** REFERENCE
- **Applies to:** C1; C2; S11; K-05; AU-BREATH
- **How:** The stroke reads torso-led: the hips and chest drop first (19.18), arms and blade follow; S11 keeps both full bodies in frame (medium-wide). Vader's breath is subordinate: never louder than the ignition or the stroke.
- **Check:** QA-AUD-05

### L08a-0184 · S02, S03, S12
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Batman.md`
- **Gist:** Batman dossier: stillness before movement; cape frames rather than hides; no idle sway during intimidation; a cape can collapse to a line from the reveal angle.
- **Verdict:** REFERENCE
- **Applies to:** C1; C2; S02; S03; S12; V_DARK_STAND
- **How:** V_DARK_STAND carries no sway, only breath; small head and hand changes do the acting. His cape must frame the body in the ignition reveal (S02, near-frontal axis lens): check it does not collapse into a thin line or cover the blade-side hand at 4.30.
- **Check:** QA-CAM-11, QA-ANI-12

### L08a-0185 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Battle Beast.md`
- **Gist:** Battle Beast dossier: forward lean, mane masses, roar as pressure.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; a different sibling cut's hero.
- **Check:** —

### L08a-0186 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Beast Boy.md`
- **Gist:** Beast Boy dossier: animal transformations.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; transformations.
- **Check:** —

### L08a-0187 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Ben 10.md`
- **Gist:** Ben 10 dossier: Omnitrix transformation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; transformations.
- **Check:** —

### L08a-0188 · K-01, K-03, B5
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Black Adam.md`
- **Gist:** Black Adam dossier: a hover should read as intentional suspension, upright and organised, with subtle leg changes, not a rigid standing pose lifted into the air.
- **Verdict:** REFERENCE
- **Applies to:** C3; K-01; K-03; TG_CAUGHT; TR_PINNED
- **How:** The inverse case: the opponent at KC and T3 on the ceiling are suspended against their will, so TG_CAUGHT keeps the leap's shape with a back-arched strain and slow leg changes, and TR_PINNED spreads arms against the ceiling; neither may be a standing pose moved upward.
- **Check:** QA-ANI-19, QA-VIS

### L08a-0189 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Black Panther.md`
- **Gist:** Black Panther dossier: kinetic absorption, agile claws, royal poise.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; the pounce lesson is carried by L08a-0101.
- **Check:** —

### L08a-0190 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Blue Beetle.md`
- **Gist:** Blue Beetle dossier: scarab weapons and blade rush.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; armour weapons.
- **Check:** —

### L08a-0191 · T1–T5, FX-MUZZLE, C3
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Boba Fett.md`
- **Gist:** Boba Fett dossier: weapon placement first; supporting hand on the rifle, stock to shoulder, muzzle agreeing with the shot; exhaust attached to real outlets; test with effects removed.
- **Verdict:** APPLIED
- **Applies to:** C3; C4; T1–T5; FX-MUZZLE; FX-BOLT; QA-ANI-13
- **How:** The defenders' rule: both hands on the blaster, the muzzle witness on the barrel's end and its aim line along the bolt's first segment; FX-MUZZLE fires from that witness, never from a hand. With effects off, TR_AIM_STAND and TR_AIM_KNEEL must still show who is firing where. If Boba is the opponent, his pack never emits.
- **Check:** QA-VIS, QA-ANI-13

### L08a-0192 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Bowser.md`
- **Gist:** Bowser dossier: heavy body, shell and fire; quiet anticipation before a roar.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; the quiet-before-release idea is carried by L08a-0086.
- **Check:** —

### L08a-0193 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Captain America.md`
- **Gist:** Captain America dossier: shield throws and soldier stance.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; prop ownership carried by L08a-0102.
- **Check:** —

### L08a-0194 · K-05, QA-VFX-07
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Carnage.md`
- **Gist:** Carnage dossier: one dominant blade shape, bright edges only where a blade exists, stylised non-graphic contact instead of gore.
- **Verdict:** REFERENCE
- **Applies to:** C4; FX-STROKE; K-05; QA-VFX-07
- **How:** Confirms the K-05 treatment: stylised contact (orange-yellow sparks, flare at the blade, floor sparks), dark negative space around the red blade, never red debris or red mist on the body.
- **Check:** QA-VFX-07

### L08a-0195 · K-05, QA-ANI-12
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Chainsaw Man.md`
- **Gist:** Chainsaw Man dossier: blade silhouette is the cue; blades must not cross the chest; sparks follow blade travel and the contacted surface; gore limits.
- **Verdict:** REFERENCE
- **Applies to:** C2; C4; K-05; QA-ANI-12; QA-VFX-07
- **How:** At K-05 the spark direction follows the blade's travel (down and across) off the contacted surface; the blade stops at ≤ 0.25 penetration and never exits the far side (brief §7.3). Its gore limit is ours.
- **Check:** QA-ANI-12, QA-VFX-07

### L08a-0196 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Cristiano Ronaldo.md`
- **Gist:** Footballer dossier: free-kick stance and celebration.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; sport staging.
- **Check:** —

### L08a-0197 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Cyborg.md`
- **Gist:** Cyborg dossier: sonic cannon and machinery.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; tech kit.
- **Check:** —

### L08a-0198 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Cyclops.md`
- **Gist:** Cyclops dossier: optic blast from the visor through a clear lane.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; beam-from-visor staging; bolt lanes carried by L08a-0137.
- **Check:** —

### L08a-0199 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Daredevil.md`
- **Gist:** Daredevil dossier: radar sense, billy clubs.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; no transfer.
- **Check:** —

### L08a-0200 · B6, S12, V_CATCH
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Darkseid.md`
- **Gist:** Darkseid dossier: tyrant stillness; no constant tremor or exaggerated breathing that makes him look uncertain; scale from architecture and a modest gesture with a large result.
- **Verdict:** REFERENCE
- **Applies to:** C2; S09; S12; V_CATCH; AU-BREATH
- **How:** Argues against the brief's "tremor of effort ≤ 2°" on Vader's palm at 14.10–14.65: tremor reads uncertain. Proposal for C2: Vader's palm stays steady (≤ 0.5° drift), the strain tremor lives only on the opponent. The breath layer stays ≤ 2° chest rise, never heaving.
- **Check:** QA-ANI-16, QA-ANI-19

### L08a-0201 · FX-BLADE, D1–D5, K-05, M5
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Darth Maul.md`
- **Gist:** Maul dossier: a red blade needs a bounded core and controlled glow; keep blade ends distinct; trails must not fill arcs; sparks where the blade meets the object; block with unlit rods first; sparse voice, hum and contact sounds, no music.
- **Verdict:** APPLIED
- **Applies to:** C2; C4; C5; FX-BLADE; FX-DEFLECT; FX-STROKE; D1–D5; K-05; QA-ANI-12
- **How:** C2 blocks every blade pose with the blade as an unlit rod and checks its whole travel envelope against both bodies and the cape before the glow can hide an intersection. C4 keeps the core bounded and the glow controlled; no arc fill. Contact sparks sit at the blade's meeting point. C5 carries the scene with breath, hum and contact sounds and no borrowed film music; a caption never overlaps the brightest blade moment.
- **Check:** QA-ANI-12, QA-VFX-01, QA-AUD-02

### L08a-0202 · global, M3
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Darth Vader.md`
- **Gist:** Vader dossier (M3): heavy, economical, vertically organised; stable helmet; cape-aware posing; a silhouette that vanishes is not scarier; Force as hand-cause then object-response; dark corridor, breath, blade then body; end composed.
- **Verdict:** APPLIED
- **Applies to:** global; S02; S03; S05–S08; S12; C1; C2; C4; C5; FX-AURA-RIM; QA-CAM-10
- **How:** Its outline is the cut's spine (B1–B2 breath, blade, then body; S07 lateral with a strike and a Force action; S12 composed stance). Concrete rules: raised arms clear the cape attachment (V_PIN, V_CATCH); dark armour keeps enough reflected light to show form (FX-AURA-RIM plus strobe edges, never pure black); every Force reaction ≥ 2 frames after the gesture's peak (QA-ANI-18); no glowing sphere. Proposal for C1: test S03 and S10b also locked-off; keep CAM-PRESSURE only if the moving version is stronger.
- **Check:** QA-CAM-10, QA-ANI-18, QA-VFX-08

### L08a-0203 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Deadpool.md`
- **Gist:** Deadpool dossier: comedy, katanas and guns.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; comic tone is the opposite of this cut.
- **Check:** —

### L08a-0204 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Deathstroke.md`
- **Gist:** Deathstroke dossier: sword arcs with clear recovery, muzzle agreeing with the shot.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; sword and muzzle rules are carried by L08a-0100 and L08a-0191.
- **Check:** —

### L08a-0205 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Dexter Morgan.md`
- **Gist:** Dexter dossier: restrained menace, gaze shifts, violence limits.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; restraint is carried by L08a-0098 and L08a-0184.
- **Check:** —

### L08a-0206 · V_PIN, V_PUSH, S12
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Doctor Doom.md`
- **Gist:** Doctor Doom dossier: the cloak frames a triangular silhouette and needs elbow clearance in gestures; end on a restrained hand closure; the pose must express authority without the cloak.
- **Verdict:** REFERENCE
- **Applies to:** C2; V_PIN; V_PUSH; V_FLICK; S12
- **How:** Vader's cape needs elbow clearance in V_PIN and V_PUSH; C2 compares each Force pose with the cape hidden (the pose must already command). The flick at 14.65 can end in a closed hand, a restrained closure before he lowers the arm.
- **Check:** QA-ANI-12

### L08a-0207 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Doctor Octopus.md`
- **Gist:** Doctor Octopus dossier: four mechanical arms.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; independent limb timing.
- **Check:** —

### L08a-0208 · S06, S07, S09
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Doctor Strange.md`
- **Gist:** Doctor Strange dossier: a gesture establishes an origin and an intentional change (opening, drawing, redirecting, closing); the cloak must not cover the hands.
- **Verdict:** REFERENCE
- **Applies to:** C2; S06; S07; S08; S09; V_PIN; V_PUSH; V_CATCH; V_FLICK
- **How:** Gives each Force gesture one verb: pin = drawing up (palm up, rising), push = opening outward (palm thrust), catch = stopping (palm forward, still), flick = redirecting (turn of the palm). Four different hand shapes stop the Force beats from looking like one recycled pose.
- **Check:** QA-VIS

### L08a-0209 · K-03, K-05, FX-STROKE
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Doomsday.md`
- **Gist:** Doomsday dossier: ground effects only at real contact; few substantial fragments; the largest kept below the face.
- **Verdict:** REFERENCE
- **Applies to:** C4; FX-PIN; FX-STROKE; FX-IMPACT-WALL; K-03; K-05
- **How:** Dust and grit appear only where a body or blade actually meets a surface: ceiling dust at K-03 (10.55), wall dust at K-04, floor sparks at K-05 where the tip meets the floor. Fragments stay below the faces in S11.
- **Check:** QA-VFX-02

### L08a-0210 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Elon Musk.md`
- **Gist:** Real-person parody dossier.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; no transfer.
- **Check:** —

### L08a-0211 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Eren Yeager.md`
- **Gist:** Eren dossier: Titan scale cues; vapour sheets erase reference.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; giant-scale staging.
- **Check:** —

### L08a-0212 · B1, FX-AURA-HAZE
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Gaara.md`
- **Gist:** Gaara dossier: stillness stays alive through breath, balance and gaze; a loose particle cloud alone can make a figure look suspended for no reason.
- **Verdict:** REFERENCE
- **Applies to:** C2; C4; V_DARK_STAND; FX-AURA-HAZE
- **How:** The ground mist at his feet must not lift his silhouette off the floor: densest at the soles, the planted feet visible at every strobe peak, the haze rising behind and beside him, not under him. His still stand lives through breath and gaze only.
- **Check:** QA-ANI-07, QA-VFX-08

### L08a-0213 · D1–D5, B5
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Garou.md`
- **Gist:** Garou dossier: receive, redirect, exit as distinct phases; test at normal speed before slow motion; audio separates a light deflection scrape from a heavy impact.
- **Verdict:** REFERENCE
- **Applies to:** C2; C5; D1–D5; K-05; S08
- **How:** Each deflection is receive (blade meets bolt), crisp redirect, and exit, never one smooth curve. C5 gives deflections a light scrape/zap and keeps the heavy layered impact for K-05 only. The catch is reviewed at full speed (rate 1 override) before the slow-motion version.
- **Check:** QA-AUD-04, QA-ANI-19

### L08a-0214 · S11, FX-BLADE, AU-BREATH
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\General Grievous.md`
- **Gist:** Grievous dossier: bright cores with restrained halos (bloom fuses blades into a white fan); inspect with trails off; breath close and dry; recognisable by sound before the sabers ignite; stop the camera before the strike.
- **Verdict:** APPLIED
- **Applies to:** C1; C4; C5; S01; S02; S11; FX-BLADE; AU-BREATH; QA-VFX-06
- **How:** Blade core pale red with a restrained halo; bloom threshold ≥ 1.25 so it never whitens. AU-BREATH starts at 2.80, 1.5 s before the ignition, so he is known by sound before light. Proposal for C1: S11's lens holds still from 19.18 to the hit (punch and shake start at 19.30), so the stroke's direction reads.
- **Check:** QA-VFX-06, QA-CAM-02

### L08a-0215 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\George Washington.md`
- **Gist:** Historical-figure dossier.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; no transfer.
- **Check:** —

### L08a-0216 · S03, S12
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Ghost Rider.md`
- **Gist:** Ghost Rider dossier: oppressive stillness; a stable skull silhouette amid irregular flame tongues.
- **Verdict:** REFERENCE
- **Applies to:** C4; S03; S12; FX-AURA-HAZE
- **How:** The helmet is the stable shape inside irregular moving haze; the haze moves and the mask does not. S03's close-up is judged on that contrast.
- **Check:** QA-VFX-08

### L08a-0217 · S12
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Godzilla.md`
- **Gist:** Godzilla dossier: wide views judge scale; aftermath steam passes behind the neck instead of burying the face.
- **Verdict:** REFERENCE
- **Applies to:** C4; S11; S12; FX-STROKE; FX-FINAL
- **How:** After 19.30 the stroke's smoke and the final haze pass behind or beside his mask and the fallen opponent, never across them for long; S12's wide lens keeps both readable.
- **Check:** QA-VIS

### L08a-0218 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Goku.md`
- **Gist:** Goku dossier: ki charge, beam, auras.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; bright aura language is the opposite of Vader's dark aura.
- **Check:** —

### L08a-0219 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Gordon Ramsay.md`
- **Gist:** Real chef parody dossier.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; no transfer.
- **Check:** —

### L08a-0220 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Green Arrow.md`
- **Gist:** Green Arrow dossier: archery draw and release timing.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; archery.
- **Check:** —

### L08a-0221 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Green Lantern.md`
- **Gist:** Green Lantern dossier: constructs and flight aura.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; mesh-construct exception not relevant.
- **Check:** —

### L08a-0222 · FX-AURA-HAZE, S03
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Hades.md`
- **Gist:** Hades dossier: authority through economy (a measured turn, lowered chin, one placed hand); inner darkness distinct from ordinary shadow through edge treatment and a restrained inward drift.
- **Verdict:** REFERENCE
- **Applies to:** C2; C4; S03; S12; FX-AURA-HAZE
- **How:** AURA_SHADOW must read as a substance, not as underexposure: a soft edge that catches the strobe and a slow drift. S12's head lowers to the opponent then rises toward the lens (21.40): one measured move.
- **Check:** QA-VFX-08

### L08a-0223 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Harley Quinn.md`
- **Gist:** Harley dossier: mallet slapstick.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; comic tone.
- **Check:** —

### L08a-0224 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Harry Potter.md`
- **Gist:** Harry Potter dossier: wand duels and spell colours.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; spell projectiles.
- **Check:** —

### L08a-0225 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Homelander.md`
- **Gist:** Homelander dossier: hover vs braking, cape control, dismissive stillness.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; suspension is carried by L08a-0188.
- **Check:** —

### L08a-0226 · K-06, FX-PUSH
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Hulk.md`
- **Gist:** Hulk dossier: weight through support not slow playback; an effect must not fire before the hands meet; landings are contact, compression, recovery.
- **Verdict:** REFERENCE
- **Applies to:** C3; C4; FX-PUSH; K-04; K-06
- **How:** FX-PUSH's first ripple leaves the palm at full extension (11.80), not during the wind (11.55). The opponent's landing at TL (15.00) has contact, a compressed slide, and a settle by 15.35; T4/T5 at the walls the same.
- **Check:** QA-ANI-18, QA-ANI-06

### L08a-0227 · S11, V_STROKE_END
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Ichigo Kurosaki.md`
- **Gist:** Ichigo dossier: the sword as an extension of intent: a clear line from planted feet through hips and shoulders into the blade.
- **Verdict:** REFERENCE
- **Applies to:** C2; S11; V_WINDUP; V_STROKE_END
- **How:** V_STROKE_END keeps one line from the planted front foot through the hips and shoulders into the blade's diagonal; S11's lens sits where that line is visible (−x side, medium-wide).
- **Check:** QA-VIS

### L08a-0228 · K-05, TG_STRUCK
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Invincible.md`
- **Gist:** Invincible dossier: flight states differ; attacker compresses at contact; reaction starts from the struck region; breath before the biggest contact.
- **Verdict:** REFERENCE
- **Applies to:** C3; C5; K-05; TG_STRUCK; TG_COLLAPSED
- **How:** TG_STRUCK starts at the chest and guard (where the blade lands), the collapse spreading outward to knees and head; Vader sinks into V_STROKE_END at contact. C5's last inhale before the stroke sits before the 19.18 hush.
- **Check:** QA-ANI-18

### L08a-0229 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Iron Man.md`
- **Gist:** Iron Man dossier: repulsor flight and unibeam.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; thruster kit.
- **Check:** —

### L08a-0230 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Isagi Yoichi.md`
- **Gist:** Isagi dossier: spatial awareness, shot timing.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; sport staging.
- **Check:** —

### L08a-0231 · V_DARK_STAND, S06
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Itachi Uchiha.md`
- **Gist:** Itachi dossier: restraint is not lifelessness; a sleeve may frame a gesture but must not hide the action that explains the effect.
- **Verdict:** REFERENCE
- **Applies to:** C2; C1; S06; S07; V_PIN; V_PUSH
- **How:** In S06 (behind his left shoulder) and S07 the cape and shoulder may frame the left hand but the raise at 10.30 and the thrust at 11.80 stay visible from the lens; if the cape hides them, the lens moves, not the cape.
- **Check:** QA-CAM-05

### L08a-0232 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\John Constantine.md`
- **Gist:** Constantine dossier: occult sigils and noir voice.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; no transfer.
- **Check:** —

### L08a-0233 · S08, B5
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\John Wick.md`
- **Gist:** John Wick dossier: slowed time as a selective layer with a contract; a few suspended particles, restrained environment motion, no repeated flashes, a stable shot; subtitles only for spoken words.
- **Verdict:** REFERENCE
- **Applies to:** C1; C4; S08; B5; QA-ANI-19
- **How:** S08's slow window (12.85–13.90): only a few dust motes and haze wisps hang in the air (TimeScale 0.2), strobes keep their real-time rhythm for contrast, no flash until the dark pulse at 14.05. The orbit stays smooth so the leap's progress reads.
- **Check:** QA-ANI-19, QA-VFX-02

### L08a-0234 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Johnny Lawrence.md`
- **Gist:** Johnny Lawrence dossier: karate kata.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; no transfer.
- **Check:** —

### L08a-0235 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Joker.md`
- **Gist:** Joker dossier: theatrical chaos and gas.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; comic menace.
- **Check:** —

### L08a-0236 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Kakashi.md`
- **Gist:** Kakashi dossier: Lightning Blade and jutsu.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; ninja kit.
- **Check:** —

### L08a-0237 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Knuckles.md`
- **Gist:** Knuckles dossier: glide and punches.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; no transfer.
- **Check:** —

### L08a-0238 · K-01, S08, S09
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Kratos.md`
- **Gist:** Kratos dossier: power as control of mass; hits must track the opponent's height; a wide view plus one closer insert; heavy weapons rotate about a consistent centre.
- **Verdict:** REFERENCE
- **Applies to:** C3; C1; K-01; S08; S09
- **How:** KC's height scales with the opponent (C3 §6), and Vader's palm height follows it. S08 (wider orbit) plus S09 (closer insert) is the wide-plus-insert pattern. The hilt rotates about the grip, not its midpoint.
- **Check:** QA-ANI-10

### L08a-0239 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Kunigami.md`
- **Gist:** Kunigami dossier: football shot contact.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO; sport staging.
- **Check:** —

### L08a-0240 · K-01, B5
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\LeBron James.md`
- **Gist:** Real-athlete dossier: a chase-down block where jump arc and arm reach must agree; never stretch the arm toward a target the root failed to reach.
- **Verdict:** REFERENCE
- **Applies to:** C3; K-01; TG_LEAP_STRIKE; QA-ANI-10
- **How:** At every scale the leap's arc must carry the root to KC; the strike arm never stretches to make the pose look closer. K-01's distances (fist ≥ 1.0 from the blade, ≥ 2.0 from the palm) are met by the root solve, not by arm keys.
- **Check:** QA-ANI-10

## Open questions for the lead

1. **Anakin skin blade colour.** The public Anakin Skywalker skin tints the kit blade blue (`SkinVFXColor`, L08a-0020, L08a-0030). C4 (open question 6) defaults to honouring the tint; C7 (Q4) defaults to always red. Brief §1.2-5 says the blade is red. *Default:* always red (brief lock); the double keeps the Anakin robes; C8 adds an Anakin-skinned cast to Session A.
2. **Trooper source vs story.** Brief §2 lists `WardrobeTemplates089.Stormtrooper` as a source for T1–T5, but §7.5 makes them rebels in a dark palette and Stormtroopers are Vader's side (L08a-0033). *Default:* generic R6 rigs dressed dark; the Stormtrooper template lends rig structure or a blaster part only, never white armour.
3. **Vader's palm tremor.** Brief §7.1 allows a "tremor of effort ≤ 2°" on Vader at 14.10–15.60; the Vader and Darkseid dossiers and v264's fluidity pass (tremors removed as twitch) argue against it (L08a-0200, L08a-0202, L08a-0046). *Default:* Vader's palm steady (≤ 0.5° slow drift); the strain tremor lives only on the opponent, as a low-frequency curve.
4. **Concurrent editors of shared scripts.** Besides Battle Beast 324, Flash 324 already changed `Cutscenes324` and `AssetStreaming310.Data322`, and the 324x Vader kit added `VaderFX324x`/`VaderMotion324x` (L08a-0030, L08a-0046). *Default:* QA-CON-05's protected list and before/after baseline include Flash 324 and 324x; all lookups use exact names.
5. **Bloom threshold.** House values (Portals 322) are Bloom threshold ≥ 1.35 and LightEmission ≤ 0.75; C4 uses 1.30 with a LightEmission 1 blade core (L08a-0019). *Default:* keep C4's single exception only if G1 stills pass QA-VFX-06; otherwise threshold 1.35.
6. **Smallest opponent.** Yoda (staff-only) may sit below the 0.8 scale floor of QA-ANI-10 (L08a-0038). *Default:* report, not solve, as 323 does above 2.0.
7. **Weapon-holder witness at K-01.** Grievous, Maul and Luke keep costume blades; the brief's K-01 tolerance names only the fist (L08a-0037). *Default:* extend to the leading weapon tip and all costume blades.
8. **Voice.** The installed Kill line is 7.97 s and cannot fit between the final breaths (L08a-0012). *Default:* support C5's no-voice decision with the gated Ability2 line at 15.20.
9. **Notes outside this batch.** The task named `01 Cutscenes/SMASH Production/Ultimates and cutscenes system.md` and `02 R6 Animation/SMASH Production/Animations 323.md` (SaberTrailPolicy133) as high value; both sit in B01, not B08a, so they are not ledgered here. *Default:* B01's ledger carries them.
