---
title: "07 Lighting, atmosphere, colour script and audio"
tags: [maps, batcave, training-grounds, brief, lighting, atmosphere, audio, bats, colour-script]
date: 2026-10-21
status: production-brief
---

> [!warning] Layout revised after the blockout: see master brief section 15. Where coordinates here differ, section 15 and blockout_layout.json win.

# 07 Lighting, atmosphere, colour script and audio

Related: [00 Batcave 322 - master brief](00%20Batcave%20322%20-%20master%20brief.md) · [Gotham City](../Gotham%20City.md) · [Hall of Justice Lobby](../Hall%20of%20Justice%20Lobby.md) · [Tutorial](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Tutorial.md) · [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)

This chapter covers the owner's line **"the eerie, creepiness, the aura, the lighting from above."** It sets what is lit, what sinks into haze, what you hear and what moves in the dark.

- **Coordinates:** the master's local system: X east, Y up, **-Z north**. Add 6000 to X for world coordinates.
- **Precedence:** the master brief wins any conflict with this chapter.
- **Integrator:** read 3.5 first. A script already writes Lighting for this map.

## 0. Scope, owner and outputs

**Owner:** the Lighting/integration builder (master phase G). Only the integrator works in Studio, with at most 2 agents in Studio. Only the lead starts or stops Play, and nobody calls Studio tools during Play. The meshes this chapter needs from Blender builders are listed in section 13.

| Output | Where |
|---|---|
| Light rig: every Light, shaft Beam and dust carrier | `workspace.TrainingGrounds.Light322` (server-side, Persistent) |
| Client runtime: drift, bats, creeps, audio, ducking, tiers (and the applier, if 3.5 moves it) | `StarterPlayerScripts.BatcaveClient322` (one LocalScript) |
| Data: flock paths, drip tips, creep positions, audio manifest | `ReplicatedStorage.SpiderCombat.BatcaveData322` |
| Textures: `B322_ShaftSoft`, `B322_DustMote`, `B322_BatFlap_4x4`, `B322_SkyBlack` | `Blender/Batcave322/Light/tex/` |
| Evidence | `out/accept/07_*.png`, `RECEIPTS.md`, `SELF_GRADE.md` |

**The look:** deep violet-blue darkness cut by seven cold shafts. The computer's blue-white glow sits ahead, the penny's warm glint to the left and the tunnel's teal mouth to the right. In the middle is a clean, readable fighting stage.

## 1. What the references teach about light

| Ref | Brightest | Accents | Haze | What we take |
|---|---|---|---|---|
| ref1 | waterfall mist glow, computer screens | pylon globe clusters, **cyan dots** on edges, **warm downlights** under the tower levels, the **copper penny** | blue-grey, thicker near the falls | most of the frame near black; light only draws the eye along the route; copper is the only warm mass |
| ref2 | **pod interiors**, **twin square floods** | cyan pod rings and indicators, blue screens | very light | the brightest room; a glossy floor carries the light; dark, slightly mauve rock |
| ref3 | tunnel interior, brightest on the **upper inner arcs** | the waterfall left of the tunnel; pole floods and a cyan lamp on the right | **teal left, violet right** | backlight: car, driveway and stalactites as silhouettes against the tunnel glow |
| ref4 | the **computer screen**, centred, upper half | small white lamps above it, cyan-white edges | **purple-blue**, densest in the middle distance | the first in-game view: one peak, everything else a ladder of darker values leading to it |

Two rules come out of all four references:
- **Darkness is never flat.** A lighter haze layer always separates near rock from far rock, and that layer is what makes the space feel enormous.
- **Light only where it tells you something:** a route, a destination, a treasure, or the scale of the space.

## 2. Principles and the value ladder

1. **Three depth layers:** silhouetted near rock, a violet haze veil, and far light sources punching through it. Fix a lost layer before anything else ([Atmospheric depth without erasing navigation cues](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Atmospheric%20depth%20without%20erasing%20navigation%20cues.md)).
2. **One brightest object per view** (section 8).
3. **Light the floor, not the avatar.** The camera looks down, so the deck is the background behind every fighter ([Dark-map character separation without glowing avatars](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Dark-map%20character%20separation%20without%20glowing%20avatars.md)).
4. **No blinding white.** Screen Brightness ≤ 1.5, Bloom Threshold ≥ 1.2, tinted Neon whites ([Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)).
5. **Every light has a visible motive**, and the key lights are real Lights and Beams, so the look survives Low quality (section 11).

Luma below is Rec.709 luma on the sRGB screenshot (0-255), averaged over a 9 × 9 px box.

