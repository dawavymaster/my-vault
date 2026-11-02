---
title: "Darth Vader Ultimate 324 — 04 Reconciliation"
tags: [darth-vader, ultimate, cutscene, reconciliation, update-324]
date: 2026-10-24
status: reconciliation
implementation: false
---

# 04 Reconciliation

Related: [00 Master brief](00%20Master%20brief.md) · [01 Chapter plan](01%20Chapter%20plan.md) §2 · [02 Note ledger plan](02%20Note%20ledger%20plan.md) §5 · [04a Ledger adoptions](04a%20Ledger%20adoptions.md) · [05 Build sheet](05%20Build%20sheet.md) · [Application matrix](ledgers/00%20Application%20matrix.md) · [Open questions](ledgers/01%20Open%20questions.md) · [Rules](../../../99%20Vault%20Administration/Rules/INDEX.md) · [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) · precedent [Spider-Man 323 reconciliation](../Spider-Man%20Ultimate%20323/04%20Reconciliation.md)

This is the reconciliation pass of plan 01 §2 and plan 02 §5, run after all eight chapters and all ten ledgers were written. It covers:

- every cross-chapter conflict and every chapter-versus-brief deviation, each with **one** resolved value, the reason and the text it overrides (R-ids, §2);
- the hand-off (`⟂Cn`) replacements (§3);
- every chapter's "Conflicts and open questions" item (§4) and every ledger's "Open questions for the lead" item (§5, in full in [ledgers/01 Open questions](ledgers/01%20Open%20questions.md));
- the consistency check across chapters (§6);
- the ledger proposals (§7, in full in [04a](04a%20Ledger%20adoptions.md));
- the brief amendments (§8), the items for the owner (§9) and the numeric re-solve log (§10).

The chapters, the ledgers and the brief are **not edited**. This file and [05 Build sheet](05%20Build%20sheet.md) override them where they say so, and Phase C builds from 05.

**Order of authority used for every row** (brief §11, applied in this order):

1. Owner rules: `99 Vault Administration/Rules/INDEX.md` and the dated lines of `99 Vault Administration/Rules/Owner preferences.md` (newer lines win).
2. **The lead's binding decisions for this pass (2026-10-24).** Each one is an R-id below, marked *Lead*.
3. The locked brief values (L), as amended in §8.
4. Live code facts, read offline from the 2026-10-22 recovery save and the staged 323 sources.
5. The most physically verified number: a value re-solved here (§10) beats a chapter's solved value, which beats a nominal one.
6. Within that, the chapter that owns the value (plan 01 §1): C1 framing and cuts, C2 Vader's body and blade, C3 the opponent, troopers, bolts and contacts, C4 effects and light, C5 audio, C6 references, C7 data shapes and code, C8 thresholds.
7. **For anything not decided above, the chapter writer's default stands unless a CONSTRAINT ledger entry contradicts it.** The CONSTRAINT entries were scanned for contradictions with chapter defaults; the ones that change a default are named in the rows (L09-0024, L08a-0019, L08b-0223, L01-0168, L03-0188, L0506-0029).

**Status.** Offline only. No Studio call, no web, no upload. Numeric conflicts were re-solved with **copies** of the chapter writers' scratch scripts in `%LOCALAPPDATA%\Temp\claude\vader324\rec\` (Python `-I`): `rec\c2\gen.py` (C2's generator with the reconciled edits), `k05solve.py`, `guard324.py`, `ignite324.py`, `palm324.py`, `bolts324.py`, `check.py`, `check2.py`; `rec\c3\leap324.py`, `k05rec.py`, `ceil324.py`; `rec\c1\clash324c.py`, `s06.py`; `rec\gapcheck.py`, `matrix.py`, `lparse.py`. No chapter file was edited.

## 1. The lead's decisions applied in this pass

| # | Lead decision (2026-10-24) | R-id |
|---|---|---|
| LD-1 | Kill switch `Vader324 = false`; `VaderDirector324.new` delegates to `VaderDirector264.new(payload)` when the profile Duration ≠ 25.0; also require DamageAt 19.30 | R-02 |
| LD-2 | Keep Vader's costume cape (clear the 310 registration for our caster double, hide only the costume saber); G1 records whether `CapePhysics089` drives it, else C2's `capeFallback` | R-18 |
| LD-3 | Blade always red (255, 40, 34) regardless of skin; the Anakin skin is a NEXT note for the owner | R-14 |
| LD-4 | Adopt C2's Wrist channel and fractional layer masks | R-16, R-17 |
| LD-5 | Hilt `DV264_Hilt` with C2's grip; blade 3.0·sV; G1 confirms the emitter end | R-15 |
| LD-6 | K-05 = the blade's outer end on the raised guard fist, tip penetration ≤ 0.25, never exits; chest = flash and reaction anchor; C3's opponent geometry wins; Vader's VS z re-solved inside [25.2, 26.9] keeping C2's step plan | R-19, R-30, R-31 |
| LD-7 | The Force catch reads "stopped dead in mid-air": vertical velocity ≥ −2 studs/s at 14.05, feet ≥ 1.0 at s 1.0; re-solve the leap at 0.8–2.0 under the 13.50 crossbeams | R-32, R-33 |
| LD-8 | Brief amendment: cut S09 moves 14.10 → 14.40; S08 holds the clash 14.05–14.40 with a very slow push | R-45, R-46 |
| LD-9 | Catch ring tilted ≥ 30° toward the S08 lens (spatial); push ripples as volume-like puffs or lens-facing sprites that read from S07 | R-47, R-64 |
| LD-10 | Vader's palm steady at the catch (≤ 0.5°); the strain tremor is the opponent's only | R-25 |
| LD-11 | Off-grid times 19.1833 / 19.3667; throw launch 2 frames after the 14.65 flick; impulse whitelist extended | R-05, R-06, R-25 |
| LD-12 | K-03 at the crossbeam underside y 13.50; T3, T4, T5 per C3 | R-35, R-36, R-37 |
| LD-13 | Troopers from Parts on standard R6 Motor6Ds, no Humanoid, no scripts, dark rebel palette, Ghost and non-colliding; one stir each (≤ 5°) in 20.6–23.0, never on the 23.60 strobe frame | R-38, R-39 |
| LD-14 | Light: C4's budget; never read or write `Lighting.Technology` (read `LightingStyle`); `Camera.Focus` = the shot's aim point; sun below the horizon (assert) | R-53, R-56, R-58, R-59 |
| LD-15 | Particles: haze LightEmission 0 and LightInfluence ≈ 1; Beam CurveSize 0, TextureSpeed 0 with offsets from τ; essential textures preloaded and checked; TimeScale = rate, 0.05 in holds | R-60, R-61, R-62, R-63 |
| LD-16 | Photosensitivity probe; on failure drop the strobe stutter first, then the flicker amplitude | R-65 |
| LD-17 | CameraShake off / ReducedMotion: shake, drift and the breath dolly off; push-ins and FOV narrowing stay | R-52 |
| LD-18 | Audio: C5's breath grid (final exhale 20.80, inhale 22.40); no VO; the four `rbxasset` keys are bank keys; the regulator click is not deletable | R-76, R-77, R-78, R-79 |
| LD-19 | Slow motion stays 12.85–13.90; hit-stops 3 and 4 frames stay | R-04 |
| LD-20 | Share `CameraLease324` with Battle Beast; names stay `Vader…324`; exact-name lookups; `*324x` modules protected | R-08, R-09 |
| LD-21 | Hide the gameplay voice-caption lane; disable costume Trails and emitters on both doubles; no scripts in trooper rigs or asset folders | R-71, R-89 |
| LD-22 | Scales above 2.0 reported, not gated; 2.3 uses a flattened leap; 2.65 plays with the report | R-07 |

## 2. Resolved conflicts

**Columns.** *Resolved value* is binding on Phase C. *Basis* gives the authority step and the evidence. *Overrides* names the text that loses. 100 R-ids follow.

### 2.1 Governing rules and the contract

| R | Conflict | Resolved value | Basis | Overrides |
|---|---|---|---|---|
| R-01 | **How undecided items are settled.** | The chapter writer's default stands unless a CONSTRAINT ledger entry contradicts it. Where one does, the row says which entry and why it wins or loses. | Lead instruction; brief §11.4 (a chapter beats a ledger unless reconciliation adopts the ledger). | — |
| R-02 | **Kill switch and the fall-through** (C7 Q1/F1, C8 OQ1, brief §9.7). `UltimateClient101` keeps the first module that requires and calls `new()` once; a nil plays nothing. | *Lead.* The `-- 324y` block in `UltimateConfig101` runs only when `script:GetAttribute("Vader324") ~= false`. `VaderDirector324.new(payload)` reads `Config.ForHero("DarthVader")` first, for every client, and returns `Fallback264(payload, nil)` (= `require(VaderDirector264).new(payload)`, unmapped) whenever **`profile.Duration ~= 25.0` or `math.abs(profile.DamageAt - 19.3) > 0.001`** (reason `fallback_264`, or `profile_mismatch` when only DamageAt disagrees). It never returns nil. The switch reaches servers started after it is set; QA-LIF-07 also flips it while a scene plays (that scene completes or restores cleanly). The owner report says so in plain words. | Lead; live code fact F1; 323's `Fallback319` pattern. L07b-0058 and L07b-0062 adopted. | Brief §9.7 ("return nil immediately"); L01 OQ7's "config re-reads it per cast" alternative. |
| R-03 | **Length** 25.00 s against the owner's 2026-10-16 queue line "~40 s each unless told otherwise". | **25.00 s**, DamageAt = ImpactAt = 19.30. The owner report states the choice and the reason. | The 2026-10-19 owner line ("do not replace careful direction with longer duration") is newer; brief §3.4. CONSTRAINT L08b-0223 (A-078 40 s) is overridden by the same newer rule. | The 2026-10-16 queue line for this ultimate; L02 OQ1. |
| R-04 | **Slow motion and hit-stops** against the compliance checklist (TIMING-03 ≤ 2 frames, TIMING-04 ≤ 1.0 s; L01-0168, L08b-0223 A-082). | *Lead.* Slow motion stays **12.85–13.90** (1.05 s, 0.70 s at full slow); hit-stops stay **3 frames at 14.05 and 4 frames at 19.30**. The checklist rows are reported as "overridden by the brief", never failed. | Lead; brief §8.2 (L); the climax stroke is never slowed (O-10). | Checklist TIMING-03/-04 as gates; C4 conflict 5's checklist reading. |
| R-05 | **Off-grid locked times** (C7 F12/Q3, C8 OQ2). | *Lead.* `strokeStart` **19.1833** (frame 1151, a seven-frame stroke to 1158) and `oppCollapse` **19.3667** (frame 1162, the first frame after the hold) in every chapter, probe and cue. The hush window is [19.1833, 19.30). | Lead; plan rule 3 (60 fps grid). | Brief §8.3 "19.18" and "19.37". |
| R-06 | **Impulse boundaries outside hit-stops** (C3 conflict 8, C3 §5.5). | *Lead.* `impulse = true` keeps 0.05-stud position continuity and exempts velocity continuity. Allowed only at: the opponent 13.35 (inside hold K-01), **836/60 (Force throw launch)**, 14.25 (floor), 18.55 (inside hold K-05); T3 10.55 (ceiling), 771/60 (floor); T4 712/60 (Force push), 12.05 (wall); T5 11.90 (Force push), 12.10 (wall); Vader none. Any other use is a validator error. QA-ANI-04's exemption windows list the same instants. | Lead; 323 R-29 extended as Battle Beast 324 OQ2 asked. | 323 R-29's "only at hit-stop contacts" list. |
| R-07 | **Scales above 2.0** (C3 conflict 9, §6.5; L08a OQ6). | *Lead.* 0.8, 1.0, 1.3, 1.6, 2.0 gate; 2.3 and 2.65 are **reported, not gated**. 2.3 plays with the flat leap of R-32 (catch top 12.88; bulkhead-beam clearance 0.12 in flight, `C3-SCALE-WARN LEAP`). 2.65 plays with `C3-SCALE-FAIL 2.65 HALL` (catch top 14.69 is inside the crossbeams; collapsed head inside the door). No `hallScaleCap`. A target below 0.8 is posed as 0.8 and reported (Yoda). | Lead; brief §9.6. | C3 conflict 9's `hallScaleCap = 2.4` alternative. |
| R-08 | **The lease attribute** (C7 Q10). | *Lead.* Shared `CameraLease324` with Battle Beast 324 (a GUID value; each director sees the other's as foreign, QA-LIF-05). | Lead; C7 default. | `CameraLease324V` rename. |
| R-09 | **Names and lookups** (L08a-0030). | *Lead.* Every instance, attribute and gate is named `Vader…324` (harness `QA324V`, `ActorsShim324V`; gates `VaderQA324`, `VaderQA324FX`, `VaderQA324Diag`). **Exact-name lookups only** (`FindFirstChild(name)` with the full name, never prefix or pattern), because `VaderFX324` is a prefix of the kit's `VaderFX324x`. Teardown patterns are anchored: `^VaderStage324_`, `^VaderActors324_`, `^VaderFX324_`, `^VaderFallback324_`, Lighting children `^Vader.-324$` excluding names ending in `324x`. | Lead; L08a-0030 adopted. | C8 §5.3's `324$` Lighting match. |
| R-10 | **Protected modules and the shared scripts' other rows** (brief §1.3, L08a-0046, C7 §1.1). | *Lead.* Protected (bytes/FNV equal before and after, QA-CON-05): Vader's kit (`ServerScriptService.DarthVader`, `Duel170H_DarthVader`, `BlenderClips177/178.DarthVader`, and **every `*324x` module: `VaderFX324x`, `VaderMotion324x`, `Vader324x…`**), `RosterWardrobe`, `RosterMeshData`, `Anim323`, `LocoPack322`, `LocomotionMotion178`, `CombatTiming324`, `HeroPower323`, every 323 module, every Battle Beast 324 module, every v120/v264 Vader module, `Vader264Data`, `Vader264Assets`, `DarthVader189Assets`, `UltimateService101`, `CinematicActors104`, `CinemaAudio264`, `CinematicMath101`, `CinemaPost132`. The five shared scripts must keep **both the Battle Beast 324 rows and the Flash 324 rows**: QA-CON-05 removes our exact insertions and compares with the `_pre324y` backup. | Lead; L08a-0046 adopted. | C8 §3.1 QA-CON-05 baseline (Battle Beast rows only). |
| R-11 | **Texture allow-list** (C4 OQ4, L01 OQ8). | `VFXTextures181` plus **`VFXTextures165`** (`orb`, `ring_soft`, `ring_sharp`, `wisp`, `smoke_b`: live in the place, already used by Battle Beast 324, no upload) plus the director's vignette 73347925956974. The MVP 314 texture set is not used. If 165 is found missing at step 0, C4's 181-only mapping applies (C4 conflict 4). | Brief rule 3 allows existing ids; C4 default. | Brief §1.2-3's literal list (181 only). |
| R-12 | **Eclipse and VFX Forge** (brief rule 10). | Authoring and review only: poses reviewed in Eclipse on a dressed R6 double in Edit (KeyframeSequences built from the spec, never published, deleted after import; 323's converter `pose = C0rot · Transform · C0rot⁻¹`); presets previewed in Forge in Edit and typed into `VaderFX324.PRESETS`; no Forge module ships. | Brief rule 10; 323 R-02. | — |
| R-13 | **The one damage event and the gameplay shake** (L01-0002, L01 OQ9). | One server damage at 19.30 (`Combat.Hit` at the arena target); K-01 deals nothing. Step 0 reads the live `CityShoulderCamera` and records whether its HeavyImpact shake is ignored while `Cinematic101Active` is set; if not, the director re-writes the camera every frame anyway (lease), so no foreign shake reaches the picture. No edit to the camera script. | Live code F10; L01 default. | — |

### 2.2 Vader: hilt, blade, cape, body

| R | Conflict | Resolved value | Basis | Overrides |
|---|---|---|---|---|
| R-14 | **Skin-tinted blades** (C4 OQ6 honours `SkinVFXColor`; C7 Q4 always red; L08a OQ1: the Anakin skin tints blue). | *Lead.* The cutscene blade, its light, the ignition and retraction motes and the deflect flares are **always red (255, 40, 34)** with the pale-red core (255, 200, 195), whatever the skin. The double keeps the skin's costume. Owner item **NEXT-1** (§9). | Lead; brief §1.2-5. | C4 conflict 6 default. |
| R-15 | **Hilt and blade length** (C2 §4.1: `DV264_Hilt`, 3.0; C4 §2.2: 2.8; C3 nominal 2.8, tip 3.95 from the grip; C7 §6.6: `Vader_SaberHilt`, 4.5; L03 OQ2). | *Lead.* Hilt = a copy of **`Vader264Assets.FX.DV264_Hilt`** (2.4 long; grip at its origin; emitter at hilt −Z **1.15**; left grip +Z 0.95; pommel +Z 1.25). Grip transform C2's: `hilt = RightArm.CFrame · CF(0, −1, 0)·sV · Angles(−45°, 0, 0) · Wrist(τ)`. **Blade length 3.0·sV** from the emitter (tip 4.15·sV from the grip). G1 confirms which end of the copied mesh is the emitter and writes the offsets; if it is the other end, the hilt CFrame gains a 180° turn about X. C7's `blade` block (§6.6) is replaced by C2 §10.3. C4's widths and the S03 halo cap are re-checked at 3.0 (they scale with L). `Fallback324`'s single Beam blade is also 3.0·sV. | Lead; C2 owns the blade (plan 01). | C7 Q9/F6 (`Vader_SaberHilt`), C7 §6.6 (`len = 4.5`, grip block), C4 §2.2/§10-2 (`2.8·sV`), C3 §0 (blade 2.80), C7 §5.7 fallback blade 4.5. |
| R-16 | **Wrist channel** (C2 conflict 1). | *Lead.* Poses may carry `Wrist = {p, y}` (degrees); any keys layer whose mask includes `Right` (or `full`, `upper`, `arms`) blends it with the same weight, ease and slerp as a joint; absent = {0, 0}. `C.Blade(τ)` returns the hilt CFrame with the wrist applied; the director writes the hilt each frame from `C.HiltCF(τ)`. QA-ANI-01 measures the wrist as a seventh channel. | Lead; C2 §4.2. | Brief §9.3-8's `{τ, on, hand}` as the whole blade description. |
| R-17 | **Fractional layer masks** (L0506-0058). | *Lead.* Masks may be `{Root = 0.3, Right = 1}`: each joint's layer weight is multiplied by its mask value (one table lookup in `Lay.apply`). Available to every layer; C2's deflections keep their separate ≤ 5° Root-yaw additive, which may be rewritten as a fractional mask without changing a value. | Lead (cheap: one multiply per joint). | 323's boolean masks only. |
| R-18 | **The cape** (C7 Q2/F2 and Q6; C2 conflict 9, §4.6; L02 OQ3; L07a OQ5). | *Lead.* Keep the costume cape. The director builds the caster double with `Actors.SetCutscene310(nil)` around its one `Actors.new`, restores the registration, then hides only parts matched by `{"saber"}` with the 310 matcher (C7 §5.4). G1 records whether `CapePhysics089` registers and drives the double's `CapeSpring089`. **If it does**, the cape is left to it, QA-FPS-03 excludes the hinge and the harness can force the deterministic fallback for that probe. **If not**, the director applies C2's `capeFallback` (gain 4.5°/stud·s, max 24°, smoothing 0.25 s, kicks at τ 11.80/13.35/18.55, +5° per walk-2 footfall). No keyed cape channel. `CinematicActors104` is not edited. | Lead; C2 §4.6 data. | C7 Q6 "static cape" default; v264's choice to hide the cape. |
| R-19 | **VS, the stroke and the second walk** (C2 conflict 2: VS (−0.26, 0, 25.26); C3 conflict 5: VS 26.74 with the guard witness W at (0.50, 3.204, 31.421); brief VS (0, 0, 26.9) ± 0.6; L04 OQ1). | *Lead: C3's opponent geometry wins; Vader's VS z is re-solved inside [25.2, 26.9] keeping C2's step plan.* C2's contact pose put the blade's outer end at y 1.97 (C2 assumed a guard at y 2.30) against C3's W at y 3.204, so a z shift alone cannot meet W (the gap is 1.24 in height). `V_STROKE_CONTACT` was therefore re-solved (`rec\c2\k05solve.py`): **Root (−1.9, 19.8, 0), Neck (10, −12, 0), Right (43.4, −70.5, −90.4), Left (149.5, 0, 74.9), Wrist (−7.9, −50.6)**. At root (x, 2.80, z) the point 3.95 from the grip (tip − 0.20) sits **(0.588, 0.390, 5.336)** from the root; the blade runs (0.150, −0.170, 0.974), 9.7° from C3's direction (≤ 15°, C3 R5). So **VS = (−0.09, 0, 26.09)** (W − offset). Step plan kept: five walk-2 footfalls 15.30…18.30, gather 18.85, stamp 19.30, recovery 20.47; **L2 = (26.085 − 13.74)/5.6 = 2.204** (C2: 2.057; plants reach within the walk-1 toe-off margin, ≤ 0.22 root drop). Final stance root (−0.09, 3.0, 26.73). Re-check (`rec\c2\check.py`): 0 frames over 30°/frame on all seven channels; the stroke's worst steps unchanged (Left 29.3); blade clearance to his own body ≥ 0.95, helmet 0.525; contact error 0.013; tip 0.19 past the guard plane and 0.11 short of the chest front. | Lead; re-solve §10.1. | C2 §1.3/§5.7/§10.4 `VS (−0.26, 0, 25.26)`, `CONTACT_REL (0.86, 2.00, 4.94)`, u 0.90 contact; C3 §5.3 VS 26.74 and its nominal grip G; brief §4.3 VS (0, 0, 26.9) ± 0.6 (amended, §8 A-02). |
| R-20 | **The guard at the catch** (C1 conflict 5 / §1.9: "a descending diagonal from his right shoulder to the floor between them"; C2 `V_GUARD_HIGH`: upright, 66° up on his right; brief S08 "the blade a red diagonal between them", §7.4 "blade diagonal across his body"). | C1's hanging guard, which is the brief's wording. `V_GUARD_HIGH` = **Right (126.9, 115.6, 9.8), Wrist (48.5, 49.0)** (`rec\c2\guard324.py`): emitter (−0.52, 3.95, 14.88), tip (0.07, 1.68, 16.74), direction (0.197, −0.759, 0.620), 0.8° from C1's (0.2, −0.75, 0.63). Clearances: torso 0.96, helmet 0.62, left arm 0.81, cape 1.96; the blade passes 1.2 below-behind the palm in 3D and 0.048 of picture from it on the S08 lens (≥ 0.04). Transitions unchanged in time (12.55 → 12.95, 13.95 → 14.45 τ): 0 frames over 30°. | Brief S08/§7.4; C1 owns QA-CAM-10's composition; C2's upright guard put the tip out of the clash frame (v −0.03 to −0.57 on every candidate lens, §10.4). | C2 §3.2/§4.4/§5.5 `V_GUARD_HIGH` (100, 0, 0), wrist 15, "upright 66°". |
| R-21 | **The ignition blade against the S02 axis** (L0506-0129, L08b-0106, L05-06 OQ1, L08b OQ6; C4 asks ≥ 25°, C1 nominal ≈ 44°). | **≥ 35°.** C2's `V_IGNITE` measures 27°. Wrist only: `V_IGNITE_PRE` Wrist (−15, −6.7), `V_IGNITE` (−9, −6.7), `V_IGNITE_KICK` (−6, −6.7) (`rec\c2\ignite324.py`): **39.5°** off S02's lens axis; emitter (−2.22, 1.82, 5.13), tip (−3.30, 0.65, 7.67) at V0 z 3.5; clearances ≥ 1.66. The camera pass confirms the blade midpoint in the centre third (QA-CAM-11). | Ledger proposals adopted; C4 §2.2's end-on rule. | C2 `V_IGNITE` wrist (0, 0). |
| R-22 | **The wind-up** (C2 conflict 4; C1 asks the blade tilted ~20° to his right). | C2's: hands in front of the right side of the helmet (y ≈ 4.9), blade up and back **over the right shoulder** (azimuth −120°, helmet clearance 0.53). That is C1's "tilted to his right". | R6 two-hand reach (C2 §4.5). | Brief §7.4 `V_WINDUP` "blade back over his head" (§8 A-19). |
| R-23 | **The low walk blade** (C2 conflict 6). | C2's: B3 low forward-right ready guard (tip 0.30–0.45 above the floor); B6 `V_WALK_LOW2` low at his right, tip forward-out near the floor (= `V_FINAL`). | Cape rule and economy (C2). | Brief §7.4 "tip trailing". |
| R-24 | **One left hand for the pin and the push** (C2 conflict 3), and **the pin hand against C3's T3 at z 10** (R-35). | C2's: the hand leaves the pin at 11.40 for the push; T3 stays pinned by will and drops at 12.20, cued by the release gesture at 12.1333. The pin's `hand` row (Left at `t3.chest`, τ 10.3667–11.45) is **clamped so the arm never passes vertical** (Left X ≤ 170°): with T3's back on the crossbeam at z 10, 1.9 behind his root at VA, the palm points straight up at the ceiling just in front of T3 (≈ 12° short of its chest). | Dossier and cape rule (C2 §1.2, §4.6). | Brief §7.1 "release 12.20" as a hand gesture. |
| R-25 | **Palm steadiness and the flick timing** (lead LD-10/LD-11; L08a OQ3, L08a-0200; C3 conflict 6 / R2; C2 §5.6). | *Lead.* C2's Left noise layer (13.35–13.70 τ, 0.6° at 3 Hz) is **deleted**; measured palm drift over τ 13.35–13.70 with the breath layer: **0.31°, 0.009 studs** (`rec\c2\palm324.py`, ≤ 0.5°). The strain tremor is the opponent's (C3: 1.5° at 6 Hz, ≤ 1°/frame). **The flick peaks at real 14.65 (τ 13.90)**: C2's turn ends τ 13.8667 (was 13.8333), `V_FLICK` at 13.90 (was 13.8667), `V_FLICK_FOLLOW` at 13.9833 (was 13.95). The opponent launches **two frames later, real 14.6833 (τ 836/60 = 13.9333)**. | Lead; cause before response (QA-ANI-18). | Brief §7.1 "holds the palm (tremor of effort ≤ 2°)" (§8 A-15); C2 §5.6 flick peak 14.6167. |
| R-26 | **Vader's breath layer times** (C2 §6 in-starts end 20.60, 22.40). | C5's grid (R-76): in-starts **2.80, 5.60, 8.40, 11.20, 14.00, 16.80, 19.60, 22.40** (τ 2.80 … 13.30, 16.05, 18.7833, 21.5833). The 19.60 inhale lands after the K-05 hold, during the settle. | Lead (C5's grid). | C2 §6 list (20.60). |
| R-27 | **His scale sV** (C2 conflict 10). | Author at 1.0. If G1 measures sV ≠ 1, Phase C reruns `rec\c2\gen.py` with `SV` set (V0, strides, VS) and re-runs `check.py`/`check2.py`; no runtime scaling of Vader's own motion. | C2 default. | — |
| R-28 | **Hand-on-hilt self-contact** (C2 conflict 8). | Declared: `declaredSelfContact = {{"vader", "hilt+fists", 17.82, 19.20}}`; QA-ANI-12 exempts fists and hilt against his own torso in that window (worst 0.23 at 19.267 after R-19). The blade never touches him. | C2 default; the re-solved stroke measured. | — |
| R-29 | **V0 and VA** (C2: V0 3.50, VA 11.90; brief V0 2.0 ± 1.5, VA 11.5 ± 1). | C2's, inside the F windows: V0 (0, 0, 3.50), VA (0, 0, 11.90), VB (0, 0, 13.40). | C2 owns his roots. | C1 §1.9 nominal walk z 2.0 → 11.5. |

### 2.3 The opponent, the troopers, contacts and bolts

| R | Conflict | Resolved value | Basis | Overrides |
|---|---|---|---|---|
| R-30 | **K-05's witness** (C3 conflict 1, C2 conflict 5; C7 §6.8 `bladeMid` → `chest`; brief §7.3 "the blade's mid segment crosses the chest/guard witness"). | *Lead.* The striker is the blade point **3.95·sV from the grip (tip − 0.20, u = 0.9333)**; the receiver is the opponent's **`fist_R` = Right Arm (0, −1, 0)** of the raised guard (`TG_GUARD_LOW`). At s = 1, **W = (0.50, 3.194, 31.425)**. Tolerance: ≤ 0.2 at the contact frame, held through the 4-frame hold; tip penetration into the fist box **≤ 0.25**; the blade never reaches the far side of the arm; ≥ 0.10 from the head and ≥ 0.40 from the torso. The chest witness Torso (0, 0.4, −0.5) anchors the warm-red flash, `LIGHT_STROKE` and the reaction direction. Measured at every scale (`rec\c3\k05rec.py`): tip depth 0.167 / **0.194** / 0.173 / 0.152 / 0.132 (s 0.8 / 1.0 / 1.3 / 1.6 / 2.0), head 0.118 / 0.219 / 0.412 / 0.569 / 0.759, torso 0.504 / 0.602 / 0.841 / 1.097 / 1.435. | Lead; C3 §5.3 (a mid-blade contact exits the back). | Brief §7.3 K-05 wording (§8 A-08); C7 §6.8 K-05 row; C8 QA-ANI-10 K-05 rule; C2 u 0.90. |
| R-31 | **The opponent's geometry** (C3 conflict 5; C2's guard model). | *Lead.* C3's: TL root (0.6, 0.5·s, rest − 1.0), rest (0.6, 0.5·s, z_kneel − 0.625·s), kneel root by the receiver solve (s = 1: **(0.002, 1.80, 32.628)**, bow 2.5°), collapse rest (x_kneel, 0.5·s, z_kneel + 0.975·s) (s = 1: (0.00, 0.50, 33.60)). C2's "guard witness at y ≤ 3.0 for every scale" request is moot: W is fixed by Vader's blade and the bow adapts (C3 §6.3). | Lead; C3 owns the opponent. | C2 §8's illustrative guard model; C2 conflict 7's request. |
| R-32 | **The leap and the Force catch** (lead LD-7; L01 OQ1 "K-01 reads as nearly grounded"; C3 §2.3: caught falling at −16.8 studs/s, feet 0.60 up). | *Lead.* With gCine 60 and the locked 0.60 τ-s flight, a catch at or after the apex needs ≥ 9.6 studs of rise, which the 13.50 crossbeams forbid; the leap is therefore a **declared flat ballistic with its own gravity**, solved at bind. Take-off root (0.40, 3.05·s, **33.50**) at τ 12.75 (z unchanged, inside ± 1). **KC(s = 1) = (0.30, 4.40, 18.60)** (feet 1.25 above the floor; KC y in [3.75, 4.6]). Vertical velocity at the catch **v_c = −1.5 studs/s** (just after the apex): **g_leap = 2(KC_y − y0 − v_c·T)/T²**, v0_y = v_c + g·T. At s = 1: **g 12.5, v0 (−0.17, 6.00, −24.83), apex root y 4.49 at τ 13.23 (real ≈ 13.93)**, highest body part in flight 6.45. Other scales (KC slid along +z to keep the s = 1 palm gap 2.76, then raised so the lowest part is ≥ 1.0): 0.8 KC (0.30, 4.40, 18.503) g 15.9; 1.3 (0.30, 5.098, 18.817) g 11.3; 1.6 (0.30, 6.044, 19.016) g 11.5; **2.0 (0.30, 7.305, 19.245) g 11.7, catch top 11.33 (2.17 under the crossbeams), flight clearance to the hall ≥ 1.28**. Clearances at every gating scale: palm to nearest part ≥ 2.24, fist to palm ≥ 3.76, fist to blade ≥ 3.68, blade to body ≥ 1.36 (C3 R1 limits 1.0 / 2.0 / 1.0 / 0.5). The R3 hold segment sits at KC; C3's 2-frame whip into `TG_CAUGHT_OVER` and the strain tremor are unchanged. QA-ANI-14 judges the leap against its **declared g**. | Lead; re-solve §10.2 (`rec\c3\leap324.py`). | C3 §2.3/§2.4/§6.2 rule 3/§6.3 (KC y 3.75, v0 (−0.17, 19.17, −24.83), g 60, apex 13.07); brief §4.3 KC (0.3, 3.2, 18.6) ± 0.6 and §7.2 "the opponent's leap (ballistic in τ, gCine 60)" (§8 A-03, A-04); C8 QA-ANI-14's "vertical g = 60 ± 1 %" for the leap. |
| R-33 | **The throw from the new KC** (C3 §2.5, rule 6). | Same rule (T 0.3167, launch 836/60, g 60, declared drag, μ 0.9, skid 1.0 `out2`), new start height: **s = 1 v0 (0.95, −2.81, 57.24), k 2.572 /s, touchdown vz 25.3 / vy −21.8, flight clearance 1.93 (C2)**; TL (0.6, 0.5, 31.0) at τ 14.25, rest (0.6, 0.5, 32.0) at τ 14.60. 2.0: v0 (0.95, −10.41, 55.82), k 1.739, clearance 1.19. | C3 rule 6; re-solve §10.2. | C3 §2.5/§6.3 throw v0 (0.95, −0.76, 60.57), k 2.99. |
| R-34 | **K-01 with a weapon or costume blade** (L08a-0037, L08a OQ7; L02 OQ2). | K-01's "fist ≥ 1.0 from the blade" also applies to the leading weapon tip and every costume blade, measured every frame 14.05–14.6833 (reported for props, gated for the six R6 parts). K-05's witness stays `fist_R`; a held weapon meets the blade with the guard and is reported. No recolouring or hiding of the target's costume. | Ledger proposal; C3 §1.1. | — |
| R-35 | **K-03 surface and T3's pin** (C3 conflict 2; C1 conflict 6; brief §7.3 "y 14"). | *Lead.* T3's `back` = Torso (0, 0, 0.5) on the **crossbeam underside y 13.50 at z 10**: root (−1.6, 13.0, 10.0), pitch −90, gap ≤ 0.1, penetration ≤ 0.05, held 10.55–12.20; drop at 12.20 to prone (−2.89, 0.5, 8.32) at **771/60 (12.85)** (C3's 12.8455 snapped to the grid, v0 re-solved). | Lead; hall geometry (crossbeams 13.50, trough 13.65, panels 13.57, ceiling plate 14.0 hidden). | Brief §7.3 K-03 "y 14" (§8 A-07); C1 conflict 6's free slot z 14.3–16.6. |
| R-36 | **T4/T5 rest** (C3 conflict 3). | *Lead.* Hit the rib faces x ±7.445 at 12.05/12.10 (roots (6.945, 3.6, 23.2) / (−6.945, 3.6, 24.0)), declared slides 2.02 down the ribs, slump at **(6.85, 1.58, 23.2)** and **(−6.85, 1.58, 24.0)**. | Lead; brief (4.6, 0, 27.0) lies inside C2. | Brief §4.3 T4/T5 end points (§8 A-06). |
| R-37 | **T3 position, firing lanes and the D4 shooter** (C3 conflict 4). | *Lead* (T3 per C3). Positions kept: T1 (−5.3, 0, 32.8) kneel, T2 (5.2, 0, 27.8) kneel, T3 (−2.4, 0, 15.5), T4 (2.6, 0, 19.0), T5 (−3.0, 0, 21.0). Lanes as C3 (front line T3/T4 fire the deflected bolts; T5 one wild shot then waits until T3 is lifted; T1/T2 down their wall lanes). **Changed here:** with C2's real walk Vader is at z 11.25 at 9.15, past T3's muzzle (z 13.10), so **B12 (D4) is fired by T4** (muzzle ≈ (2.30, 3.50, 16.40)). T4's cadence stays ≥ 0.40 s. | Lead; re-solve §10.3. | C3 §4.1 B12 shooter `t3`. |
| R-38 | **Trooper rigs** (C7 Q8/F7; C3 conflict 10, §3.1; L08a OQ2; L08b OQ4; L05-06 OQ5; L0506-0029). | *Lead.* Each trooper is **built from Parts** to the standard R6 frames (Torso 2×2×1, Head 2×1×1, limbs 1×2×1) joined by **Motor6Ds with the `StarterCharacter` C0/C1 values** (RootJoint, Neck, Right/Left Shoulder, Right/Left Hip); **no Humanoid, no Animate, no Animator, no scripts, no clothing, no decals**; parts `CanCollide = false`, `CanTouch = false`, `CanQuery = true` (harness only), `CollisionGroup` the place's Ghost group if it exists (else `CanCollide = false` alone), `Massless`, anchored root. Dark rebel palette (torso and arms (46, 48, 54), legs (26, 27, 31), head (20, 20, 22)); part helmet and brim (52, 54, 60) Metal; carbine Part (30, 31, 35) welded to the right arm for the whole cut (L01-0061). Not white Stormtrooper armour; `WardrobeTemplates089.Stormtrooper` is not used. Posed by the composer through one `BulkMoveTo` per frame. | Lead; live code F7 (cloning `StarterCharacter` brings Animation instances). | Brief §7.5 "a clone of StarterCharacter … dressed by the stage"; C3 §3.1 clone path. |
| R-39 | **The defenders lying still** (C6 OQ10). | *Lead.* One small stir each (a hand or the head, ≤ 5°, eased 0.45 s up and back, ≤ 1°/frame), never on the 23.60 strobe frame and clear of the opponent's weak breath (21.80–22.60) and the head rise (21.40): **T2 20.70 (hand), T3 20.90 (head), T4 21.10 (hand), T1 21.60 (head), T5 22.62 (hand)**. C3 keys them as additive keys layers. | Lead; C6 default. | C3 §2.8/§3.3 "lie still". |
| R-40 | **Crates** (C3 conflict 5). | C3's: C1 at (−5.3, 0, 30.7), C2 at (5.3, 0, 25.7) (−0.3 in z, inside F ± 0.5); kneel roots 2.75 / 2.50. `set.crates` uses these. | C3 default (gun arms clear the crate tops). | C7 §6.9 crate positions (z 31.0 / 26.0). |
| R-41 | **Throw physics** (C3 conflict 7). | QA-ANI-14 judges the throw as a declared-drag ballistic (drag removed first). | C3 default. | — |
| R-42 | **Joint binding on unusual rigs** (CONSTRAINT L09-0024; L09 OQ4; L0506-0032). | `C.Bind` counts bound Motor6D joints on each double (R6: 5 limb/neck joints plus RootJoint); a target rig with AnimationConstraints (Avatar Joint Upgrade) or a missing joint routes to `Fallback324` with reason `bind_joints`, and the hero is reported. The stage asserts the six Motor6Ds on each trooper rig and swaps a failing rig for a stand-in. | CONSTRAINT L09-0024 (a silent K-01/K-05 failure otherwise). | — |
| R-43 | **Deflection points, bolt speeds and impacts** (L03 OQ3: C3's nominal D points lie 2.3–3.1 off C2's real blade, so every D trips `C3-BOLT-WARN`; pose names differ; L03 OQ8: C4 80, C3 96/122, C7 110). | **C2's blade governs**: each D is `bolts[i].deflect = { blade = u }` on C2's blade at the deflect τ (u ≥ 0.20, the emitter + 0.6). C2's pose names govern (D1 ACROSS, D2 HIGH, D3 BACK, D4 LOW, D5 HIGH). Speeds **96 studs/s in, 122 out; D3's rebound solved to 106.5** so it reaches K-02 at 8.05. Applying C3's rule "impacts fixed, out = unit(impact − D)" to C2's blade turns bolts back through 124–150° and sends D1's out-line across his front, so **outgoing directions follow C2's suggested exits** and the impact is the first hall surface hit (`rec\c2\bolts324.py`, C3's hall model). Values in 05 B7: D1 u 0.45 (0.96, 3.32, 7.95) → +x wall panel; D2 u 0.29 (−0.01, 4.33, 8.44) → trough above him; D3 u 0.20 (0.18, 3.81, 10.07) → K-02; D4 u 0.45 (0.91, 1.54, 13.77) → floor ahead-left; D5 u 0.36 (0.00, 4.52, 14.02) → −x rib. Every in- and out-line keeps ≥ 1.23 from his body and ≥ 1.49 from every trooper (D3's out-line 2.42 from T2); the blade meets each incoming bolt at 53–86°. C4's scorch props move to the new impact points. The bind rule (re-find D from `{blade = u}`, re-solve fire time from the live muzzle, keep the out direction, D3 speed) stays; with D on the blade by construction, `C3-BOLT-WARN` no longer fires. | C2 owns the blade; C3 owns the bolts' timing and speeds; re-solve §10.3. | C3 §4.1/§8.5 D points, `rel` offsets, out directions and impacts for B04, B06, B08, B12, B13; C3 §4.2 step 3; C4 §6.2 nominal 80; C7 §6.7 example 110. |
| R-44 | **Ceiling impacts** (L07b-0132, L07b OQ2). | Re-checked with C3's hall model: B10 and B14 end on the **exposed ceiling plate at y 14.0** between crossbeams (x −4.34 and −3.81, outside the trough), so they stay. FX-PIN's `ceilRipple` is ≤ 3.6 studs (inside one beam bay) or fades before it crosses a beam; scorch props sit 0.02 proud. | `rec\c3\ceil324.py`. | L07b-0132's premise for B10/B14. |

### 2.4 Camera

| R | Conflict | Resolved value | Basis | Overrides |
|---|---|---|---|---|
| R-45 | **The clash frame lives 3 frames before the cut** (L08b-0221, L08b OQ2; CAMERA-09 in L01-0168 and L01 OQ4; brief S08 12.60–14.10, S09 14.10–15.60). | *Lead, brief amendment.* **Cut S09 moves 14.10 → 14.40 (frame 864, τ 13.65).** S08 = 12.60–14.40 (frames 756–864), S09 = 14.40–15.60 (864–936). S08 holds the clash composition: still over the K-01 hold (14.05–14.10), then a very slow push 14.10 → 14.40 (R-46). The catch ring (14.1167), `CATCH_FLOOR`, `CATCH_DROP` and `pulseCatch`'s decay now play inside S08. The cut lands 21 frames after K-01, so CAMERA-09 passes at 30 fps too. | Lead. | Brief §6 S08/S09 windows and §8.3 "cut S09 14.10 L" (§8 A-01); C1 §3 S08/S09 tables; C7 §6.3 `cuts`; C8 §2.3 frame 846. |
| R-46 | **The clash frame with the solved witnesses** (C1 §3 S08 alternate: re-solve when C2/C3 witnesses move > 0.6; KC +1.2 in y vs C1's nominal, the palm 0.4 off, the guard re-posed by R-20; C8 OQ3). | Re-solved with C1's own cost (`rec\c1\clash324c.py`, C1 `clash.py` + `model.py` with the solved witnesses). **14.05 key (and held to 14.10): lens (−5.239, 1.00, 15.091), aim point (3.878, 5.006, 16.001), vFOV 49.8, roll −3.6°** (orbit about H (0.2, 3.0, 16.0): az 260.5°, r 5.514, h −2.00). 16:9 picture: opponent torso (0.760, 0.310) (upper-right cell), helmet (0.286, 0.268) and palm (0.446, 0.508) in the left half, blade from (0.419, 0.307) to (0.639, 0.880) with its midpoint (0.527, 0.588) between them, 0.048 clear of the palm; set clearance 1.00. 4:3: torso (0.846, 0.310), palm (0.428, 0.508). **14.40 key: lens (−5.011, 1.100, 15.114)** (0.25 along the view axis), aim unchanged, vFOV 49.0 (`smooth`), roll held. The earlier S08 keys (12.60, 13.00, 13.50, 13.80) stay; C1's 14.05 orbit key becomes the one above. **Other scales**: no single lens passes 1.3–2.0 (the torso leaves the top), so `clashByScale` re-solves yaw, pitch, roll and FOV per scale at bind with this cost (C8 OQ3 default), lens position fixed. | C1 owns framing; re-solve §10.4. | C1 §3 S08 14.05 row (lens (−6.18, 1.00, 16.20), roll −6.8, 52.5°) and §4.5; C1 §1.5 roll −6.8. |
| R-47 | **The catch ring seen edge-on** (L03-0195, L07a-0028, L08a-0126, L04-0135, L03 OQ1, L04 OQ2, L07a OQ1). | *Lead.* `CATCH_RING`'s two layers stay **spatial** (world-oriented, not camera-facing): the ring plane is tilted so its normal is ≥ 30° toward the S08 14.05 lens from the palm→torso axis, centre on the palm, open centre so the palm is never covered. The floor ripple keeps its world orientation. Judged on the 14.1167 still (now inside S08) and a greyscale still at 14.12. C1's S09 lens is not moved (L04-0135 rejected: the ring no longer plays in S09). | Lead. | C4 §6.7 `CATCH_RING` "facing the opponent's Torso (aimAt)"; L04 OQ2 default. |
| R-48 | **S06 against the pin at z 10** (R-35; C1 S06 aims at a T3 in the slot z 14.3–16.6). | With T3 pinned 1.9 behind Vader's root, C1's lens (z 7.4–9.6) sits under T3 and loses his helmet below the frame. Re-solved at the pin frame (`rec\c1\s06.py`): **lens 10.20 (−2.00, 1.60, 1.40) → 11.40 (−2.00, 1.70, 3.60)** (C1's 2.2 dolly kept), aim `mix(V Head, T3 Torso)` **w 0.40 → 0.45 at 10.62 → 0.36**, vFOV **68 → 66**. At 10.55: helmet (0.474, 0.854), palm (0.458, 0.827), T3 (0.523, 0.184); floor clearance 1.60. Behind his right shoulder on −x, as C1 conflict 1. The camera-only pass checks every S06 frame against QA-CAM-05 and slides the lens along its view axis if needed (C1 §1.8 rule). | C1's method; R-35. | C1 §3 S06 table. |
| R-49 | **C1's lens redesigns** (C1 conflicts 1–4, 7, 10). | C1's defaults adopted: S06 behind his **right** shoulder (R-48 values); S07 lens (−6.30, 2.80, 9.00) → (−6.25, 2.90, 9.30); S10b tagged `neutral` and S04 `minusX`; S11 3/4 front behind the kneeling opponent's right shoulder (−3.90, 3.00, 34.80); the working camera-safe volume of C1 §1.8 (\|x\| ≤ 6.8, ≤ 6.5 at the bulkhead, ≥ −5.8 beside the console below y 6; y 0.6–12.9, ≤ 12.3 at the bulkhead; z −35…42.4); S01 keeps the victim's head (lens y 4.35). | C1 owns framing; each fixes a measured failure. | Brief S06 "left shoulder", S07 lens, S11 "lateral medium-wide", §4.2 camera-safe volume (§8 A-21–A-24). |
| R-50 | **Shot keys that rest on C1 §1.9's nominal bodies** (C1 alternates). | Applied with C1's own re-solve rules: **S09** lens y +1.0 on the 14.40 and 14.65 keys (the opponent's torso is 1.0 higher at KC): 14.40 (−4.40, 3.655, 17.31) aim `mix(palm_L, TG Torso)` w 0.64; 14.65 (−4.40, 3.70, 17.40) w 0.66; aim z +1.0 after the landing (C3's TL/rest +1.0): 15.35 aim (0.6, 1.4, 31.6), 15.60 aim (0.4, 2.0, 30.0). **S10a** lens z +1.0 (35.40 / 35.60 / 35.40). **S10b** lens z −1.6 (25.60 → 27.70; his τ 16.65–17.65 roots are 1.3–2.0 short of C1's nominal). **S11** aim keys z −0.8 (VS 26.09); position held still from τ 18.4333 to 18.55 (L08a-0214; the 19.1833 key takes the 19.30 lens position, the aim keeps C1's `out2`). **S12** lens y +0.5 (2.40, 2.10, 40.40) → (2.15, 2.20, 39.40) (the collapsed opponent at z 33.6 would cover his knees). Every move is re-checked in the camera-only pass (QA-CAM-03/04/05). | C1 §3 alternates; C2/C3 solved data. | C1 §3 S09–S12 tables. |
| R-51 | **The S10a/S10b split** (C1: 17.40; C4 and C5 used a nominal 17.00). | **17.40 (frame 1044, τ 16.65)**, C1's. C4's strobe pool change, rim window and S10b grade key, and C5's S10b hum rows move to 17.40. | C1 owns cuts. | C4 §3.3, §4.3 pool row, §5.6 grade row "17.00"; C5 §3.3 S10 rows. |
| R-52 | **CAM-PRESSURE under CameraShake off and ReducedMotion** (C1 conflict 8; C8 OQ6 keeps the breath dolly; L0506-0165, L07b-0036, L05-06 OQ3, L07b OQ3). | *Lead.* With `CameraShake = false` or `GuiService.ReducedMotionEnabled`: shake, FOV punches, the 0.15° **drift and the breath dolly are all off**. The keyed push-ins and the FOV narrowing stay (paths). `ReducedFlashes` scales shake and punch by 0.4 and leaves drift and breath. The breath dolly reads C5's grid: `events.breathIn = {2.80, 5.60, 8.40, 11.20, 14.00, 16.80, 19.60, 22.40}` (R-76); S08, S09 and S11 carry none. | Lead. | C8 QA-CAM-08 and QA-ACC-03 "breath dolly stays"; C1 §1.4 breath list (no 19.60, 20.60). |
| R-53 | **`Camera.Focus`** (L0506-0041, L09-0135, L05-06 OQ6). | *Lead.* Each frame `Focus = CFrame.new(p)` where p is the shot's aim point on Vader or his blade (the blade midpoint in S02 from 4.30, Vader's torso or the shot's mix point elsewhere), clamped inside the hall (\|x\| ≤ 7.4, 0.4 ≤ y ≤ 13.4, −35 ≤ z ≤ 42.6). Never the lens. | Lead (lighting priority near Focus with ≤ 8 lights). | C7 §5.5 `focus` from `C.Camera` unspecified. |
| R-54 | **S10b's retreating lens** (L08b-0062). | Kept as C1 has it: the lens backs 2.17 studs while he walks about 4 (net closing), now 1.6 nearer the door (R-50). | C1 already does it. | — |
| R-55 | **Smaller camera proposals.** | Adopted: S03 DOF focus travels from the hilt to the mask with the tilt (L02-0141); S04's bolt lines ≥ 10° off its axis, checked in the camera pass, the lens offset further on −x if not (L0506-0129); S03 and S10b reviewed once locked-off, CAM-PRESSURE kept unless the locked version reads stronger (L08a-0202); each 05 B5 row carries "ends because / must match next" review notes (L04-0002). S12's lens stays low (L02-0140's "near S01's height" is rejected; the same +x side is kept). | Ledger proposals; C1 framing. | — |

### 2.5 Effects, light and post

| R | Conflict | Resolved value | Basis | Overrides |
|---|---|---|---|---|
| R-56 | **The light budget** (C4 conflicts 2 and 3; C7 Q7/F4: the v120 hall carries 30 lights; L09-0058, L09 OQ2). | *Lead: C4's budget.* Five bank SurfaceLights (one per live bank, Range 16, Angle 60, Brightness 0.9); a **strobe pool of 3 PointLights** (reassigned on cut frames only; 4 is the hard cap the validator allows); the door-spill SpotLight (the only `Shadows = true`); no vestibule light and no beacon light (both stay Neon); the rim is an actor light (C4 OQ3); three FX slots (blade, bolt, impact), larger-wins inside a slot. **Peak 7 alive, ≤ 3 FX, every brightness ≤ 2, every range ≤ 18.** Validator rule 14 checks the programme per frame; C8 counts enabled lights every frame (QA-VFX-04). C7 §6.11's `lightProgram` sketch is replaced by C4 §11.3. | Lead; brief §4.4. | C7 §3.3/§6.11 bank layout and "≤ 4 lit lamps"; v120's 30 lights. |
| R-57 | **Ceiling panels before the blackout** (C4 conflict 1; C7 §6.11 banks from z −32). | C4's: the eleven panels at z −32…8 are dead from 0.30 (no light over V0); five banks at z 12–40 die at 1.10 / 1.50 / 1.90 / 2.30 / 2.70 with C4's 0.30 s stutter. G1 checks his double reads black (< 8 % of the defenders' luminance) in the S01 still at 1.00. | C4 owns light; brief §3.2 withhold. | Brief §8.3 "panels die in banks" for the far half; C1 §4.1 nominal 4/4/4/4/3 split; C7 bank sketch. |
| R-58 | **`Lighting.Technology`** (C4 §5.1 "read-only, G1 logs"; C7 §11.4 step 0 reads it; C8 QA-LIF-02 "Technology if C7 changes it"; L09 OQ3). | *Lead.* **Never read or write `Lighting.Technology`.** Read and log `Lighting.LightingStyle` (and `PrioritizeLightingQuality`) at G1; never change them. Under a Soft style the spill's shadow may not render; the rim and backlight silhouettes stand without it. | Lead. | C4 §5.1 Technology row; C7 §11.4 step 0 item; C8 QA-LIF-02's Technology clause. |
| R-59 | **The sun** (L0506-0219, L05-06 OQ4; C4 ClockTime 0, latitude 0, Brightness 0). | *Lead.* C4's values; on the ready frame the stage asserts **`Lighting:GetSunDirection().Y < 0`** once and logs it; if the assert fails, ClockTime is set to 0 again and the failure is logged (no other change). Everything is restored from the saved snapshot after the cut. | Lead. | — |
| R-60 | **Haze and ripple emission** (L09-0244). | *Lead.* Every haze, mist, smoke, shadow and Force-ripple emitter sets **`LightEmission = 0`** and **`LightInfluence = 1`** explicitly (`AURA_SHADOW` keeps LightInfluence 0, C4); sparks and embers may use ≈ 0.6. Any light the haze seems to cast is the blade PointLight. | Lead. | — |
| R-61 | **Beams** (L03-0178, L08a-0169). | *Lead.* Every blade and bolt Beam sets `CurveSize0 = CurveSize1 = 0`, `TextureSpeed = 0`, `Segments` as C4; any texture motion is a `TextureOffset`-style value driven from τ (so it freezes in holds and slows in S08). The blade flicker stays C4's n(τ). | Lead. | — |
| R-62 | **Essential textures** (L07b-0125, L09-0164, L03-0077, L07b OQ5). | *Lead.* `new()` preloads, as instances, `VFX_trail_soft`, `orb`, `ring_soft`, `ring_sharp`, `VFX_spark_streak` and `VFX_smoke_puff` with the 21 mesh props and the audio ids. Readiness (before 4.30) checks their `ContentProvider` status: **a glow layer whose texture is not loaded is disabled, never drawn as a solid bar**; if `VFX_trail_soft` is not loaded the blade shows `bladeCore` only at 0.6× width once loaded, and nothing before. Emitters are built at `new()`, never on a late callback. | Lead. | C7 §5.1 preload list (meshes and audio only). |
| R-63 | **Particle TimeScale** (C4 OQ7, C8 OQ8, L09 OQ1). | *Lead.* `TimeScale = clamp(C.Rate(t), 0.05, 1)` outside holds, **0.05 inside both holds**, written only on change. G1 measures whether emission slows with TimeScale; until shown, stream `Rate` is multiplied by TimeScale (C4 rule 2). QA-ANI-19b exempts particles below 0.05 τ-rate. | Lead; Battle Beast R-18. | — |
| R-64 | **Push ripples from S07** (L02-0101, L02 OQ4). | *Lead.* `forceWave` and `forceWaveEdge` are built as **volume-like puffs** (`VFX_smoke_puff` dark puffs in a 3-stud disc, stretched along +z by speed spread) plus a few `ring_soft` sprites oriented ≥ 30° toward the S07 lens (not camera-locked), so the wave reads as a travelling corridor of distortion from the lateral lens; `PUSH_FLOOR_*` and `PUSH_AIR` unchanged; every layer ≥ 0.86 transparent. Checked on the S07 still at 11.85. | Lead. | C4 §6.6 "rings perpendicular to +z". |
| R-65 | **Photosensitivity** (L03-0188, L01-0124, L08b-0225, L03 OQ4, L08b OQ3; CONSTRAINT L03-0188). | *Lead.* New probe **QA-VFX-11** (C8): on default settings, from the shot cameras, fail if more than **3 saturated-red flashes per second cover ≥ 25 % of the frame**, or if the **frame-mean brightness swings by ≥ 10 % more than 3 times per second**, measured over S03 and S10b (gate) and over the whole cut (report). If it fails, C4 **drops the strobe stutter first** (the 2-frame dropout near him), then **lowers the blade-flicker amplitude** (±12 % → ±8 % → ±4 %), re-running the probe after each step. ReducedFlashes keeps C4's calm mode. | Lead. | — |
| R-66 | **Flash and pulse values** (C7 §5.6 sketch vs C4 §7.1). | C4's: 14.05 dark pulse (20, 6, 8) at 0.80 / 0.86, CC −0.04 / −0.02 (frames 843/844), **skipped** under ReducedFlashes or `HitFlash = false` (`pulseCatch` at half strength carries it); 19.30 warm red **(255, 120, 72)** at 0.80 / 0.86, CC +0.03 / +0.015, Tint (255, 226, 214) (frames 1158/1159); under ReducedFlashes or `HitFlash = false` a vignette pulse (52, 20, 16) α 0.75, decay e^(−(t − 19.30)/0.08). Latched as 323. | C4 owns flashes. | C7 §5.6/§6.3 `flashes` values (255, 120, 80), 0.78/0.84, vignette (40, 14, 12). |
| R-67 | **Bloom threshold** (C4 1.30; CONSTRAINT L08a-0019 house value ≥ 1.35 and LightEmission ≤ 0.75; L08a OQ5; C4 OQ8). | **Threshold 1.30**, Intensity 0.30, Size 20, with the blade core (LightEmission 1, Brightness 1.4) as the single declared exception to the house LightEmission value. G1 takes the S05 strobe-peak still and the ignition stills: if the strobe Neon blooms, lower its peak to (170, 20, 15) first; if QA-VFX-06 zebra or a visible bloom still fails, **threshold 1.35**. | C4 default kept against the CONSTRAINT because the brief's floor is 1.25 and the exception is measured; the CONSTRAINT decides the fallback. | L08a-0019's 1.35 as the default. |
| R-68 | **E3/E4 before the ignition** (C6 conflict 1). | E3 (z −2) and E4 (z 6) are capped at **15 % gain until 4.30** (E4 is not pooled in S02; E3's pooled light is ≤ 0.26 brightness), so only far edges flicker near him. QA: Vader not identifiable in any frame before 4.30. | C6 default; brief §3.2 withhold. | C4 §4.4's proximity gain 0.675 for E3/E4 before 4.30. |
| R-69 | **Strobe peaks against the deflection flares** (L04-0031, L04 OQ4). | No lamp within 6 studs of Vader peaks within ±2 frames of D1–D5 (6.95, 7.30, 7.90, 9.15, 9.55). Phase C evaluates C4's phases against C2's root and moves an offending lamp's phase by ≤ 0.05 s (logged); the deflect flare stays the brightest local event. | Ledger proposal; C4's phases are free. | — |
| R-70 | **A lit backdrop behind him in S10 and S12** (L04-0047, L04 OQ5, C6 conflict 3). | During 15.60–18.40 `HALL_HAZE` density rises over z 0–14 so E3–E5 light a red haze wall behind him (within the 600 budget, no light on him); S12 keeps E5–E7 behind him. His silhouette is darker than what is behind it (C6 §9.2 ratio ≤ 0.5), checked on the 16.8 and 23.60 stills; if he drowns, thin `HALL_HAZE` first, never `AURA_SHADOW` (L07a-0030). | Ledger and C6 defaults. | — |
| R-71 | **Costume Trails and emitters on the doubles** (L07b-0128, L07b OQ1). | *Lead.* After each double is placed: every costume `Trail` gets `Enabled = false` and `:Clear()`; every costume `ParticleEmitter` and `Beam` gets `Enabled = false` (emitters also `:Clear()`), both doubles; repeated on the first frame of each cut. The cut still creates no Trail; QA-VFX-01 counts enabled Trails (0). | Lead. | C8 QA-VFX-01's "0 Trail instances anywhere" (a costume Trail exists but is disabled). |
| R-72 | **Atmosphere in a sunless hall** (L09-0006, L09 OQ6; C4 §5.2). | C4's `VaderAir324` (Density 0.36, Color (34, 22, 24), Decay (16, 10, 12), Glare 0, Haze 0.8), checked on the S02 black still at 3.50: if blacks lift, fall back to Color ≤ (20, 18, 22) and Haze ≤ 0.5 (the ledger default). | C4 owns the look; the ledger supplies the fallback. | C7 §6.11 atmosphere sketch. |
| R-73 | **Exposure and Lighting values** (C7 §6.11 sketch vs C4 §5.1). | C4's: ClockTime 0, latitude 0, Brightness 0, Ambient (14, 14, 18) → (7, 4, 5) by 3.10 → (9, 5, 6) by 4.60 → (4, 2, 3) by 23.80, OutdoorAmbient 0, ColorShift 0, EnvironmentDiffuseScale 0, Specular 0.35, **ExposureCompensation −0.10** (G1 knob −0.4…0), ShadowSoftness 0.25, Fog 0–100000 black; `GlobalShadows` saved and restored, not written. | C4 owns light. | C7 §6.11 `lighting` sketch. |
| R-74 | **Aura construction details** (L08a-0124, L08b-0042, L08b-0053). | C4's world-space aura (born at body and cape, peels off behind, births stop 22.80, residue to 25.0) and its clear zone around the head are confirmed; per-particle transparency ≥ 0.80. One corridor draft, a constant +z acceleration of 0.15 studs/s², is shared by haze curl and dust drift (not the cape). | Ledger proposals; C4 values already meet them. | — |
| R-75 | **Smaller effect proposals.** | Adopted: per-layer onset/peak/decay/end tables for FX-CATCH, FX-PUSH, FX-STROKE with no two primary layers peaking on one frame (L04-0092); every impact row carries `surface` and `normal` (L08b-0202); props 0.02 proud, crates 0.01 above the deck (L07b-0151); `VFX_smoke_flip4x4` cells inspected at G1, swap `dustFront` to `VFX_smoke_puff` on failure (L03 OQ7); FX-PIN/CATCH/HOLD never a glowing sphere (L08a-0030); essential peaks (strobe crests, deflect flares) last ≥ 2 frames at 30 Hz, the two latched frames excepted (L08a-0148, in part). | Ledger proposals. | — |

### 2.6 Audio

| R | Conflict | Resolved value | Basis | Overrides |
|---|---|---|---|---|
| R-76 | **The breath grid** (C5 conflict 1; brief §8.3 "breath (final) 20.60, 22.40"; C1 and C2 lists; C4 §3.4 nominal exhales). | *Lead.* C5's fixed 2.8 s grid from 2.80: **inhales 2.80, 5.60, 8.40, 11.20, 14.00, 16.80, 19.60, 22.40; exhales 4.00, 6.80, 9.60, 12.40, 15.20, 18.00, 20.80, 23.60** (`breathFinal = {20.80 exhale, 22.40 inhale}`). The cycle-6 exhale is cut at 19.15 for the hush and released at a quarter level after 19.30 (C5 §6.1). C7 publishes `events.breathIn`/`breathOut` (real) and `C.Breath(t) → {phase, u}`; C1's breath dolly, C2's chest layer (R-26) and C4's GRADE-PRESSURE exhale dip read it. | Lead. | Brief §8.3 "breath (final) 20.60" (§8 A-09); C1 §1.4 list; C2 §6 list; C4 §3.4 nominal schedule. |
| R-77 | **Voice** (C5 conflict 2; L08a OQ8). | *Lead.* No voice: `vo = {}`, `local VADER324_VO = false`; no subtitle ever shows (QA-AUD-02, QA-AUD-05 pass trivially). The optional line (`HeroVO_DarthVader_Ability2`, "There is no safe distance from me.", at 15.20, replacing breath cycle 5's exhale and cycle 6's inhale, caption 15.20–18.00) is documented and gated; opening it is **NEXT-2** for the owner. | Lead. | — |
| R-78 | **Built-in sounds and QA-AUD-01** (C5 conflict 3). | *Lead.* The four `rbxasset://sounds/` keys added inside `B` (`breathAir`, `saberBuzz`, `unsheath`, `valveClick`) count as bank keys; QA-AUD-01 accepts `rbxasset://sounds/` values of `B` and rejects any other `rbxassetid` outside the bank and the `HeroVO_DarthVader_*` attributes. | Lead. | C8 QA-AUD-01 "every cue id in the Sound135 bank". |
| R-79 | **The regulator click** (L07a-0058, L07a OQ2; C5 §2.2 "deletable"). | *Lead.* `valveClick` is **not deletable** in the listening pass (±3 dB allowed); the phone-speaker check is part of the pass for the breath and the stroke; a desktop mono downmix is labelled "simulated" and does not close it. The `alarm` row stays deletable if it reads as a UI alert (C5 conflict 9). | Lead. | C5 §2.2 "deletable". |
| R-80 | **`hush` and `stop`** (C5 conflict 5; C7 §6.3/§8.4 names). | C5's numbers: `hush = 19.30`, `stop = 24.60` (they cannot fail to resolve). Beds are silent from 19.15 by the table; QA-AUD-03 gates **[19.1833, 19.30)** at 240 Hz. | C5 default. | C7 `hush = "stroke"`, `stop = "restore"`. |
| R-81 | **Event lists for the cues** (C5 conflict 6; R-D1). | C7 publishes in `C.AudioView.Events`, in real seconds: every brief §8.3 name used by C5 (with R-05's times), `steps` (Vader's 15 footfalls, C2 §10.4), `boltFire` and `boltImpact` (the reconciled bolt table, 05 B7: fire times and every end time, deflected bolts at their impact). C8's resolution probe fails the build if a name or list is missing. | C5 default. | — |
| R-82 | **R-D7 (slow-motion EQ) and R-D8 (helmet filter)** (C5 conflict 7; L09-0332). | Both **on**: R-D7's `EqualizerSoundEffect` under `CinemaSfx264` driven by `C.Rate(t)` in [12.85, 13.90]; R-D8's `VaderBreath324` SoundGroup (EQ Low −4 / Mid +3 / High −9, Echo 0.012 s, feedback 0.30, wet −9 dB) holding the breath beds. Both are created inside the audio folder and destroyed with it; `SoundService.AmbientReverb` is never written (L09-0349). | C5 default; ledgers. | — |
| R-83 | **Hum rows and cut times** (C5 conflict 8). | C5's per-shot hum rows move with C1's cuts: the S08/S09 boundary to **14.40** and the S10a/S10b boundary to **17.40** (0.05 s overlaps kept); levels rescale only where a lens distance changes by more than 2× (none does). | C5 default; R-45, R-51. | C5 §3.3 rows at 14.10 and 17.00. |
| R-84 | **Ducking and the push dip** (L08b-0007, L08b-0026, L08b OQ12). | Listening-pass targets: AU-HUM ≥ 6 dB under the breath peaks (and under a VO line if the owner opens the gate); a short low pressure dip under pushWind 11.55 → 11.80 and separate thumps at K-04 (12.05, 12.10), using bank keys already in C5's table where present. | Ledger proposals. | — |
| R-85 | **Unheard sources and the listening pass** (C5 conflicts 4 and 9; L07a OQ9). | C5's defaults: the breath "never yields" except the dry beat; the listening pass's allowances (±6 dB, ±10 % speed, same-family swaps, the breath-pulse fallback flag); `CinemaAudio264`'s `each` spread is read in Phase C and, if random, accepted and reported (the module is protected; counts are unaffected). | C5 default; R-10. | L07a OQ9's "seed it per run" (would edit a protected module). |
| R-86 | **`C.Breath(t)` and breath identification** (C4 conflict 10; C5 conflict 10). | C7 builds `C.Breath(t)` from R-76's lists; breath rows are identified by key (`breathAir`, `steam`, `inhale`, `valveClick`), no tag field; C8's QA-AUD-05 reads the keys. | C5 default. | C8 §6.16's `breath` tag. |
| R-87 | **AU-HUM placement** (L09 OQ5). | A global hum bed with a scripted per-shot level and EQ on real t (C5 §3.3), never parented to the hilt. | C5; ledger default. | — |

### 2.7 Technical contract, schema and QA

| R | Conflict | Resolved value | Basis | Overrides |
|---|---|---|---|---|
| R-88 | **Spec blocks that C7 sketched with nominal values** (C7 §6.6–§6.11). | Replaced by the owners' data: `blade` = C2 §10.3 (R-15); `contacts` K-01 = C3's stand-off rule at KC(s) (R-32), K-05 = R-30's striker/receiver; `impulses` = R-06's list; `snaps` = C3 §8.6 (no Vader snap: C2's stroke stays ≤ 30°/frame, so C7's `vader` Right/Left 18.4333–18.55 snaps are dropped); `slides` = C3 §8.6 (target K-06, T4, T5); `spins` = C3 §8.6 (target 836/60–14.25 and 18.55–1157/60; T2, T3, T4, T5); `set.crates` = R-40; `lighting`, `lightProgram`, `light`, `grade` = C4 §11.3–§11.5 with R-51/R-58/R-68; `bolts` = C3 §8.5 with R-37/R-43 (05 B7). | Data owners (plan 01). | C7 §6.6–§6.11 nominal rows. |
| R-89 | **The gameplay voice-caption lane and the HUD** (L07b-0121). | *Lead.* While the director runs it hides the gameplay voice-caption lane (the bottom-right caption ScreenGui, along with every other ScreenGui, including ones added during the scene) and sets `Cinematic101Active` so `HeroVoice200` stays silent (C5 R-D6). Restored with the rest. | Lead. | — |
| R-90 | **Fallback order** (C7 Q5). | Spec invalid or setup error → `Fallback324` (the dark hall, two doubles, a fixed −x lens (−9, 4.2, 15.5) → (0, 3, 19.5) at 45°, the stroke 19.1833–19.30 on the same clock, blade 3.0·sV) → if that errors, `Fallback264(payload, remap264)` (t ≤ 19.3: t·32/19.3, else 32 + (t − 19.3)·8/5.7) → if that errors, restore and the no-op object. Kill switch or profile mismatch → `Fallback264(payload, nil)` first (R-02). | C7 default. | Brief §9.7 order (v264 first). |
| R-91 | **Validator additions** (C7 §2.13 plus ledgers). | Add: the impulse whitelist (R-06); per-segment `g` on every ballistic, and the leap's bind-solved g (R-32); rule 14 lights per frame (≤ 8, ≤ 3 FX, ≤ 4 pooled); every `deflect` is `{blade = u}` with 0.2 ≤ u ≤ 1; every event, cut and key on the 60 fps grid (four-decimal real-frame τ allowed); and C8's fault fixtures (L07b-0091): NaN or ±inf in a key time, a 0-frame hold, a rate key after a hold, `space = "train"`, a body key written in real t inside 12.85–13.90, a bolt whose deflect τ follows its end τ, a `lightProgram` with five lit lamps. Each must fail validation and play `Fallback324`, never error. | C7 owns the validator; ledger proposals. | — |
| R-92 | **Insertions into shared scripts** (C7 §8.1; L03-0105). | *Lead.* Exact-string insertions into the live `Source` as read at install time, never a full-source overwrite; anchor found once and unique; a source already containing `324y` is skipped; after each write re-read `Source`, record bytes and FNV-1a, `loadstring` compile check, the edit's own check, then QA-CON-05 against `_pre324y`. **Battle Beast 324 and Flash 324 rows must survive** (R-10). | Lead; C7 §8. | — |
| R-93 | **QA changes from this pass.** | **QA-ANI-10** K-05 per R-30 (point 3.95·sV from the grip within 0.2 of `fist_R`, held through the hold, tip depth ≤ 0.25, no exit, head ≥ 0.10, torso ≥ 0.40) and K-01 per R-32/R-34 (root at KC(s) ≤ 0.05 + the opponent's declared tremor over 14.05–14.6833; fist and weapon tip ≥ 1.0 from the blade, ≥ 2.0 from the palm); **QA-ANI-14** vertical g = the segment's declared g ± 1 % (leap g_leap(s), others 60); **QA-ANI-12** with `declaredSelfContact` (R-28); **QA-ANI-19b** the tremor is the opponent's from 14.10; Vader's palm ≤ 0.5° over 14.05–14.45 (R-25); **QA-CAM-01** cut frames 18, 198, 294, 384, 510, 612, 684, 756, **864**, 936, **1044**, 1104, 1212 (13 cuts); **QA-CAM-02** S09 window [14.60, 15.10] unchanged; **QA-CAM-07** roll exception S08 −3.6° (eased) only; **QA-CAM-08** per R-52; **QA-CAM-10** gated on frames 842–846 at five scales (lens per `clashByScale`), reported through 864 (the hold of the composition); **QA-VFX-01** costume Trails disabled (R-71), one hilt and no visible costume blade on Vader's double (L02-0035); **QA-VFX-11** new (R-65); **QA-AUD-01** per R-78; **QA-AUD-03** [19.1833, 19.30); **QA-LIF-02** without any Technology clause (R-58); **QA-LIF-03** interrupts add 7.95 and 11.85 (L07b-0073); **QA-LIF-07** with the DamageAt check and a mid-scene flip (R-02); **QA-CON-05** with R-10's list. ANIM-15's −0.02…+0.10 band is reported, not gated (L01 OQ3). | Lead and ledger proposals; C8 owns thresholds and keeps the brief's. | C8 §3 rows as listed. |
| R-94 | **Studio safety** (brief §1.3). | *Lead.* At most two Studio agents; never start or stop Play; while Studio is in Play only `get_studio_state` about every 2 minutes; no game-wide `GetDescendants`; no uploads; backups `<Name>_pre324y`, never overwritten; never save or publish (remind the owner: Ctrl+S, then Publish). Edit-mode harness sessions are atomic (setup → commands → teardown in one call). | Lead; owner rules. | — |
| R-95 | **Key points through accessors** (C8 OQ5). | Probes read every key point and witness through C7's accessors (`C.Actor`, `C.Witness`, `C.Blade`, `C.ContactPoint`), never a raw HumanoidRootPart height; KC is the root (torso centre) height. | C8 default. | — |
| R-96 | **Screen direction near the axis** (C8 OQ4). | Lateral = horizontal look more than 30° off z; the +x ban and the travel signs apply to lateral frames only; S04 and S10b axis-ish frames are listed for C1. | C8 default. | — |
| R-97 | **QA-CAM-11's brightness test** (C8 OQ7). | Edit proxy reported; the Play brightest-cluster check gates. | C8 default. | — |
| R-98 | **The scope of "no red"** (C8 OQ9). | C8's: the red band is gated on particles within 1.0 stud of a body, on drips and on FX-STROKE sparks (hue 20°–50°); the haze takes red only from LightInfluence; the blade is judged by depth, pierce and eye. | C8 default. | — |
| R-99 | **Harness inputs** (C8 OQ10; L04-0080; L0506-0252). | C7 exposes `C.ActorKeys`, `C.Actor`, `C.Blade`, `C.HiltCF`, `C.Bolts`, `C.Breath`, `FX:Handles()` with role tags, `FX:Stats()`, the cape part list and the `VaderQA324`/`VaderQA324FX`/`VaderQA324Diag` gates (Studio only). `ActorsShim324V` copies the 310 weapon filter and colours each mannequin face distinctly (`Color` only). The harness asserts that one `Update(t)` writes the camera and all seven actor roots. A probe missing an input reports NOT RUN. | C8 default; ledger proposals. | — |
| R-100 | **Records and review comments** (L02-0127, L07b-0169, L08b-0168). | The named regression list (ramp breakpoints, both hold edges, 4.30, D1–D5, pin, push, throw, 22.80, every cut including 14.40 and 17.40, any time that ever failed), the invalidation map, the offline `support_witness.py` second opinion (report only) and the evidence-pack dot plots are adopted as C8 records. | Ledger proposals. | — |

## 3. Hand-off (`⟂`) replacements

The chapters carry **277 hand-off marks** (counted on the chapter files by target: C1 57, C2 20, C3 27, C4 66, C5 13, C6 17, C7 34, C8 43; a combined mark such as `⟂C2/C7` is counted under its first chapter). They are replaced by group: every mark of a kind takes the same final value. Phase C reads the final value from the listed source, never from the marked nominal.

| Mark (target) | Count (in chapters) | Nominal in the text | Final value and source |
|---|---|---|---|
| ⟂C1 (lenses, cuts, the S10 split, DOF, the clash and ignition frames, punches) | C2 3, C3 4, C4 19, C5 3, C6 3, C7 1, C8 6 = 39 | brief rigs; S10 split 17.00; cut S09 14.10 | C1 §3 and §7 with R-45–R-55: cuts 0.30, 3.30, 4.90, 6.40, 8.50, 10.20, 11.40, 12.60, **14.40**, 15.60, **17.40**, 18.40, 20.20; the clash lens of R-46; punches −3 % 14.05 (S08), −6 % 14.65 (S09), −7 % τ 18.55 (S11); DOF per C1 §3 within C4 §5.3's limits; ignition blade ≥ 35° off the S02 axis (R-21) |
| ⟂C2 (Vader's roots, poses, witnesses, the blade track, steps, the palm) | C1 13, C3 14, C4 8, C5 1, C6 7, C7 9 = 52 | VS 26.9 or 26.74; walk z 2.0 → 11.5, 13.4 → 26.9; blade 2.8 or 4.5; palm (0.7, 3.9, z + 2.0) or (1.72, 3.66, 14.58); flick 14.65; V_CATCH "blade back across" | C2 §10 data regenerated by `rec\c2\gen.py` with R-19–R-29: V0 3.50, VA 11.90, VB 13.40, **VS (−0.09, 0, 26.09)**, L2 2.204, final root (−0.09, 3.0, 26.73); blade 3.0·sV from emitter 1.15 on `DV264_Hilt`; palm at the catch (0.78, 3.62, 15.10), steady; flick peak 14.65; guard = hanging diagonal (R-20); witnesses `palm_L`, `emitter`, `bladeBase/Mid/Tip`, `hilt_L`, `{blade = u}`; 15 footfalls (C2 §10.4 `events.vader.steps`) |
| ⟂C3 (the opponent's path, KC, TL, the bolt table, contacts, T1–T5, the tremor) | C1 14, C2 4, C4 11, C5 3, C6 2, C8 9 = 43 | KC (0.3, 3.2·s, 18.6 + 1.5(s − 1)); TL (0.6, 1.0, 30.0)/31.0; bolts at 80 studs/s; T3 at y 14 in the slot z 14.3–16.6; T4/T5 at the brief's marks; T3 floor landing 12.45 | C3 §2–§8 with R-30–R-44: **KC(s) of R-32** (s 1: (0.30, 4.40, 18.60)); TL/rest (0.6, 0.5, 31.0)/(0.6, 0.5, 32.0); kneel (0.002, 1.80, 32.628); collapse (0.00, 0.50, 33.60); bolts 96/122, D3 106.5, D table of 05 B7; K-03 at (−1.6, 13.50, 10.0); T3 prone (−2.89, 0.5, 8.32) at **771/60** (C3's 12.8455 snapped; C4's T3_DROP moves from 12.45); T4/T5 slumps; the opponent's tremor 1.5° at 6 Hz (14.15–14.6833) |
| ⟂C4 (panels, strobes, the pool, spill, lights, flashes, effect times, palette) | C1 7, C3 1, C5 1, C6 3, C7 17, C8 1 = 30 | v120 banks; 3–8 lamps; flash (255, 120, 80) 0.78/0.84; Lighting sketch | C4 §4–§7 and §11 with R-56–R-75: five banks z 12–40 (1.10…2.70), z −32…8 dead from 0.30; pool of 3 per C4 §4.3 (S10b row at 17.40); flashes R-66; Lighting R-73; Atmosphere R-72; bloom R-67 |
| ⟂C5 (the breath track, cue times, relay clunks, footsteps) | C1 3, C2 3, C4 5 = 11 | breaths 2.80…16.80, 20.60, 22.40 | C5 §2.4 grid (R-76); C5 §12.3 cue table with R-80–R-87 |
| ⟂C7 (schema fields, director behaviour, accessors, stage, instance paths) | C1 13, C2 10, C3 8, C4 14, C5 3, C8 25 = 73 | proposals | All adopted: `space = "hall"`, `clock = "real"`, the τ clamp, `pressure.breath` gated with shake (R-52), `scaleBy`, `clashByScale`, `side`, witnesses, extras as aim targets, the wrist channel (R-16), fractional masks (R-17), `C.Blade`/`C.HiltCF`/`C.Bolt`/`C.Breath`/`C.Witness`/`C.ContactPoint`, `{blade = u}`, per-segment g (R-32), the trooper build (R-38), the cape rule (R-18), the stage's light changes (R-56), kill switch (R-02), reason codes, gates (R-99) |
| ⟂C8 (measurement) | C1 7, C4 9 = 16 | — | C8 §3–§6 with R-93: QA-CAM-06 camera-relative with the 14.65 flip; QA-CAM-10/11; QA-VFX-04 light count per frame; QA-VFX-07 colours; QA-VFX-08 aura presence; zebra at 19.30/19.3167 and 4.30–4.50; the S11 far-side still |
| ⟂C6 (receipts) and generic ⟂Cn | C8 1; C6 2, C7 1 | — | C6 §8 per-shot receipt map; the generic marks resolve to the rows above |

## 4. Chapter conflict lists and open questions, item by item

"Default" means the chapter's own default is adopted unchanged.

| Item | Resolution |
|---|---|
| C1 1 (S06 shoulder) | R-49 (right shoulder) and R-48 (lens moved for T3 at z 10) |
| C1 2 (S07 lens) | R-49 (default) |
| C1 3 (axis shots) | R-49 (default; S10b neutral, S04 minusX) |
| C1 4 (S11 lens) | R-49 (default) |
| C1 5 (blade poses for the camera) | R-21 (ignition ≥ 35°), R-20 (hanging guard at the catch), R-22 (wind-up over the right shoulder) |
| C1 6 (K-03 height) | R-35 (crossbeam 13.50 at z 10, C3's), with R-48 |
| C1 7 (camera-safe volume) | R-49 (default) |
| C1 8 (drift under ReducedMotion) | R-52 (lead: drift and breath dolly off) |
| C1 9 (breath list) | R-76/R-52 (C5's grid; 19.60 included, S08/S09/S11 carry no breath dolly) |
| C1 10 (S01 head) | R-49 (default) |
| C2 1 | R-16 |
| C2 2 | R-19 (VS (−0.09, 0, 26.09), gather and stamp kept) |
| C2 3 | R-24 |
| C2 4 | R-22 |
| C2 5 | R-30 (contact at tip − 0.20 on C3's guard fist) |
| C2 6 | R-23 |
| C2 7 | R-31 (moot: the receiver solve handles every scale, §10.2) |
| C2 8 | R-28 |
| C2 9 | R-18 |
| C2 10 | R-27 |
| C3 1 | R-30 |
| C3 2 | R-35 |
| C3 3 | R-36 |
| C3 4 | R-37 (default lanes; B12 now fired by T4) |
| C3 5 | R-31, R-40 (TL/rest/crates adopted); KC y 3.75 superseded by R-32 (4.40); VS by R-19 |
| C3 6 | R-25 (launch 14.6833, flick peak 14.65) |
| C3 7 | R-41 |
| C3 8 | R-06 |
| C3 9 | R-07 |
| C3 10 | R-38 (troopers from Parts; no 089 helmet union) |
| C4 1 | R-57 |
| C4 2 | R-56 |
| C4 3 | R-56 (rim is an actor light) |
| C4 4 | R-11 |
| C4 5 | R-04 |
| C4 6 | R-14 (always red) |
| C4 7 | R-63 |
| C4 8 | R-67 |
| C4 9 | R-15 (3.0) |
| C4 10 | R-86 |
| C5 1 | R-76 |
| C5 2 | R-77 |
| C5 3 | R-78 |
| C5 4 | R-85 (default) |
| C5 5 | R-80 |
| C5 6 | R-81 |
| C5 7 | R-82 |
| C5 8 | R-83 |
| C5 9 | R-85, R-79 (click kept) |
| C5 10 | R-86 |
| C6 1 | R-68 |
| C6 2 | Default (deep, low-duty strobes; the blade is the brightest red in S02, S03, S10b, S12; QA-CAM-11) |
| C6 3 | R-70 |
| C6 4 | Default (no value changes; the dossier's citation is flagged for vault maintenance) |
| C6 5 | R-04 |
| C6 6 | Default: S02 silhouette 45–60 % of the letterboxed height after the ignition, a QA-VIS check |
| C6 7 | Default: S01, S02 before 4.30, S04 and S12 exempt from "hero ≥ 40 % of frame height" |
| C6 8 | Default (impact frames and Trail smears excluded) |
| C6 9 | Met: C2's palm stops at 14.0167 (τ 13.3167), two frames before K-01 |
| C6 10 | R-39 |
| C7 Q1 | R-02 |
| C7 Q2 | R-18 |
| C7 Q3 | R-05 |
| C7 Q4 | R-14 |
| C7 Q5 | R-90 |
| C7 Q6 | R-18 (capeFallback, no keyed cape channel) |
| C7 Q7 | R-56 |
| C7 Q8 | R-38 |
| C7 Q9 | R-15 (`DV264_Hilt`, overriding C7's default) |
| C7 Q10 | R-08 |
| C8 1 | R-02 |
| C8 2 | R-05 |
| C8 3 | R-46 (`clashByScale` at bind) |
| C8 4 | R-96 |
| C8 5 | R-95 |
| C8 6 | R-52 (lead overrides C8's default: the breath dolly goes too) |
| C8 7 | R-97 |
| C8 8 | R-63 |
| C8 9 | R-98 |
| C8 10 | R-99 |
| C8 checklist overrides (TIMING-01/03/04/07, CAMERA-02, ANIM-01/15/21, CAMERA-01, LIGHT-05/01) | Reported, not failed (R-04, R-93); CAMERA-09 now passes (R-45) |

## 5. Ledger open questions

All 87 ledger open questions, with each writer's default and the decision, are in [ledgers/01 Open questions](ledgers/01%20Open%20questions.md). Summary by decision:

| Decision | Questions |
|---|---|
| Writer's default adopted | 58 |
| Decided by a lead decision (R-id marked *Lead*) | 21 |
| Decided otherwise by reconciliation (default changed or narrowed) | 8: L01 Q1 (KC y 4.40 and a flat leap, beyond the default), L01 Q4 and L08b Q2 (moot after the S09 cut move), L03 Q3 (impacts re-chosen, not fixed), L04 Q2 (ring tilted, S09 lens not moved), L07a Q9 (`each` spread accepted, not seeded: protected module), L05-06 Q5 (troopers from Parts: nothing to strip), L08a Q5 (bloom 1.30 kept with the 1.35 fallback) |

## 6. Consistency check (plan 01 §2)

Each check was run here against the chapter texts and data blocks, after the R-ids above.

| Check | Result |
|---|---|
| Event times on the 60 fps grid | Pass after R-05 (19.1833, 19.3667) and one snap. Every other event, cut, footfall, bolt fire and cue time is a whole frame or a four-decimal real-frame τ (the leap take-off 12.75 = frame 765; the launch 836/60; the touchdown τ 14.25 = real 15.00, frame 900). **T3's floor landing**, solved by C3 as a free-fall end at 12.8455 (frame 770.73), is snapped to **771/60 (12.85)** with its v0 re-solved by `solveV0` (a 0.0045 s change); C4's `T3_DROP` dust fires there (not at the nominal 12.45). Bolt fire times from the bind re-solve are kept as four-decimal τ (bodies, not cues), and their sounds play on the first real frame at or after them. |
| Shot ids and boundaries across C1/C4/C5/C8 | Pass after R-45/R-51: S00 0, S01 18, S02 198, S03 294, S04 384, S05 510, S06 612, S07 684, S08 756, **S09 864**, S10a 936, **S10b 1044**, S11 1104, S12 1212; cover 1458, black 1476, end 1500. C4's pool and grade rows, C5's hum rows and C8's cut list move to these frames. |
| Contact ids and times across C2/C3/C4/C5/C8 | Pass after R-30/R-32/R-35/R-36: K-01 14.05 (τ 13.35, hold 3), K-02 8.05, K-03 10.55–12.20, K-04 12.05/12.10 (C4's K-04a/K-04b = T4/T5), K-05 19.30 (τ 18.55, hold 4), K-06 15.00–15.35 (τ 14.25–14.60), K-07…K-12 as C3 §5.1; D1–D5 6.95/7.30/7.90/9.15/9.55. |
| Holds and the τ map | Pass. `timeRate` and `holds` identical in C1, C2 (`tl.py`), C3 §0, C7 §6.3/§6.4 (`ratemap.py`) and C8 §2.1 (`tau.py`); τ(13.00) 12.94, τ(13.70) 13.08, τ(13.90) 13.20, τ = t − 0.75 on [14.10, 19.30), t − 49/60 from 19.3667, τ(25) 24.1833. |
| Positions | Pass after R-19, R-29, R-31–R-40: V0 3.50, VA 11.90, VB 13.40, **VS (−0.09, 0, 26.09)** (outside the brief's F ± 0.6, inside the lead's [25.2, 26.9]: amendment A-02), **KC (0.30, 4.40, 18.60)** (amendment A-03), TL/rest 31.0/32.0 (F + 1), crates −0.3 (F), T3/T4/T5 per C3 (amendments A-06, A-07). C1's lenses re-keyed by R-46/R-48/R-50. |
| Ids and names | Pass. S00–S12 with S10a/S10b, B0–B7, K-01…K-12, D1–D5, T1–T5, C1–C2, FX-* (C4's row ids), QA ids of brief §10 plus C8's QA-VIS/ACC/NET/DMG/REG and the new QA-VFX-11. Module, folder, attribute and gate names carry `Vader` + `324` (R-09); no collision with Battle Beast 324 (`Beast…324`) or the kit's `*324x`. |
| Blade length | Pass after R-15: 3.0·sV in C2 (data), C3 (re-solved K-05, §10.2), C4 (Beams `L = 3.0·sV·on`), C7 (`C2 §10.3` block), the fallback (3.0). |
| VS | Pass after R-19: (−0.09, 0, 26.09) in C2 data, C1 S11 aim (−0.8 z), C4 STROKE rows (contact point W), C5 (no positional use). |
| Bolt speeds and deflection points | Pass after R-43: 96 in / 122 out / D3 106.5 in C3, C4 (renders C3), C7 (reads the table), C5 (`boltFire`/`boltImpact` from the table). D1–D5 lie on C2's blade by construction (`{blade = u}`). |
| Light counts | Pass: peak 7 alive (spill + 3 pool + blade + bolt + impact during 6.45–10.20), ≤ 3 FX, every brightness ≤ 2 (C4 §4.1), validator rule 14 (C7), QA-VFX-04 (C8). |
| Budgets | Pass on paper: particles peak ≈ 265 (≤ 600; C4 §9), composer ≈ 0.19 ms (≤ 0.30; C7 §10), director ≤ 0.6 / 1.5 ms, `new()` ≤ 80 ms (hall ≈ 358 parts, troopers 5 × 13). Measured in Phase C (QA-PERF-01). |
| Audio | Pass after R-76/R-80/R-83: breath grid shared by C1/C2/C4/C5; hush window [19.1833, 19.30); `stop = 24.60` = restore; no VO. |
| Owner rules | Pass: no uploads; non-mesh effects only, no Trail instances, no saber trails or swept sheets; blade red, core pale red, never white; no gore (sparks 20°–50°, no red particle on a body); no comic treatment; letterbox, HUD hidden, no subtitle (no voice); characters never glow; tucked crouches and kneels (hip roll ≤ 10° on the opponent, 3–4° on Vader); strikes 4–8 frames (the stroke 7); one brief slow-motion window; hit-stops in the fight; backups `_pre324y`; never save or publish. |

## 7. Ledger proposals

The ten ledgers carry **127 proposals** (`Proposal for Cn`, counted inside entries). All are decided in [04a](04a%20Ledger%20adoptions.md): **111 adopted, 14 adopted in part or with a changed value, 2 rejected**.

- **Rejected (2):** L04-0135 (move the S09 lens ≥ 35° off lateral: the ring now plays in S08, R-45/R-47); L0506-0051 (ease governs the segment from a key to the next: the composer's convention is the ease on a key shapes the segment ending there, C1 §1.3, 323 C7 §2.2).
- **Adopted in part or with a changed value (14):** L02-0140, L03-0077, L03-0195, L0506-0029, L07a-0028, L07b-0006, L07b-0132, L08a-0019, L08a-0033, L08a-0037, L08a-0148, L08a-0214, L08b-0053, L09-0332.

## 8. Brief amendments

These change brief text that is locked (L) or outside its F window. Phase C treats the brief as amended.

| # | Brief text | Amended to | R |
|---|---|---|---|
| A-01 | §6 S08 12.60–14.10, S09 14.10–15.60; §8.3 "cut S09 14.10 L" | **S08 12.60–14.40; cut S09 14.40 (frame 864, τ 13.65); S09 14.40–15.60** | R-45 |
| A-02 | §4.3 VS (0, 0, 26.9) F ± 0.6 | **VS (−0.09, 0, 26.09)** (window [25.2, 26.9]) | R-19 |
| A-03 | §4.3 KC (0.3, 3.2, 18.6) F ± 0.6 | **KC (0.30, 4.40, 18.60)** at s = 1, per-scale table of R-32 (window y [3.75, 4.6]) | R-32 |
| A-04 | §7.1/§7.2 "leap … ballistic, apex ≈ 4.5", "gCine 60" | Flat ballistic with a declared, bind-solved gravity (s = 1: g 12.5, apex root 4.49 at τ 13.23); caught just after the apex (vy −1.5) | R-32 |
| A-05 | §7.1 "throw … 14.65" | Flick peak 14.65; the opponent launches at 14.6833 (τ 13.9333) | R-25 |
| A-06 | §4.3 T4/T5 pushed to (4.6, 0, 27.0) / (−5.0, 0, 26.5) | Rib-face hits and slumps at (6.85, 1.58, 23.2) / (−6.85, 1.58, 24.0) | R-36 |
| A-07 | §7.3 K-03 "T3's back on the ceiling (y 14)" | Crossbeam underside **y 13.50 at z 10**; T3 root (−1.6, 13.0, 10.0) | R-35 |
| A-08 | §7.3 K-05 "the blade's mid segment crosses the opponent's chest/guard witness" | The point 3.95·sV from the grip (tip − 0.20) on the raised guard's `fist_R`; tip penetration ≤ 0.25, never exits; chest = flash and reaction anchor | R-30 |
| A-09 | §8.3 "breath (final) 20.60, 22.40" | Exhale **20.80**, inhale **22.40** (C5's grid) | R-76 |
| A-10 | §8.3 strokeStart 19.18, oppCollapse 19.37 | **19.1833**, **19.3667** | R-05 |
| A-11 | §9.7 "`VaderDirector324.new` … return nil immediately" | Delegate to `VaderDirector264.new(payload)` when Duration ≠ 25.0 or DamageAt ≠ 19.30; never nil | R-02 |
| A-12 | §9.7 fallback order (v264 tried second) | `Fallback324` → `Fallback264(remap264)` → no-op | R-90 |
| A-13 | §7.1 "Holds the palm (tremor of effort ≤ 2°)" | Palm steady ≤ 0.5°; the tremor is the opponent's | R-25 |
| A-14 | §7.5 trooper rigs "a clone of StarterCharacter … dressed" | Built from Parts on R6 Motor6Ds, no Humanoid, no scripts; one stir each 20.6–23.0 | R-38, R-39 |
| A-15 | §2 hilt "our director supplies its own hilt" (C7: `Vader_SaberHilt`) | `DV264_Hilt`; blade 3.0·sV | R-15 |
| A-16 | §4.2 "Ceiling light panels … die in banks during S01" (all) | Panels z −32…8 dead from 0.30; five banks z 12–40 die at the five times | R-57 |
| A-17 | §4.4 light sources incl. vestibule and beacon lights | Vestibule and beacon are Neon only; 5 bank lights, 3-light strobe pool | R-56 |
| A-18 | §4.4 "no sun" | Sun below the horizon, asserted (`GetSunDirection().Y < 0`); `Lighting.Technology` never read or written | R-58, R-59 |
| A-19 | §7.4 V_WINDUP "the blade back over his head"; V_CATCH "right blade held back across"; V_WALK_LOW "tip trailing" | Over the right shoulder; a hanging diagonal between them; a low forward-right ready guard | R-20, R-22, R-23 |
| A-20 | §6 S06 "behind Vader's left shoulder" | Behind his right shoulder on −x, far back (z 1.4 → 3.6) | R-48, R-49 |
| A-21 | §6 S07 lens near (−6.6, 2.6, 13) | (−6.30, 2.80, 9.00) → (−6.25, 2.90, 9.30) | R-49 |
| A-22 | §6 S11 "from the −x side, medium-wide" lateral | 3/4 front behind the kneeling opponent's right shoulder (−3.9, 3.0, 34.8) | R-49 |
| A-23 | §4.2 camera-safe volume x ± 7.4, y 0.4–13.4 | C1 §1.8 working volume | R-49 |
| A-24 | §10 QA-CAM-08 "drift 0 … pressure push-ins stay" (breath dolly unstated) | Shake, punch, drift and breath dolly 0 with CameraShake off or ReducedMotion | R-52 |
| A-25 | §10 QA-ANI-10 K-05 "blade mid on the chest"; QA-ANI-14 "gCine" | R-30's witness; declared per-segment g | R-93 |
| A-26 | §10 QA-AUD-01 "ids in the bank" | Plus the four `rbxasset://sounds/` keys of `B` | R-78 |
| A-27 | §10 (new) | QA-VFX-11 photosensitivity probe | R-65 |
| A-28 | §6 cut list (S10 split by C1) | S10b at **17.40** | R-51 |

## 9. Items for the owner (NEXT)

None blocks Phase C; each has a default that ships.

| # | Question for the owner | Default applied | If the owner chooses otherwise |
|---|---|---|---|
| NEXT-1 | The Anakin Skywalker skin turns Vader's gameplay blade blue. Should the cutscene blade follow the skin? | Always red (R-14) | C4's tint rule (core = tint lerped 75 % to white, saturation ≥ 0.24) on the blade layers and the blade light; strobes, bolts and sparks never change; QA-VFX-02/-07 re-run for blue |
| NEXT-2 | Do you want Vader to say one line in the hallway ("There is no safe distance from me.", at 15.20, while the opponent tries to rise)? | No voice (R-77) | Set `VADER324_VO = true` in `Q.Vader324`; the line replaces one breath cycle; its caption shows in plain white for 2.8 s |
| NEXT-3 | The Rogue One hallway is our reference from memory only (the vault has no file of it). Would you like to share a clip or frames for the visual review? | Memory/description mode, labelled in every receipt | The QA-VIS stills are compared against your frames |

## 10. Re-solve log (numbers and scripts)

All scripts run with Python `-I` in `%LOCALAPPDATA%\Temp\claude\vader324\rec\`; inputs are copies of the chapter writers' scripts; outputs below are as printed.

### 10.1 VS and the stroke (`rec\c2\k05solve.py`, `gen.py`, `check.py`, `check2.py`)

- C2 original contact (u 0.90, root (0, 2.8, 0)): point (0.889, 1.967, 5.032) from the root, blade (0.243, −0.377, 0.894), 16.4° from C3's direction; at C3's W (y 3.204) this is 1.24 too low, so VS z alone cannot meet W.
- Re-solved `V_STROKE_CONTACT` (Nelder–Mead on Right X/Y/Z, Wrist p/y, Root pitch/yaw; constraints: point 3.95 from the grip at W's height, left palm on the left grip (residual 0.002), direction ≤ 10° from C3's, helmet ≥ 0.35): **Root (−1.9, 19.8, 0), Right (43.4, −70.5, −90.4), Left (149.5, 0, 74.9), Wrist (−7.9, −50.6)**; offset (0.588, 0.390, 5.336); direction (0.150, −0.172, 0.974), 9.7° from C3's.
- **VS = W − offset = (0.500 − 0.588, 0, 31.421 − 5.336) = (−0.088, 0, 26.085) → (−0.09, 0, 26.09).** L2 = 2.204.
- `check.py` after all C2 edits (R-19, R-20, R-21, R-25, R-26): 0 frames over 30°/frame; worst Left 29.3 (19.2333), Right 27.2 (20.1333), Wrist 23.1; blade to own body ≥ 0.951 (torso, 14.70), helmet 0.525, cape 1.843, tip ≥ 0.079 above the floor; two-hand reach residual −0.326 … +0.046 (one stroke frame, 19.267, taken by the hand constraint; C2's original −0.278); hilt in torso ≤ 0.23 (one frame, declared self-contact). `check2.py`: contact error 0.013 at τ 18.55; tip (0.53, 3.16, 31.62).
- Toe-off plant overs in walk 2: +0.18…+0.22 (walk 1: +0.08…+0.20), absorbed by the foot lock's ≤ 0.22 root drop (C2 §5.1).

### 10.2 The leap, the catch, the throw and K-05 (`rec\c3\leap324.py`, `k05rec.py`)

| s | KC root | g_leap | Leap v0 | Apex (τ, root y) | Lowest / highest at KC | Palm gap / fist–palm / fist–blade / blade–body | Hall clearance in flight | Throw v0, k | Throw clearance |
|---|---|---|---|---|---|---|---|---|---|
| 0.8 | (0.30, 4.400, 18.503) | 15.89 | (−0.17, 8.03, −24.99) | 13.2556, 4.471 | 1.88 / 6.01 | 2.76 / 3.76 / 3.68 / 2.25 | 2.36 | (0.95, −3.13, 53.97), 2.351 | 2.02 |
| **1.0** | **(0.30, 4.400, 18.600)** | **12.50** | **(−0.17, 6.00, −24.83)** | **13.2300, 4.490** | **1.25 / 6.41** | **2.76 / 4.06 / 3.76 / 2.06** | **1.91** | **(0.95, −2.81, 57.24), 2.572** | **1.93** |
| 1.3 | (0.30, 5.098, 18.817) | 11.30 | (−0.17, 5.28, −24.47) | 13.2172, 5.198 | 1.00 / 7.71 | 2.67 / 5.07 / 3.77 / 1.66 | 1.69 | (0.95, −4.55, 60.29), 2.547 | 1.38 |
| 1.6 | (0.30, 6.044, 19.016) | 11.47 | (−0.17, 5.38, −24.14) | 13.2192, 6.142 | 1.00 / 9.26 | 2.49 / 6.37 / 3.77 / 1.36 | 1.63 | (0.95, −7.06, 58.79), 2.213 | 1.10 |
| **2.0** | **(0.30, 7.305, 19.245)** | **11.70** | **(−0.17, 5.52, −23.76)** | **13.2218, 7.402** | **1.00 / 11.33** | **2.24 / 8.21 / 3.85 / 1.56** | **1.28** | **(0.95, −10.41, 55.82), 1.739** | **1.19** |
| 2.3 (report) | (0.30, 8.251, 19.387) | 11.87 | (−0.17, 5.62, −23.52) | 13.2236, 8.346 | 1.00 / 12.88 | 2.05 / 9.63 / 4.04 / 1.71 | 0.12 (bulkhead beam) | (0.95, −12.92, 53.70), 1.402 | 0.45 |
| 2.65 (report) | (0.30, 9.355, 19.515) | 12.07 | (−0.17, 5.74, −23.31) | 13.2257, 9.448 | 1.00 / 14.69 | 1.83 / 11.31 / 4.49 / 1.43 | −0.01 (fails) | (0.95, −15.85, 50.82), 0.995 | −0.01 (fails) |

Vertical velocity at the catch −1.5 studs/s at every scale (rule: ≥ −2). Rule: take-off (0.40, 3.05·s, 33.50); KC slides along +z until the nearest part is 2.76 from the palm (0.78, 3.62, 15.10), then rises so the lowest part is ≥ 1.0; g = 2(KC_y − 3.05·s + 1.5·0.6)/0.36. TL/rest per C3 rule 5 (unchanged).

K-05 receiver solve with the re-solved blade (W (0.500, 3.194, 31.425), direction (0.150, −0.170, 0.974)):

| s | Bow | Kneel root | Tip depth | Head / torso / left arm | Highest part |
|---|---|---|---|---|---|
| 0.8 | −12.5 | (0.101, 1.84, 32.06) | 0.167 | 0.118 / 0.504 / 0.421 | 3.59 |
| **1.0** | **2.5** | **(0.002, 1.80, 32.628)** | **0.194** | **0.219 / 0.602 / 0.489** | **3.89** |
| 1.3 | 35.0 | (−0.148, 2.49, 33.738) | 0.173 | 0.412 / 0.841 / 0.621 | 4.92 |
| 1.6 | 50.0 | (−0.298, 3.08, 34.404) | 0.152 | 0.569 / 1.097 / 0.783 | 5.57 |
| **2.0** | **62.5** | **(−0.497, 3.85, 35.093)** | **0.132** | **0.759 / 1.435 / 1.004** | **6.57** |
| 2.3 | 70.0 | (−0.647, 4.48, 35.508) | 0.122 | 0.850 / 1.682 / 1.171 | 7.33 |
| 2.65 | 75.0 | (−0.821, 5.11, 35.980) | 0.092 | 0.904 / 1.991 / 1.374 | 8.16 |

### 10.3 Deflections (`rec\c2\bolts324.py`)

C3's nominal D points against C2's blade: 3.13 / 2.75 / 2.94 / 2.94 / 2.35 off (all `C3-BOLT-WARN`). Under C3's "impacts fixed" rule the outgoing lines deviate 16° / 127° / 67° / 135° / 97° from a reflection. Under the reconciled rule (C2 blade point, C2's suggested exit, first hall surface):

| D | Bolt | Shooter | Fire | u, D point | Blade vs bolt | Out dir | Speed | Impact (surface) | End | Body in / out | Nearest trooper in / out |
|---|---|---|---|---|---|---|---|---|---|---|---|
| D1 | B04 | T4 | 6.8609 | 0.45 (0.96, 3.32, 7.95) | 53° | (0.966, 0.241, 0.097) | 122 | (7.86, 5.05, 8.64) +x wall panel | 7.0086 | 2.64 / 2.24 | 3.57 / 7.36 |
| D2 | B06 | T3 | 7.2489 | 0.29 (−0.01, 4.33, 8.44) | 86° | (0.095, 0.953, −0.286) | 122 | (0.93, 13.65, 5.64) trough | 7.3801 | 1.87 / 1.32 | 6.41 / — |
| D3 | B08 | T4 | 7.8294 | 0.20 (0.18, 3.81, 10.07) | 56° | (0.390, −0.095, 0.916) | 106.5 | (6.40, 2.30, 24.70) C2 face, K-02 | 8.0500 | 1.93 / 1.96 | 3.47 / 2.42 (T2) |
| D4 | B12 | **T4** | 9.1129 | 0.45 (0.91, 1.54, 13.77) | 65° | (0.800, −0.600, 0.000) | 122 | (2.97, 0.00, 13.77) floor | 9.1710 | 1.99 / 1.84 | 2.83 / 2.83 |
| D5 | B13 | T4 | 9.5151 | 0.36 (0.00, 4.52, 14.02) | 70° | (−0.816, 0.408, −0.408) | 122 | (−7.45, 8.24, 10.30) −x rib z 10 | 9.6248 | 1.81 / 1.23 | 1.92 / 1.49 (T3) |

Muzzles are C3's at the fire time (one pass); the bind rule re-solves fire times from the live muzzle.

### 10.4 The clash frame (`rec\c1\clash324c.py`) and S06 (`rec\c1\s06.py`)

- C1's 14.05 lens with the solved witnesses: the upright C2 guard leaves the blade above the frame (hilt v −0.02, tip v −0.57) and the opponent's head at v −0.03; global and local re-solves with C2's upright guard cannot bring the tip into the picture (v −0.027 to −0.055). With the hanging guard (R-20) the frame solves: lens (−5.239, 1.00, 15.091), yaw 84.3°, pitch 23.6°, roll −3.64°, vFOV 49.84; cost 0.072 (C1's own cost plus a palm–blade term); palm–blade 0.048; set clearance 1.00.
- Other scales with that lens: the torso moves to v 0.124 (1.3), −0.056 (1.6), −0.277 (2.0): `clashByScale` must re-aim per scale.
- S06 at 10.55 (T3 at (−1.6, 13.0, 10.0)): best lens (−2.00, 1.60, 2.40), mix 0.45, vFOV 68: helmet (0.474, 0.854), palm (0.458, 0.827), T3 (0.523, 0.184); keys 10.20 (−2.00, 1.60, 1.40) → 11.40 (−2.00, 1.70, 3.60).

### 10.5 Ledger set

`rec\gapcheck.py`: 11 batch files, 2,686 paths, 2,686 distinct; 2,686 ledger entries; 0 missing, 0 duplicated, 0 extra; every ledger's paths equal its batch in order with ids 1…n. **PASS** (details in the [Application matrix](ledgers/00%20Application%20matrix.md)).