| Element | Target luma | Note |
|---|---|---|
| Near rock in shadow, abyss | 6-18 | blue-black, never pure 0 over large areas |
| Haze veil, middle distance | 25-48 | hue 225-245°, saturation 15-40% |
| Deck outside a pool / inside a pool | 24-40 / 70-100 | |
| Shaft column against the haze | 38-65 | soft edges |
| Lit side of a character (any costume) | ≥ 55 | from a pool, the fill or a rim |
| Cyan LED dash | 120-175 | hue 190-196° |
| Penny lit face | 100-150 | hue 18-26°, saturation 50-65% |
| Pod interiors, tunnel arcs | 150-200 | |
| Screen wall (the map's peak) | 190-235 | 255 only in a bloom core under 50 px |

## 3. The zone override

The override is client-only and applies only while the local player is inside the cave. It follows two existing patterns:
- **LobbyLighting188**, the client preset used in the [Hall of Justice Lobby](../Hall%20of%20Justice%20Lobby.md).
- **GothamClient175**, which re-applies its preset continuously because server updates kept overwriting it ([Gotham City](../Gotham%20City.md), [Decisions](../../../99%20Vault%20Administration/History/Decisions.md)). Gotham holds Ambient (20, 23, 27), Exposure -0.2 and Brightness 0.85.

The Batcave runs a darker ambient than Gotham and makes up for it with more motivated local lights.

### 3.1 Lighting properties while inside

| Property | High / Medium | Low (section 11) |
|---|---|---|
| `ClockTime` | 0 | 0 |
| `Brightness` | 0.6 | 0.6 |
| `Ambient` | `#0E1018` (14, 16, 24) | `#151A28` (21, 26, 40) |
| `OutdoorAmbient` | `#0E1018`, equal to Ambient so a shell gap never shows a brighter patch | `#151A28` |
| `ColorShift_Top` / `ColorShift_Bottom` | `#000000` / `#0A0C14` | same |
| `EnvironmentDiffuseScale` | 0.25 | 0.25 |
| `EnvironmentSpecularScale` | 0.5 (more makes the floor sparkle) | 0.35 |
| `ExposureCompensation` | +0.20 (calibration range -0.1 to +0.4) | +0.30 |
| `ShadowSoftness` | 0.30 | 0.30 |
| `GlobalShadows` | do not write; check that it is already true | same |

Fog properties are not touched (an Atmosphere overrides fog).

### 3.2 Atmosphere

| | `Density` | `Offset` | `Color` | `Decay` | `Glare` | `Haze` |
|---|---|---|---|---|---|---|
| High / Medium | 0.44 | 0 | `#2A2F4A` | `#141725` | 0 | 1.5 |
| Low | 0.38 | 0 | `#2A2F4A` | `#141725` | 0 | 1.2 |

Density is the most sensitive number in this chapter. Tune it with a **distance ladder**: place temporary dark R6 silhouettes 30, 60, 120 and 210 studs north of Spawn, then screenshot from Spawn.
- Figures at 30 and 60 keep at least 20 luma of edge contrast.
- The figure at 120 still reads.
- The screen wall stays the peak, at 190 luma or more. If it drops below, lower Density in steps of 0.04.
- Stay between 0.30 (below that, the cave loses its scale) and 0.50 (above that, the penny and the gantry dissolve).

### 3.3 Sky

- **Skybox:** all six faces use `B322_SkyBlack.png`, a 16² `#07080C` image. Store its id in `BatcaveData322`.
- **Celestial:** `CelestialBodiesShown` false, `StarCount` 0, sun and moon angular sizes 0.
- **Which Sky:** override the single existing `Sky`. If there isn't one, create `B322_Sky` on entry and parent it to nil on exit.

Shell gaps and rock clipping then show black, not the unused T315 golden-hour faces.

### 3.4 Post-processing while inside

The client creates its own effects once, parents them to `Lighting` and toggles their `Enabled` (it never destroys and recreates them):
- **`B322_Grade`** (ColorCorrectionEffect): Brightness 0, Contrast 0.12, Saturation -0.12, TintColor `#EBF0FF`.
- **`B322_Bloom`** (BloomEffect): Intensity 0.35, Size 24, Threshold 1.25. On Medium, Intensity 0.25. On Low, off.
- **No SunRays** (there is no visible sun; the shafts are Beams) and no Blur or DepthOfField, which would hurt fight readability.

Any post effect in `Lighting` not named `B322_*` (a game-wide Bloom, a SunRays, an old grade) is disabled while inside and restored on exit under the "still ours" rule (3.5). Effects parented to the Camera belong to cinematics and are never touched ([Local post-processing without leaking into gameplay](../../../01%20Cutscenes/Development%20Studies/Cinematography/Local%20post-processing%20without%20leaking%20into%20gameplay.md)).

### 3.5 One applier and the restore protocol

`StarterPlayerScripts.TutorialClient321` already applies a zone lighting table stored in `ReplicatedStorage.SpiderCombat.Tutorial321`, and the vault marks that table *"retune for the Batcave here"* ([Tutorial](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Tutorial.md)). Two writers for one zone will fight, so there is **one applier**:

1. Read `TutorialClient321`, `LobbyLighting188` and `GothamClient175` first (read-only).
2. Write the values from 3.1-3.4 into the existing `Tutorial321` table. That table is the only source of the preset.
3. If the existing applier (a) tests the zone by position, (b) re-asserts while the player is inside, and (c) restores with the rule below, extend it with the Atmosphere, Sky and effects.
4. If it doesn't, move the applier into `BatcaveClient322` and stop `TutorialClient321` from writing Lighting. Back it up first as `TutorialClient321_pre322`.
5. Park, don't delete, any leftover T315 golden-hour lighting script (`ServerStorage.Parked_1021`).

**Zone test:** take the position of the `HumanoidRootPart`, or of the camera when there is no character, and subtract the `MapOffset` attribute. Inside means local X -205..205, Y -110..190, Z -200..160. The player only exits once outside that box grown by 8 studs. Check at 4 Hz. The box overlaps neither Gotham nor the Hall of Justice.

**The "still ours" protocol** is the same for Lighting, the Atmosphere, the Sky and each foreign effect (for effects, the preset is just `{Enabled = false}`):

```lua
local function same(a, b)
	if type(a) == "number" then
		return math.abs(a - b) < 1e-3
	end
	return a == b
end

local function claim(target, preset, saved)
	for prop, value in preset do
		local current = target[prop]
		if not same(current, value) then
			saved[prop] = current
			target[prop] = value
		end
	end
end

local function release(target, preset, saved)
	for prop, old in saved do
		if same(target[prop], preset[prop]) then
			target[prop] = old
		end
	end
	table.clear(saved)
end
```

- **On entry:** `claim` everything instantly. The loading screen hides the switch.
- **While inside:** `claim` again once per second. If another writer changed a value (a server update, a day-night cycle), that value becomes the new saved baseline. This is Gotham's fix, and it doesn't lose the newer outside value.
- **During cinematics:** skip the re-assert while `CurrentCamera.CameraType` is `Scriptable`. Ultimates (including the tutorial step) and hero directors own Lighting for the scene and restore it themselves. Resume 1 s after the camera is back on Custom.
- **On exit:** `release`. A value goes back only if it still holds ours, so if `LobbyLighting188` applied its preset first, the lobby keeps it. That single comparison is what stops the scripts fighting. Respawning inside the cave does not count as an exit.
- **Record, don't change:** `Lighting.Technology` must be **Future**, because local-light shadows and crisp pools exist only there. `GlobalShadows` stays true, and the shell keeps `CastShadow` on.

## 4. The light shafts from above

There are **seven** shafts: six SpotLight shafts and one beam-only shaft for depth. All of them lean the same way, as if lit by one sky: +14 X and +8 Z for every 147 studs of drop. S4 and S5 lean less.

### 4.1 Shaft table

| ID | Purpose | Crack (beam top) | Beam bottom (faded) | SpotLight at | Target | Pool r | Colour |
|---|---|---|---|---|---|---|---|
| S1 | deck, south of Dummy1 | (-40, 150, 36) | (-27.4, 18, 43.2) | (-29.8, 43, 41.8) | (-26, 3, 44) | 11 | `#C9D8FF` |
| S2 | deck, beyond the dummies (backlight) | (10, 152, -6) | (22.6, 18, 1.2) | (20.2, 43, -0.1) | (24, 3, 2) | 11 | `#C9D8FF` |
| S3 | causeway stair run | (-14, 158, -78) | (-1.4, 27, -70.8) | (-3.8, 52, -72.2) | (0, 12, -70) | 12 | `#C9D8FF` |
| S4 | Batmobile "museum light" | (108, 142, -39) | (114.2, 18, -35.4) | (112.9, 45, -36.2) | (115, 3, -35) | 16 | `#DCE6FF` |
| S5 | penny (warm) | (-136, 140, -56) | (-125.7, 40, -49.1) | (-127.7, 60, -50.5) | penny face ≈ (-124, 24, -48) | 12 | `#FFD9B8` |
| S6 | abyss west, glint | (-95, 162, -96) | (-75.8, -40, -85.0) | (-76.7, -30, -85.6) | water (-71.5, -85, -82.6) | 20 | `#B9C9F0` |
| S7 | abyss NE, behind the terrace | (62, 166, -172) | (78.8, -10, -162.4) | none | none | n/a | `#C9D8FF` |

- **S2** sits beyond the dummies as seen from Spawn, so it rims trainees against a lit floor. That is the ref4 look, and section 7 builds on it.
- **S4** is near-vertical: it hits the roof and casts the car's shadow underneath.
- **S5** needs the penny tilted back at least 12° (chapter 05).
- **S6** passes through the mist and ends in a glint on the water.
- **S7** must never overlap the screen wall in the Spawn view.
- If a crack lands in a wall, slide it along the lean axis and log the move.

### 4.2 Crack sources and SpotLight placement

**Crack (chapter 01).** A real ceiling pocket, 10-18 × 3-5 × 4-8 studs, following the strata. A **sliver** sits 2 studs inside it, facing down: Neon `#AFC2EE` at Transparency 0.35. The sliver is the "sky", and the beam's top Attachment hangs 2 studs below it.

**Light placement.** `Range` caps at 60, but the cracks are 120-160 studs up. Each SpotLight therefore sits **on the shaft axis, about 40 studs above its target** (S5 at 36, S6 at 55). A light has no body, so the pool still reads as coming from the crack.

**Build:** the anchor Part is Size 0.4, Transparency 1, Anchored, with CanCollide, CanQuery, CanTouch and CastShadow all off. Set `CFrame = CFrame.lookAt(lightPos, target)` and `Face = Front`. The full-cone `Angle` = 2·atan(pool radius ÷ distance): S1/S2 31°, S3 34°, S4 42°, S5 37°, S6 40°.

### 4.3 Beam volumes

Each shaft has **two FaceCamera Beams** on the same Attachment pair: a narrow, brighter **core** and a wide, faint **halo**. Together they give a soft-edged volume from any angle for two quads.

Settings for both beams: `FaceCamera` true, `Segments` 12, `CurveSize0/1` 0 (light is straight), `LightInfluence` 0, `ZOffset` 0, `Texture` `B322_ShaftSoft.png`, `TextureMode` Wrap, `TextureLength` 48.

| Property | Core | Halo |
|---|---|---|
| `Width0` → `Width1` | S1/S2 4→12 · S3 4→13 · S4 5→16 · S5 4→12 · S6 6→18 · S7 6→16 | S1/S2 8→22 · S3 8→24 · S4 10→32 · S5 8→24 · S6 12→34 · S7 12→30 |
| `Transparency` (position: value) | 0: 1 · 0.03: 0.66 · 0.25: 0.74 · 0.65: 0.84 · 0.85: 0.93 · 1: 1 | 0: 1 · 0.05: 0.82 · 0.3: 0.86 · 0.7: 0.92 · 0.88: 0.97 · 1: 1 |
| `Color` | `#E1E9FF` → `#A9B8EA` (S5: `#EDE3DA` → `#FFD9B8`) | `#C9D8FF` → `#8E9BD0` (S5: `#E9DCCF` → `#F2CDAE`) |
| `LightEmission` / `Brightness` | 0.60 / 1.4 | 0.40 / 1.0 |
| `TextureSpeed` | 0.04 (S6 0.07) | 0.03 |

- The halo's bottom width matches the pool diameter, so column and pool agree.
- **Hard rule:** over walkable surfaces a beam is fully transparent at least 15 studs above the floor: Y 18 over the deck and turntable, Y 27 over the causeway, Y 40 over the penny. Below that, only the pool shows. Nobody fights inside a veil (master section 11).
- **`B322_ShaftSoft.png`** (PIL, 512 × 128, white, alpha only). Length runs left to right. Across the height, alpha is a Gaussian (σ = 0.2 of the height). Add 3-5 faint lengthwise streaks (±8%) and 2-3 soft density blotches per tile (±10%); as the texture scrolls, the blotches read as haze drifting through the shaft. If the drift runs upward in Studio, flip the sign of `TextureSpeed`.

### 4.4 Dust motes

Shafts S1-S5 each get one invisible carrier Part on the shaft axis (its Y axis along the axis; check that the emitter's cylinder follows Y):
- S1/S2: size (9, 40, 9), spanning Y 18-58. S3: (10, 40, 10), Y 27-67. S4: (12, 40, 12), Y 18-58. S5: (9, 35, 9), Y 40-75.

ParticleEmitter settings:

| Property | Value |
|---|---|
| Shape | Cylinder, Volume |
| `Rate` | 5 (Medium 3, Low off) |
| `Lifetime` | 9-13 |
| `Speed` | 0.2-0.6 |
| `SpreadAngle` | (180, 180) |
| `Acceleration` | (0.05, -0.12, 0.03) |
| `Drag` | 0.6 |
| `Size` | 0.10 → 0.16 → 0.08 |
| `Transparency` | 1 → 0.45 → 0.55 → 1 |
| `Color` | `#DCE6FF` (S5: `#FFE6CC`) |
| `LightEmission` | 0.7 |
| `LightInfluence` | 0.15 |
| Orientation | FacingCamera |
| Texture | `B322_DustMote.png`, a 32² soft dot |

This gives about 275 live particles across the shafts, all above head height.

### 4.5 Drift, breathing and pass-over dips

This runs in `BatcaveClient322` only while the player is inside: 10 Hz on High, 5 Hz on Medium, off on Low. It changes **numbers only** (Beam widths, Beam `Brightness`, Light `Brightness`) and never rebuilds a sequence.

- **Breathing:**
  - Width × (1 + 0.05·sin(2πt/11 + φ)).
  - Beam brightness × (1 + 0.06·sin(2πt/7.3 + 2φ)).
  - SpotLight brightness × (1 + 0.04·sin(…)), in phase with its beam.
  - φ is seeded from the shaft ID, so the shafts never pulse together.
- **Pass-over dip:** every 40-90 s per shaft, something crosses the crack. Brightness drops to × 0.72 over 1.0 s, holds for 0.4 s and recovers over 2.2 s. A bat flock crossing a shaft (9.2) triggers its dip, so the cause can be seen.
- **S6** gets an extra ±6% shimmer with a 1.7 s period, from the waterfall spray.
- **Photosensitivity:** nothing modulates faster than 1 cycle per second except the failing lamp (9.5), which never exceeds 3 dips per second.

## 5. The complete light list

### 5.1 Table (28 slots, 5 shadowed)

Each light sits in an invisible anchor Part under `TrainingGrounds.Light322`, named `L01_ShaftDeckW` and so on, with the attributes `LightId`, `Tier` and `Drift`. "Nominal" positions are replaced by the owning chapter's anchor once it exists.

| ID | Name | Type | Position (local) | Aim | Colour | Bright. | Range | Angle | Shadow | Tier |
|---|---|---|---|---|---|---|---|---|---|---|
| L01 | ShaftDeckW | Spot | (-29.8, 43, 41.8) | (-26, 3, 44) | `#C9D8FF` | 3.0 | 60 | 31 | **on** | All |
| L02 | ShaftDeckNE | Spot | (20.2, 43, -0.1) | (24, 3, 2) | `#C9D8FF` | 3.0 | 60 | 31 | **on** | All |
| L03 | ShaftStairs | Spot | (-3.8, 52, -72.2) | (0, 12, -70) | `#C9D8FF` | 2.4 | 60 | 34 | off | All |
| L04 | ShaftTurntable | Spot | (112.9, 45, -36.2) | (115, 3, -35) | `#DCE6FF` | 3.4 | 60 | 42 | **on** | All |
| L05 | ShaftPenny | Spot | (-127.7, 60, -50.5) | (-124, 24, -48) | `#FFD9B8` | 2.2 | 60 | 37 | off | All |
| L06 | ShaftAbyssW | Spot | (-76.7, -30, -85.6) | (-71.5, -85, -82.6) | `#B9C9F0` | 4.0 | 60 | 40 | off | All |
| L07 | ScreenWall | Surface | screen-wall carrier, ≈ (0, 33, -146) | face +Z | `#BFE6FF` | 2.0 | 40 | 75 | **on** | All |
| L08 | ConsoleGlow | Point | (0, 23.5, -136) | n/a | `#38D2FF` | 0.7 | 10 | n/a | off | MedHigh |
| L09 | PylonLampsW | Point | ≈ (-24, 48, -138) | n/a | `#FFF1DC` | 1.6 | 28 | n/a | off | All |
| L10 | PylonLampsE | Point | ≈ (24, 48, -138) | n/a | `#FFF1DC` | 1.6 | 28 | n/a | off | All |
| L11 | CausewayLEDFill | Point | (0, 9, -45) | n/a | `#38D2FF` | 0.35 | 16 | n/a | off | MedHigh |
| L12 | DeckFill | Spot | (0, 58, 35) | (0, 3, 35) | `#8C9BC8` | 0.45 | 60 | 140 | off | All |
| L13 | DeckRimN | Spot | (0, 26, -12) | (0, 5, 36) | `#A9C4FF` | 1.1 | 60 | 80 | off | All |
| L14 | DeckRimSE | Spot | (40, 18, 62) | (5, 4, 28) | `#9EB2D8` | 0.6 | 60 | 70 | off | All |
| L15 | GantryDownL3 | Spot | (115, 49, -110) | (115, 27, -110) | `#FFE7C7` | 1.6 | 40 | 100 | off | All |
| L16 | GantryDownL2 | Spot | (115, 25, -110) | (115, 3, -110) | `#FFE7C7` | 1.3 | 30 | 100 | off | MedHigh |
| L17 | TunnelKicker | Spot | (152, 34, -35) | (115, 4, -35) | `#B8CCE8` | 1.4 | 60 | 40 | off | All |
| L18 | TunnelInner1 | Point | (212, 52, -35) | n/a | `#9FB6D6` | 2.2 | 55 | n/a | off | All |
| L19 | TunnelInner2 | Point | (240, 46, -35) | n/a | `#8FA9CC` | 1.2 | 50 | n/a | off | MedHigh |
| L20 | VaultFlood | Spot | (112, 29, 80) | ≈ pod row (122, 3, 106) | `#F4F1EA` | 2.2 | 60 | 60 | **on** | All |
| L21 | VaultPodsA | Point | ≈ (111, 9, 110) | n/a | `#BFE6FF` | 1.1 | 14 | n/a | off | All |
| L22 | VaultPodsB | Point | ≈ (139, 9, 104) | n/a | `#BFE6FF` | 1.1 | 14 | n/a | off | MedHigh |
| L23 | PennyWarmFill | Point | (-112, 19, -40) | n/a | `#FFB98A` | 0.7 | 18 | n/a | off | All |
| L24 | FallMistNW | Point | (-160, -18, -138) | n/a | `#7FA8D9` | 1.4 | 50 | n/a | off | All |
| L25 | FallMistW | Point | (-182, -14, -62) | n/a | `#7FA8D9` | 1.2 | 45 | n/a | off | All |
| L26 | FallMistE | Point | (158, -12, -95) | n/a | `#7FA8D9` | 1.1 | 45 | n/a | off | MedHigh |
| L27 | ExitPortal | (the `TutorialExit321` light) | (0, 7, 82) | n/a | retune to `#7FD6F2` | ≤ 1.0 | ≤ 16 | n/a | off | All |
| L28 | Reserve | n/a | n/a | n/a | n/a | n/a | n/a | n/a | off | n/a |

**Budget.**
- **Lights:** 26 are built here. L27 is the tutorial exit's existing light: count it, don't duplicate it. L28 is held in reserve for the first gap the acceptance pass finds; the likely candidate is a weak fill at the deck's west drop edge.
- **Shadows:** L01, L02, L04, L07 and L20, which is **5 of 5**. Exactly 3 of them are shafts, the master's maximum. L20 is the first to lose its shadow if performance fails.
- **Elsewhere:** pod rings, LED dashes, screens and the water glow are Neon or SurfaceGui. Any new Light object anywhere in the map takes a slot from this table.

### 5.2 Per-zone notes

- **Deck:** two cold pools (L01, L02), a very low top fill (L12) and two rims (L13, L14). It averages about 35 luma away from the pools; section 7 has the details.
- **Causeway:** S3's pool falls across the stairs, and L11 lifts the treads with faint cyan. L13's visible source is a pair of Neon lamp boxes (`#8FA6CC`) on the first landing rail at (0, 26, -12), facing south.
- **Terrace:** L07 is the hero light. It throws the chair and console shadow forward, the ref1 silhouette. The screens keep `LightInfluence` 0 and Brightness ≤ 1.5. The pylon globes are Neon `#E8DCC8` at Transparency 0.1.
- **Gantry:** ref1's warm downlights. Chapter 02 models four Neon `#FFE7C7` lenses (1.2 × 0.6) under each level, but each level gets only one real Light (L15, L16).
- **Turntable:** L04 lights the car from above and L17 kicks from the tunnel side, so the car is backlit from the deck (ref3). No under-car glow.
- **Driveway and tunnel:** L18 and L19 light the rings from inside, and the tunnel darkens with depth. The lower driveway stays dark on purpose, so a runner reads **against the glow**. Ref3's bright arcs are chapter 04 Neon strips (`#DCE6F2`, Transparency 0.4, the upper 120° of the rings at x ≈ 195-243), not Lights.
- **Vault:** the brightest room. L20 is the twin truss flood (two Neon squares, one shadowed Light), so the cases cast shadows. L21 and L22 each light a pair of pods, and the floor is the glossiest in the map.
- **Penny:** the L05 shaft plus L23 fill, kept at 0.7 or below so the penny looks cave-lit, not showroom-lit.
- **Waterfall bases:** the mist bands at Y -10 to -25, lit by L24-L26. The mist needs `LightInfluence` ≥ 0.6 to pick the light up.

## 6. Edge LED strips

In ref1 the LEDs are **dots, not tubes**. Chapter 02 models them; this section defines their look.

All dashes are Neon `#38D2FF`, 0.6 × 0.18 × 0.10 proud, merged into one MeshPart per run and set in a 0.05 recess (no z-fighting). They are static, with no chase or pulse effects, so they don't compete with combat reads.

| Where | Rhythm | Transparency |
|---|---|---|
| Causeway edges (route to the computer) | every 2.4 studs, densest, so the lines converge on the screen | 0.10 |
| Deck edges, terrace front, driveway sides | every 3.2-4 studs | 0.20 |
| Stair stringers | every second tread | 0.15 |
| Gantry edges, penny ledge front | every 4 studs | 0.25 |
| Turntable rim | 24 dashes | 0.15 |
| Unrailed drop edges (if any) | double dashes, amber `#C98B2B` | 0.20 |

If the dashes bloom in the Spawn screenshot, raise their Transparency. Never lower the Bloom threshold to compensate. Far LEDs fading into the haze are part of the depth effect.

## 7. Character readability without glowing avatars

The owner rule is absolute: no Highlight instances, no lights parented to characters, no material changes on avatars. Readability comes from the environment ([Dark-map character separation without glowing avatars](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Dark-map%20character%20separation%20without%20glowing%20avatars.md)).

1. **The floor is the background.** The deck plate (`SteelPlate`, `#22262D`) stays clearly above the rock and abyss (`#16191F`). In the fight zone (z 0..80) its roughness stays at 0.55 or more, which gives broad contrast without specular sparkle.
2. **Key = the pools.** S1 and S2 sit exactly where the tutorial happens. A fighter in a pool is lit; a fighter outside one stands against a lit pool. Either way there is a value step at the silhouette.
3. **Fill = L12.** It keeps the head, shoulders and arm tops of every costume at 55 luma or more anywhere on the deck.
4. **Rim = L13 + L14.** L13 comes from behind the fighters as seen from Spawn and the default camera. L14 covers a camera turned toward the vault. Both sit low (8-23 studs above the deck) and stay at brightness 1.1 or below: rim, not key.
5. **Nothing bright behind a face.** The screen wall is small and far away. L27 is capped at 1.0 and 16 studs, so a trainee walking back to the exit is not a black cut-out against it.
6. **Reflections stay broad.** The "wet" look lives on the rock and the abyss, not on the fight deck.

**The test:** use three approved heroes: one very dark (Batman), one light or metallic, one saturated red. Place each at Dummy1-3, inside S1's pool, in the gap between the pools and at the west drop edge. Shoot from Spawn and from a 30-stud orbit, without VFX and then during a combo plus an ability.
- **Pass:** at least 15 luma of edge contrast along at least 70% of the outline, and the hero is recognisable at 30 studs.
- **Fix in this order:** the deck material value (chapter 02), then L12, then L13 and L14, then Exposure. Never raise Ambient above `#1A1E2C`; past that, the cave stops being eerie. Log what each fix changed.

## 8. Colour script per sight line

Camera at head height (5.5 above the floor), FOV 70, 1920 × 1080. Each view has exactly one brightest object.

**A. Spawn looking north** (0, 8.5, 70) → (0, 26, -140). This is **ref4** and the centre of **ref1**.
- **Peak:** the screen wall `#BFE6FF`, centred in the upper half, with the warm pylon globes second.
- **Route:** cyan dashes converge on the alcove, and S3's pool sits halfway up.
- **Haze:** violet haze at 28-45 luma, with S6's column to the left and S7's to the right of the alcove.
- **Frame:** mist glow and the small copper penny at the left, the gantry downlights at the right, stalactite silhouettes against the slivers at the top.
- **Deck:** dark except for the S1 and S2 pools.
- **Must not:** nothing brighter than the screen, and no deck area above 110 luma.

**A2. Ref1 establishing shot** (0, 35, 120) → (-30, 22, -120). Outside walkable space, acceptance only.
- **Composition:** the penny far left, warm; the falls left and upper left, the brightest broad area after the screens; the alcove in the centre; the gantry with its downlights on the right.
- **Depth:** the abyss as layered dark with S6's glint, and the ceiling overhang framing the top.
- **Colour:** copper is the only warm hue.

**B. Deck east edge looking east** (65, 8.5, 0) → (150, 25, -35). This is **ref3**.
- **Peak:** the tunnel's upper inner arcs, 150-190 luma, just left of centre.
- **Driveway:** grades from mid-grey at the top to dark at the bottom.
- **Batmobile:** in S4's pool, roof at 90-120 luma, with L17's rim separating it from the driveway.
- **Background:** the waterfall left of the tunnel; teal on the tunnel side, violet toward the vault; stalactites as hard silhouettes.
- **Must not:** clipped paint, or a white tunnel.

**C. Deck west edge looking north-west** (-65, 8.5, 20) → (-140, 30, -90). This is the **left third of ref1**.
- **Peak:** the waterfall streaks (110-160 luma).
- **Penny:** the strongest *colour* in the frame (100-150 luma, hue 18-26°) but not its brightest *value*. It holds the master's `#B4643A` → `#E08A55`, never orange-red and never yellow.
- **Depth:** S6 crosses between the camera and the falls, with its glint below; the mist bands glow cold under the platforms; foreground rocks are near black.

**D. Vault entrance looking south-east** (90, 8.5, 60) → (130, 7, 105). This is **ref2**.
- **Peak:** the pod interiors (150-200 luma) with cyan rings above.
- **Fixtures and floor:** the flood fixtures stay at 230 luma or below; glossy floor streaks under the pods (50-80 luma).
- **Walls:** dark, neutral-to-mauve rock (18-30 luma).
- **Frame mean:** 35-55 luma, the brightest of the main views (A, B and C are 18-32).

**E. Terrace looking south** (0, 26.5, -118) → (0, 3, 40): the deck is the largest bright area, a stage floating in black.

**F. Gantry level 3 looking south-west** (115, 56.5, -110) → (0, 10, 0): every route can be traced by its LEDs.

## 9. The creepy layer

Creepiness comes from rare, half-seen, far-away events, never from jump scares on the deck. Everything here is client-side, runs only inside, is rate-limited, and pauses while the camera is Scriptable.

### 9.1 Resting bat clusters

There are six clusters, each beside a crack so it reads as a silhouette against the sliver:

| Cluster | Position | Next to |
|---|---|---|
| C1 | (-47, 146, 31) | S1 |
| C2 | (4, 148, -12) | S2 |
| C3 | (-21, 154, -84) | S3 |
| C4 | (101, 138, -44) | S4 |
| C5 | (-143, 136, -60) | S5 |
| C6 | (55, 162, -176) | S7 |

- **Mesh** (chapter 01, `Shell/bats.py`, `B322_Bats_ClusterNN_RubberBlack`): 14-22 folded hanging bats, at most 900 triangles per cluster, `#0B0C10`, roughness 0.8, no collision.
- **Twitch:** every 20-60 s, a random cluster sheds 1-3 bats. A shared emitter moves to that cluster and calls `Emit(n)` with the flock texture (Speed 3-6, Drag 1.5, Lifetime 2.5-3.5) while a squeak (O2) plays.

### 9.2 Flock flyovers

A flock is a cloud of particle bats that crosses at least one shaft, always at least 25 studs above any walkable surface. This is the master's "a cloud of bats crosses a light shaft".

**The emitter** lives on a client-only carrier Part, `B322_BatFlock` (invisible, no collision):

| Property | Value |
|---|---|
| Texture | `B322_BatFlap_4x4.png`: 512² Figma art, 16 wing-beat frames of black silhouette, 4 px gutters. Non-mesh VFX, as the owner requires. |
| Flipbook | Grid4x4, Loop, 18-24 fps, random start frame |
| `LockedToPart` | **true**: the cloud moves with the carrier and holds together through turns |
| `Rate` / `Lifetime` | 12 during flight (Medium 9, Low 6) / 3.2-4.0; at most 48 live |
| `Speed` / `SpreadAngle` | 1-3 / (180, 180), swirling inside the cloud |
| `Size` | 1.1-1.7, oversized so the bats read at 60+ studs |
| Colour and light | `#0B0C10`, `LightInfluence` 1, `LightEmission` 0: they show against the shafts and the haze |
| `Transparency` | 0: 1 · 0.08: 0 · 0.9: 0 · 1: 1 |

**Flight.**
- The carrier follows a Catmull-Rom path from `BatcaveData322.FlockPaths` over 7-10 s.
- Within 10 studs of a shaft axis, that shaft's dip fires (4.5).

| Path | Waypoints | Shaft crossed |
|---|---|---|
| P1 West sweep | (-150, 95, -140) → (-88, 82, -92) → (-50, 74, 0) → (-31, 74, 40) → (20, 85, 70) → (100, 110, 90) | S6, then S1 (71 above the deck) |
| P2 Causeway climb | (-90, 55, -60) → (-40, 62, -70) → (-5, 70, -73) → (40, 85, -90) → (90, 105, -120) → (150, 120, -150) | S3 |
| P3 Tunnel exit | (220, 50, -35) → (180, 55, -35) → (140, 60, -38) → (113, 62, -37) → (60, 80, -60) → (0, 110, -120) | S4; the bats pour out of the tunnel mouth |
| P4 Penny loop | (-180, 100, -20) → (-140, 85, -45) → (-129, 70, -51) → (-90, 80, -110) → (-120, 105, -170) | S5 |

**Rate limit:**
- Only one flock flies at a time. Each new flock waits 55-120 s after the last ends (Medium 70-140 s, Low 110-240 s).
- The first flock is guaranteed 25-40 s after entry, so new players see one high overhead early in the tutorial.
- Skip a flock while the camera is Scriptable, while a duck is active, or when frame time is above 20 ms.
- Never repeat a path back to back.
- Sound O3 rides on the carrier.

### 9.3 Drips

Chapter 06 owns the drip particles. This chapter owns their timing, so each drip and its plink stay in sync.
- **Tips:** ten tips, `DripTip01..10` (chapter 01), over the outer edges of the deck, the causeway, the penny ledge and the turntable. None may hang over the fight core (x -40..40, z 0..80).
- **Timing:** every 3-7 s, pick one tip within 80 studs and fire `Emit(1)`. Play O1 at the landing point after t = √(2h ÷ 196.2), about 0.55 s for a 30-stud fall.
- **Sync:** drip `Acceleration` must be (0, -196.2, 0), or the plink plays at the wrong moment.

### 9.4 The creep scheduler

One scheduler plays all the rare sounds:
- **Timing:** the first event comes 20 s after entry, then one every 14-40 s.
- **Choice:** a weighted pick of creak 30, pebbles 20, squeak 25, clank 15, moan 10. The same type never plays twice in a row.
- **Position:** each event plays at least 50 studs from the listener, taken from a per-type list in `BatcaveData322`:
  - creaks: gantry and causeway trusses
  - pebbles: far walls
  - squeaks: clusters C1-C6
  - clanks: gantry and tunnel
  - moans: deep tunnel, (240-260, 40, -35)
- **Pauses:** while the camera is Scriptable and during ducks. On Low, moans and clanks are skipped.
- **Rule:** nothing may sound like a combat cue.

### 9.5 The failing lamp

L16 (gantry level 2) is the one "something is wrong here" note, and it sits away from the deck. Every 90-200 s it dips 2-4 times to 35% (70-140 ms each, 80-250 ms apart). Its lens Neon dims from `#FFE7C7` to `#6A6052`, and O8 ticks on the first dip. It never dips more than 3 times per second and never goes fully dark. It is off on Low and while the camera is Scriptable.

## 10. Audio

### 10.1 Mix architecture

- **Groups:** `Batcave322_Amb` holds the loops and `Batcave322_Sfx` the one-shots. Check `SoundService` (read-only) for an existing master or ambience group. If there is one, parent ours under it so the player's own settings still apply ([Player volume settings and safe defaults](../../../12%20Audio%20and%20Voice/Development%20Studies/Audio/Player%20volume%20settings%20and%20safe%20defaults.md)).
- **Combat wins:** at Spawn, at 50% master volume, a punch must sit clearly on top of the ambience, about 10-12 dB above it. The tutorial's own sounds are not routed through these groups.

### 10.2 Looping emitters (10 of the 14 allowed)

| ID | Sound | Position | Volume | RollOff min / max | Notes |
|---|---|---|---|---|---|
| A01 | Cave bed (room tone, air) | 2D, under SoundService | 0.30 | n/a | no tonal content |
| A02 | Abyss wash (deep distant water) | (0, -60, -30) | 0.40 | 90 / 420 | gives the vertical space |
| A03 | Fall NW roar | (-172, 20, -118) | 0.90 | 35 / 300 | in chapter 06's fall carrier; the mix is owned here |
| A04 | Fall N roar | (-148, 20, -156) | 0.80 | 35 / 300 | a different asset or `PlaybackSpeed` 0.93, so it doesn't phase with A03 |
| A05 | Fall W roar | (-186, 15, -60) | 0.85 | 35 / 300 | |
| A06 | Fall E roar | (158, 15, -95) | 0.70 | 25 / 220 | silent at Spawn, clear at the turntable |
| A07 | Computer hum and fans | (0, 26, -144) | 0.40 | 10 / 80 | |
| A08 | Tunnel wind | (196, 40, -35) | 0.35-0.60 | 30 / 240 | volume LFO over 17 s; `PlaybackSpeed` 0.96-1.04 over 23 s |
| A09 | Vault pod hum | (125, 8, 105) | 0.22 | 8 / 50 | |
| A10 | Turntable motor | (115, 2, -35) | 0.18 | 6 / 40 | only if chapter 04's turntable rotates, and only while it turns |

All 3D sounds use the `InverseTapered` rolloff. Each water roar gets an `EqualizerSoundEffect` (HighGain -6, LowGain +1), which fakes air absorption. From Spawn, the falls should read as a broad, distant roar from the left, never a wall of noise.

### 10.3 One-shots

| ID | Sound | Variants | Volume | Min / Max | Pitch | Limit |
|---|---|---|---|---|---|---|
| O1 | Drip plink | 3 | 0.28 | 6 / 60 | 0.90-1.15 | 9.3 |
| O2 | Bat squeak | 4 | 0.30 | 12 / 160 | 0.95-1.25 | scheduler, twitches |
| O3 | Flock flutter and squeak chorus | 2 | 0.45 | 20 / 200 | 0.95-1.05 | 1 per flock |
| O4 | Steel creak | 4 | 0.35 | 25 / 260 | 0.85-1.05 | scheduler |
| O5 | Distant pebble fall | 3 | 0.30 | 30 / 300 | 0.90-1.10 | scheduler |
| O6 | Far metallic clank | 2 | 0.25 | 40 / 320 | 0.90-1.00 | scheduler |
| O7 | Deep cave moan | 2 | 0.30 | 50 / 380 | 0.80-0.95 | scheduler, not on Low |
| O8 | Lamp tick | 1 | 0.20 | 6 / 50 | 0.95-1.05 | failing lamp |
| O9 | Computer chirps | 3 | 0.16 | 8 / 50 | 1.00 | every 6-14 s within 70 studs of the terrace |

**Pooling:** each asset gets two Sounds on client-only Attachments under `workspace.Terrain`. To play one, move its Attachment, set the pitch and play it. Nothing is created per event.

**Assets:** use permission-safe sounds only, from the Roblox library or free Creator Store items. Reject anything containing music, voices, or tonal drones that clash with combat sounds.

### 10.4 Reverb

While the player is inside, set `SoundService.AmbientReverb = Enum.ReverbType.Cave`, claimed and released under the "still ours" rule. `AmbientReverb` is global, so UI clicks pick up the cave too ([Environmental transitions without mix jumps](../../../12%20Audio%20and%20Voice/Development%20Studies/Audio/Environmental%20transitions%20without%20mix%20jumps.md)). If that sounds wrong, switch to the fallback: set `AmbientReverb` to `NoReverb` and add a `ReverbSoundEffect` to both Batcave groups instead (DecayTime 3.2, Density 0.9, Diffusion 1.0, DryLevel -2, WetLevel -8). Record which option shipped.

### 10.5 Crossfades and loop lifecycle

Rules ([Loop lifecycle and cancellation](../../../12%20Audio%20and%20Voice/Development%20Studies/Audio/Loop%20lifecycle%20and%20cancellation.md)):
- **One owner and fixed states.** `BatcaveClient322` owns every loop. Each loop moves through absent → starting → sustained → stopping → stopped.
- **Generation counter.** Every enter or exit bumps a generation number. A tween callback that belongs to an older generation does nothing.
- **Enter.** Each loop starts at Volume 0 with a random `TimePosition`. Starts are staggered by 0-0.6 s, then each loop tweens up over 2.5 s (Sine InOut). Reverb is claimed at +0.2 s, drips start at +5 s and creeps at +20 s.
- **Exit.** Loops fade out over 1.2 s (0.4 s when a loading screen covers a teleport), then `Stop()`. Loop instances are kept for the next entry.
- **No sub-zone switches.** The cave is one acoustic space.

### 10.6 Ducking

Ducks are **named requests**, each with an expiry ([Ducking with explicit ownership](../../../12%20Audio%20and%20Voice/Development%20Studies/Audio/Ducking%20with%20explicit%20ownership.md)). The applied gain is the minimum across active requests. Player settings are never written. Because every request expires, a lost end signal can never leave the cave muted.

| Request | Trigger | Amb | Sfx | Attack / release | Expiry |
|---|---|---|---|---|---|
| `Cinematic` | camera turns Scriptable (ultimates, directors) | × 0.35 | × 0.25, schedulers paused | 0.4 / 1.5 s | 2 s after the last per-second renewal |
| `TutorialCard` | optional, sent by `TutorialClient321` (chapter 08 decides) | × 0.75 | × 0.6 | 0.3 / 1.0 s | 4 s |

### 10.7 Cold starts and the manifest

See [Cold audio starts and loading priorities](../../../12%20Audio%20and%20Voice/Development%20Studies/Audio/Cold%20audio%20starts%20and%20loading%20priorities.md).
- **Set A:** A01-A08 and the four textures. `PreloadAsync` them when `Tutorial321` turns true, or when a player comes within 40 studs of the lobby's TrainingPortal. Use an 8 s timeout; a failed cue plays silence and warns once, and the tutorial is never blocked. The [Loading screen](../../../11%20UI%20and%20UX/SMASH%20Production/Loading%20screen.md) keeps its own world-ready phase.
- **Set B:** every one-shot, loaded lazily 5 s after entry.
- **Manifest:** `BatcaveData322.Audio` holds one row per asset with its purpose, id, source and permission, fallback and the date checked. Before sign-off, verify the real ids in a published context ([Audio permissions and fallback assets](../../../12%20Audio%20and%20Voice/Development%20Studies/Audio/Audio%20permissions%20and%20fallback%20assets.md)).

## 11. Quality tiers and low-quality fallbacks

The starting tier comes from `UserGameSettings.SavedQualityLevel`:

| SavedQualityLevel | Tier |
|---|---|
| 1-3 | **Low** |
| 4-7 or Automatic | **Medium** |
| 8-10 | **High** |

After that, a frame-time governor adjusts the tier. It drops one tier when frame time averages over 22.2 ms across 4 s. It raises one tier after 30 s under 14.3 ms, but never above the player's setting. When cutting, decoration goes first and information stays ([Graceful visual quality tiers](../../../10%20Optimization%20and%20QA/Development%20Studies/Performance/Graceful%20visual%20quality%20tiers.md)).

| Feature | High | Medium | Low |
|---|---|---|---|
| Lighting / Atmosphere | 3.1 / 3.2 | same | Low columns |
| Shadowed lights | 5 | 3 (L01, L02, L04) | 0 |
| Shaft beams | 14 (core + halo) | 14 | 7 cores; S7 hidden |
| Drift / dust | 10 Hz / rate 5 | 5 Hz / rate 3 | static / off |
| Bloom / Grade | 0.35 / on | 0.25 / on | off / on |
| `MedHigh` lights (L08, L11, L16, L19, L22, L26) | on | on | disabled locally |
| Flocks | rate 12, 55-120 s | rate 9, 70-140 s | rate 6, 110-240 s |
| Twitches, failing lamp | on | on | off |
| Creeps / audio loops | all / all | all / all | no moans or clanks / all |

**These must survive on Low:** the screen wall as the peak, the S1, S2 and S4 pools, every LED dash (Neon ignores lighting quality), the shaft cores and the penny's warmth. The engine also coarsens lighting and particles on its own at low settings, which is why the Low preset raises Ambient and Exposure. Verify all of this with screenshots.

## 12. Performance

Measure real views before attributing any cost ([Render cost versus visual complexity](../../../10%20Optimization%20and%20QA/Development%20Studies/Performance/Render%20cost%20versus%20visual%20complexity.md), [Transparency overlap investigation](../../../10%20Optimization%20and%20QA/Development%20Studies/Performance/Transparency%20overlap%20investigation.md)).

This chapter's share of the map budget:

| Item | Used here | Map budget |
|---|---|---|
| Lights | 28 (26 + L27 + reserve) | 28 |
| Shadowed lights | 5 | 5 |
| Beams | 14 | 60 |
| ParticleEmitters | 7 | 40 |
| Live particles | about 340 | 2,500 |
| Loops | 10 | 14 |
| Textures | 4 small ([Texture memory and reuse decisions](../../../10%20Optimization%20and%20QA/Development%20Studies/Performance/Texture%20memory%20and%20reuse%20decisions.md)) | not set here |

**Script:** while inside, `BatcaveClient322` runs on a single `Heartbeat` connection: the zone test at 4 Hz, drift at 10 or 5 Hz, the flock only while one flies, and the re-assert at 1 Hz. Everything disconnects on exit. Avoid per-event `Instance.new`, runtime sequence rebuilds and hot-path `FindFirstChild` calls; references are resolved once, since the map is Persistent ([Streaming readiness and distant arenas](../../../10%20Optimization%20and%20QA/Development%20Studies/Performance/Streaming%20readiness%20and%20distant%20arenas.md)). The target is ≤ 0.3 ms on average at view A and ≤ 0.6 ms during a flock.

**Shadows:** L01 and L02 cover the busy tutorial floor, so they are the expected hot spot. If the deck falls below 60 fps with six fighters, first drop L20's shadow, then cut the `Range` of L01 and L02 to 48, then lower the dust rate. Never remove the pools.

**Overdraw:** the heaviest views are C (falls, mist, halos) and F (all seven shafts). Profile both, including with the camera inside the mist band. If either costs more than 2 ms above view A, hide the halos of shafts more than 250 studs away first.

## 13. Handoffs to other chapters

| Chapter | Delivers |
|---|---|
| [01 Cavern shell](01%20Cavern%20shell,%20rock%20and%20stalactites.md) | crack pockets and slivers; bat clusters; `DripTip01..10`; shell `CastShadow` on |
| [02 Platforms](02%20Platforms,%20stairs,%20trusses%20and%20railings.md) | LED runs; L13 fixture; gantry lenses; deck value and roughness |
| [03 Computer terrace](03%20The%20Bat-Computer%20terrace.md) | L07 carrier (front +Z); `PylonLampW` / `PylonLampE`; globes `#E8DCC8` |
| [04 Vehicle bay](04%20Vehicle%20bay%20-%20tunnel,%20driveway,%20turntable,%20Batmobile.md) | inner-arc strips; turntable ring; whether the turntable rotates |
| [05 Suit vault and penny](05%20Suit%20vault%20and%20trophy%20ledge%20%28the%20penny%29.md) | pod anchors; flood fixture; penny tilted back 12° or more, facing ESE; `PennyCentre` |
| [06 Water](06%20Water%20-%20waterfalls,%20abyss,%20mist,%20drips.md) | fall carriers; mist `LightInfluence` ≥ 0.6; drip emitters per tip, gravity-matched; glossy abyss |
| [08 Gameplay and acceptance](08%20Gameplay,%20tutorial,%20collision,%20performance%20and%20acceptance.md) | L27 retune; `TutorialCard` decision; readability positions on the QA route |

## 14. Acceptance checklist

The lead captures everything in Play; nobody else starts Play. Shots are 1920 × 1080 at FOV 70, from the section 8 positions, saved as `out/accept/07_<view>_<tier>.png`, plus a side-by-side `07_<view>_vs_<ref>.png` with the reference on the left. Measure luma and hue over 9 × 9 px boxes. Log every result, pass or fail, in `RECEIPTS.md` and `SELF_GRADE.md` ([Reference-first creation and visual acceptance](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md)). No claim counts without a screenshot.

**A. Override and restore**
- [ ] There is exactly one Batcave Lighting applier (3.5). The three named scripts were read first, and every backup is named `_pre322`.
- [ ] Inside, every value in 3.1-3.4 reads back exactly (dump them once).
- [ ] Ten Lobby → Batcave → Lobby round trips all end on `LobbyLighting188`'s values. A server change to `Brightness` made while inside is the value restored on exit.
- [ ] During the tutorial's ultimate, the cinematic's lighting is left untouched, and the Batcave look returns about 1 s after it ends. Respawning inside the cave shows no flash. Foreign effects are back after exit.
- [ ] `Lighting.Technology` and `GlobalShadows` are recorded.

**B. Shafts**
- [ ] Seven shafts match 4.1, all share one lean, and each visibly starts inside its sliver.
- [ ] No beam is visible below Y 18 over the deck and turntable, Y 27 over the causeway, or Y 40 over the penny. Dust stays inside the shafts, above Y 18.
- [ ] Every pool lands within 2 studs of its target; S2's pool is beyond the dummies as seen from Spawn.
- [ ] The drift is visible but never in sync; at least one flock-triggered dip is seen.

**C. Lights**
- [ ] A script dump shows 28 or fewer Lights, 5 or fewer shadowed, no Range above 60, and every property matching the 5.1 table.

**D. Readability**
- [ ] The section 7 test passes at all positions, with and without VFX: at least 15 luma on at least 70% of the outline. The evidence images are attached.
- [ ] No avatar carries a Light, a Highlight or a changed material.
- [ ] The distance ladder (3.2) passes, and the final Density is recorded.

**E. Screenshot comparisons (High tier)**
- [ ] **A vs ref4:**
  - the brightest 0.5% of pixels has its centroid at x 0.42-0.58, y 0.20-0.45;
  - peak luma 190-235, with no clipped area over 50 px;
  - frame mean 18-32;
  - a haze box at x 0.55-0.65, y 0.35-0.45 measures hue 220-250°, saturation 15-40%, luma 25-50;
  - the LED lines converge on the alcove.
- [ ] **A2 vs ref1:** the penny is in the left fifth and warm; the falls in the left third are the brightest broad area after the screens; the alcove is centred; the gantry and its downlights are in the right third; the abyss shows S6's glint; copper is the only warm saturated hue.
- [ ] **B vs ref3:** the tunnel arcs are the brightest (150-190, never white), left of centre; the car sits in S4's pool with a rim; the driveway grades light to dark; the waterfall is left of the tunnel; teal and violet differ by 30° of hue or more; stalactites show as silhouettes against the glow.
- [ ] **C vs ref1, left third:** the falls are the brightest; the penny is the most saturated (hue 18-26°, saturation 50-65%, luma 100-150); S6 lies between them; the foreground is 18 luma or below.
- [ ] **D vs ref2:** the pods are the brightest (150-200); the rings are visible; the floods are at 230 or below; reflections show under the pods; the frame mean (35-55) is higher than in A, B and C.
- [ ] **E and F:** in E the deck is the largest bright area; in F every route can be traced by its LEDs.
- [ ] In every pair, the owner can point to each master section 0 must-have that should be visible.

**F. Creepy layer**
- [ ] The first flock comes 25-40 s after entry and crosses a shaft. Over 10 minutes, flocks never overlap, none flies lower than 25 studs above a walkable surface, creep events stay at least 14 s apart, and no drip lands in the fight core.
- [ ] The resting clusters read as silhouettes in view A or F. The failing lamp stays at or under 3 dips per second and never goes fully dark.

**G. Audio**
- [ ] No more than 10 loops, in `Batcave322_Amb`, with one-shots pooled in `Batcave322_Sfx`. At Spawn a punch dominates and the falls read as distant, coming from the left. A06 is silent at Spawn and clear at the turntable.
- [ ] Fades take about 2.5 s on enter and 1.2 s on exit, with no clicks. Ten fast cycles leave no orphaned or doubled loops (Sound counts match).
- [ ] An ultimate ducks the ambience to about 35%, which recovers within 1.5 s. A cinematic killed midway still recovers within 2 s.
- [ ] The reverb choice is recorded, along with the UI listening note. Cold and warm tests are logged separately, and in the cold test the Set A loops start within 1 s. The manifest is complete.

**H. Tiers and I. Performance**
- [ ] View A is captured at all three tiers. On Low, the screen is still the peak and the S1/S2/S4 pools, LEDs and shaft cores all show. The governor steps down and back up without flicker.
- [ ] MicroProfiler: ≤ 0.3 ms at view A, ≤ 0.6 ms during a flock. The deck holds 60 fps at max graphics with six fighters. Views C and F stay within 2 ms of view A, or the halo fallback is applied and recorded.

**J. Owner**
- [ ] The owner sees the four comparison pairs and the first in-game view and says it is eerie, creepy, lit from above, and spot on.

Related: [00 Batcave 322 - master brief](00%20Batcave%20322%20-%20master%20brief.md) · [06 Water](06%20Water%20-%20waterfalls,%20abyss,%20mist,%20drips.md) · [08 Gameplay and acceptance](08%20Gameplay,%20tutorial,%20collision,%20performance%20and%20acceptance.md) · [Gotham City](../Gotham%20City.md) · [Hall of Justice Lobby](../Hall%20of%20Justice%20Lobby.md) · [Tutorial](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Tutorial.md)
