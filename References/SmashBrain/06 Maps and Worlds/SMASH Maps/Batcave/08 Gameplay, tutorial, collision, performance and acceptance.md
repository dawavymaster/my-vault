---
title: "08 Gameplay, tutorial, collision, performance and acceptance"
tags: [maps, batcave, training-grounds, tutorial, collision, performance, accessibility, acceptance, qa]
date: 2026-10-21
status: production-brief
---

> [!warning] Layout revised after the blockout: see master brief section 15. Where coordinates here differ, section 15 and blockout_layout.json win.

# 08 Gameplay, tutorial, collision, performance and acceptance

Related: [Batcave 322 master brief](00%20Batcave%20322%20-%20master%20brief.md) · [Map placement and loading](../Map%20placement%20and%20loading.md) · [Testing](../../../10%20Optimization%20and%20QA/Production%20Guides/Testing.md) · [Training Grounds (T315, retired)](../Training%20Grounds.md)

**Owner:** the integrator, the only builder who touches Studio. **Coordinates:** the master's local system: X east, Y up, -Z north, Training Deck top at **Y 3**. Add `MapOffset (6000, 0, 0)` for world positions.

## 0. Scope and precedence

The other chapters make the Batcave beautiful. This one makes it work: a new player learns to fight, nobody is lost to the abyss, the camera never gets trapped, six fighters hold 60 fps, and every claim has evidence.

**Precedence:**
- The master wins over this chapter; the owner's newest words win over both.
- **Geometry:** this chapter wins.
- **Script behaviour:** `07 Game Design and Combat/SMASH Systems/Tutorial.md` wins. It is being written now with `ServerScriptService.Tutorial321` and `StarterPlayerScripts.TutorialClient321`; link it here once it exists.
- **New anchors:** any anchor Tutorial321 adds goes under `Anchors` with `KeepOnRebuild = true`, is recorded there, and is kept forever.

**Binding rules** ([Rules](../../../99%20Vault%20Administration/Rules/INDEX.md), [Testing](../../../10%20Optimization%20and%20QA/Production%20Guides/Testing.md)):
- **Studio access:** at most two Studio agents. Play is started only by the owner, or by the lead with the owner's explicit go-ahead. During Play, agents make no MCP calls except one `get_studio_state` about every 2 minutes.
- **Saving:** never save or publish. Remind the owner to press Ctrl+S, then Publish.
- **Scripts:** back up edited scripts as `ServerStorage.UltimateBackups/<Name>_pre322`. New instances carry 322. No mid-line `--` comments in Luau. No runtime writes of plugin-only properties.
- **Scans:** every scan is limited to `workspace.TrainingGrounds`.

Vault facts that set numbers below:

| Fact | Value | Source |
|---|---|---|
| Camera | over-the-shoulder, zoom 6.5..11.5, pitch starts at -8° | [Camera and controls](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Camera%20and%20controls.md) |
| Jump | JumpPower 64, so a jump rises about 64² / (2 × 196.2) = **10.4 studs** | same |
| Defence | ParryWindow 0.18 s; F = block | same |
| Plain dash | 16 studs, 0.38 s glide, 2 s cooldown, never deals damage | [Q dash](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Q%20dash.md) |
| Grapple heroes (Batman, Spider-Man…) | never dash; they zip only while the white ZipLedgeAssist circle shows; reach 50 | same |
| Ultimates | Range 60, SplashRadius 17, DestructionRadius 20; caster and target travel to a remote set and back (**HOLD310**) | [Ultimates](../../../01%20Cutscenes/SMASH%20Production/Ultimates%20and%20cutscenes%20system.md), [Sukuna](../../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Sukuna.md) |
| Ultimate activation needs | `InMatch` or `TestPlaying`, `MapReady`, not `InLobby`, round phase unless testing | [Ultimates](../../../01%20Cutscenes/SMASH%20Production/Ultimates%20and%20cutscenes%20system.md) |
| Map edges | visible limits; the newest arena style is a plain ForceField barrier | [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) |

## 1. The Training Deck as a fighting space

### 1.1 Footprint and zones

The deck is one steel slab over the abyss: x -70..70, z -15..85, top Y 3, underside Y 1. Chapter 02 builds it; this chapter decides what may stand on it.

| Zone | x | z | Contents and height limit |
|---|---|---|---|
| **Clean fight zone** | -66..66 | 0..80 | stations (section 2) and flush inlays ≤ 0.08 |
| Perimeter band | the 4 studs inside each railing | | edge LED strip, dull-amber trim 0.3 wide; ≤ 0.3 |
| Junction strip | -70..70 | -15..0 | causeway mouth (x -18..18) and the bridge mouths from chapter 02; lamp posts at the north corners |
| Arrival apron | -30..30 | 60..80 | the Spawn disc |
| Exit bay (a notch in the south edge) | -10..10 | 85..96 | the Zeta tube, up to Y 21 |
| Dash lane | -36..30 | -2..10 | a flush goal ring |

### 1.2 Clean fight zone rules (z 0..80)

- **Allowed:** flush inlays, the dummies, and invisible light carriers high above.
- **Forbidden:** crates, cables, pillars, consoles, grates (moiré, see-through), puddles, stalagmites, low trusses, hanging lamps, text decals, and anything colliding. Clutter belongs in the vault and on the terrace ([Clutter clusters](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Clutter%20clusters%20that%20leave%20movement%20and%20target%20silhouettes%20clear.md)).
- **Vertical:** nothing solid or visible between Y 3.1 and **Y 60** over the deck plus a 12-stud camera margin (x -82..82, z -27..97). Exceptions:
  - railings (to Y 6.5);
  - corner lamp posts at (±68, 3, -13) and (±68, 3, 83) (to Y 14);
  - the Zeta tube (to Y 21);
  - the guard walls;
  - meshless light and VFX carriers.
- **Drips** land only in the perimeter band or off the deck.

### 1.3 Floor readability

- **Plates:** 8 × 8, with seams on x = 0 (pointing at the Bat-Computer) and z = 0. Seams are 0.15 wide and 0.04 deep.
- **Colour:**
  - Clean-zone plates are `#30353D`, one step above the master's `#22262D`; roughness 0.60–0.75, metalness 0.6.
  - The perimeter, bridges and bay stay `#22262D`, so the mat reads as a lighter rectangle edged by a 0.6-wide brushed inlay line.
- **Specular:** no wet look. The only highlights are the two shaft pools, without sparkle ([Dark-map character separation](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Dark-map%20character%20separation%20without%20glowing%20avatars.md)).
- **Screenshot targets** (mean grey of a 20 × 20 px floor sample at max graphics): pools 70–110, the rest of the clean zone 35–60, perimeter 20–40, **nothing above 200**.

### 1.4 Character separation (handed to chapter 07)

Characters never glow ([Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)). Readability comes from motivated light and the haze plane. Roblox caps light `Range` at 60, so any light that reaches the deck hangs at Y 58 or lower, in an invisible carrier. The visible shaft Beams start at ceiling cracks above Y 110.

| Light | Position → aim | Brightness / Angle / Range | Colour | Shadows |
|---|---|---|---|---|
| D1 shaft pool, dummy row | (0, 58, 18) → straight down | ≤ 2.2 / 70 / 60 | `#C9D8FF` | **on**: the only shadowed light over the deck |
| D2 shaft pool, parry pad | (-42, 58, 38) → down | ≤ 2.0 / 45 / 60 | `#C9D8FF` | off |
| R1 rim from the north | (0, 40, -20) → (0, 4, 18) | 1.2 / 50 / 60 | `#C9D8FF` | off |
| F1 soft front fill | (0, 30, 60) → (0, 5, 17) | 0.5 / 60 / 60 | `#FFF1DC`, half saturation | off |

- **Haze plane:** the Atmosphere (`#2A2F4A`) must lift the distance behind a standing torso to grey 30–45 in the canonical cameras (2.8). Nothing behind a dummy's head reads below 12.
- **Active target:** shown by its station disc's cyan ring, never by a Highlight or an emissive body.

### 1.5 Movement clearances

Per [Clearance envelopes](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Clearance%20envelopes%20for%20walking%20turning%20and%20dashing.md):
- **Route width:** main routes ≥ 12 wide; secondary routes (gantry stairs, vault aisles) ≥ 8.
- **Height:** doorways ≥ 10 (vault entrance ≥ 12); headroom off the deck ≥ 10, and ≥ 11 under any overhang you can jump at.
- **Dash run-out:** a full 16-stud dash from anywhere in the clean zone lands on floor or stops at a guard.
- **Dummies:** ≥ 18 apart, each with a clear radius of 8.

### 1.6 Camera space: no low ceiling, no blinding shaft

From [Reserving camera space](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Reserving%20camera%20space%20inside%20detailed%20architecture.md):
- **Default camera:** focus at floor + 4.5, 9-stud zoom, -8° pitch puts the camera at about **(x, 8.75, z + 8.9)** for a player at (x, 3, z) facing north. Zoom reaches 11.5, hence the 12-stud margin.
- **Stalactites over the deck:** tips at Y 60 or higher (dominant spikes at Y 70 or higher). The longest hang over the abyss, framing the view.
- **Light shafts:** Beam Transparency reaches 1 by **Y 35**, so the camera (Y 6–20) is never inside a lit beam. Shaft dust stays above Y 20.
- **Spawn view (C1, 2.8):** no light other than the computer wall within 20° of screen centre. Bloom threshold ≥ 1.2.

## 2. Tutorial stations

The order is fixed by the master's acceptance list:
1. punch 5;
2. moves X/C/V/G;
3. the 5-hit combo;
4. parry;
5. dash;
6. ultimate;
7. exit to the lobby and the PLAY arrow.

The stations form a loop of about 250 studs of walking (around 16 s). Every fight faces north, so the background stays the ref4 composition.

```
                          N (-Z)            causeway mouth x -18..18
 z -15 ┌──────────────────────────┬──────┬──────────────────────────────┐
 z   4 │   DashStart ●═══ dash lane ═══▶ ○ DashGoal (18,3,4)            │  ZipTarget lip (0,12,-38)
       │  (-30,3,4)                                                     │
 z  14 │                    ▲ Dummy2 (0,3,14)                           │
 z  20 │       ▲ Dummy1 (-18,3,20)        ▲ Dummy3 (18,3,20)            │
 z  34 │ ▲ParryDummy(-42,3,34)                     ▲UltimateDummy(42,3,34)
 z  40 │ ( pad r 9 )              ● MovesStand (0,3,40)  ( ultimate ring r 20 )
 z  41 │ ● ParryStand                                                   │
 z  52 │                                           ● UltimateStand (42,3,52)
 z  70 │                     ● Spawn (0,3,70) facing north              │
 z  82 │                     ◙ ExitPortal (0,3,82)  [Zeta tube, bay z 85..96]
 z  85 └────────────────────────────────────────────────────────────────┘
      x -70                                                         x 70
```

### 2.1 Arrival

`Spawn` (0, 3, 70) faces -Z on a flush radius-4 arrival disc with a faint cyan ring.
- **No dummy within 25:** Dummy2 is 56 north.
- **First view:** ref4, with the dummy row on the same axis as the computer glow. The landmark and the first objective pull the eye to one place ([Spawn approaches](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Spawn%20approaches%20that%20reveal%20choices%20before%20exposure.md)).
- **First action:** a short walk to a lit target ([The first actionable moment](../../../07%20Game%20Design%20and%20Combat/Development%20Studies/Player%20onboarding/The%20first%20actionable%20moment.md)).
- **Groups** arriving together are offset to (±4, 3, 67..73).

### 2.2 Punch 5 and the 5-hit combo

- **Target:** `Dummy2` (0, 3, 14) on a flush radius-3 station disc. Its cyan inner line is the "active target" mark.
- **Stand point:** about (0, 3, 18.5).
- **Space:** behind the dummy are 29 studs of empty deck and haze. Hits and misses read cleanly ([Teaching regular attacks and confirmed outcomes](../../../07%20Game%20Design%20and%20Combat/Development%20Studies/Player%20onboarding/Teaching%20regular%20attacks%20and%20confirmed%20outcomes.md)), and the combo's forward steps and push have room.
- **Resets:** Tutorial321 returns dummies to their anchors between steps.
- **Dummies are never Anchored.** The ultimate service treats an anchored target as "disabled", which has broken ultimate tests before.

### 2.3 Moves X, C, V, G

- **Targets:** all three dummies.
- **Stand point:** `MovesStand` (0, 3, 40). From its camera the outer dummies sit 31.9° off-axis, inside the action box. From the punch spot they would be 67° off-axis, off-screen.
- **Ranged moves** fly north into open cave.
- **G** (the only stun or knockdown; [Introducing G](../../../07%20Game%20Design%20and%20Combat/Development%20Studies/Player%20onboarding/Introducing%20G%20without%20teaching%20regular%20stun.md)) knocks dummies north into empty deck. The 18-stud gaps keep neighbours apart.

### 2.4 Parry pad (the telegraphing dummy)

- **Dummy and stand:** `ParryDummy` (-42, 3, 34) faces +Z. `ParryStand` (-42, 3, 41) is 7 studs away.
- **Pad:** a flush radius-9 disc centred (-42, 3, 37.5), in darker `#22262D`.
- **Telegraph** ([Learning defense through readable outcomes](../../../07%20Game%20Design%20and%20Combat/Development%20Studies/Player%20onboarding/Learning%20defense%20through%20readable%20outcomes.md), [Color meaning with redundant labels](../../../11%20UI%20and%20UX/Development%20Studies/UI%20and%20accessibility/Color%20meaning%20with%20redundant%20labels.md)):
  - **Primary cue:** the dummy's real wind-up, never slowed.
  - **Secondary cue:** 24 flush `LEDCyan` segments (`Seg01..Seg24`, each 2.0 × 0.06 × 0.3) at radius 8.5. They **fill clockwise** and shift to dull amber `#C98B2B` as `Telegraph` goes 0 → 1 (set by Tutorial321). It is a shape and colour cue, never blinking.
  - **Light:** one PointLight (≤ 1.0, range 14), off at rest.
- **Background:** behind the dummy is the dark north-west distance. That is why D2 lights this pad.

### 2.5 Dash lane (Q)

- **Layout:** `DashStart` (-30, 3, 4) faces +X. `DashGoal` (18, 3, 4) is a flush radius-3 cyan ring. The 48 studs between them are three plain dashes.
- **The lesson** is a movement problem, never a damage target ([Contextual Q movement instruction](../../../07%20Game%20Design%20and%20Combat/Development%20Studies/Player%20onboarding/Contextual%20Q%20movement%20instruction.md)). The camera faces the turntable and tunnel: the ref3 view.
- **Grapple heroes** zip to `ZipTarget`. Chapter 02 builds it as a ZipLedgeAssist-eligible south lip on the first causeway landing, about **(0, 12, -38)**.
  - **Range:** it is reachable from lane points with |x| ≤ 25.6, since √(x² + 9² + 42²) ≤ 50.
  - **DashStart (52.4 away) is deliberately out of range.** The player walks east until the white circle appears, which teaches the real rule.
  - **Verify** whether ZipLedgeAssist needs a tag on the lip.
  - Visual rock is `CanQuery = false`, so the circle never targets a surface without collision.

### 2.6 Ultimate pad and the HOLD310 return

`UltimateDummy` (42, 3, 34) faces +Z; `UltimateStand` (42, 3, 52) is 18 away. A brushed radius-20 ring marks the **ultimate clear zone** (x 22..62, z 14..54), 8 studs from the railing.

**Rules:**
1. **Splash:** no other target within 24 (SplashRadius 17). Dummy3 is 27.8 away.
2. **Return area:** HOLD310 returns both actors to their marks, so every caster spot within 60 stays open floor with nothing below Y 60. The empty 40 × 40 ring also satisfies legacy in-arena staging boxes (Spider-Man's needed 6 × 7 × 14).
3. **Nothing destructible:**
   - no `CityDestruction` tags ([Destruction](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Destruction.md));
   - never `Dirty179`, never cloned by `resetDirty188`;
   - every map part except the dummies is Anchored.
4. **Hand-offs during the trip:** the zone lighting override does nothing while `Cinematic101Active` is set (`CineSet132` owns the lighting), then re-applies on return. GroundGuard311 ignores characters in a cinematic, because the remote sets sit around Y 1,600–2,200.
5. **Activation** needs `InMatch` or `TestPlaying`, `MapReady` and the round phase. A tutorial player is not in a match, so Tutorial321 must provide a legal path and record it in `07 Game Design and Combat/SMASH Systems/Tutorial.md`.

### 2.7 Several players

The map provides one set of stations. The 140 × 100 deck fits six tutorial players without crowding. If Tutorial321 gives players private dummies, it decides how they share anchor positions. A friend who joins mid-tutorial can always walk the deck and leave by the tube ([Joining friends without losing orientation](../../../07%20Game%20Design%20and%20Combat/Development%20Studies/Player%20onboarding/Joining%20friends%20without%20losing%20orientation.md)).

### 2.8 Objective-UI-safe framing

The objective panel and the HUD take screen space ([Safe areas and combat control reservations](../../../11%20UI%20and%20UX/Development%20Studies/UI%20and%20accessibility/Safe%20areas%20and%20combat%20control%20reservations.md)). Until Tutorial321's layout is final, the map is framed against this reservation map (16:9; x and y are percentages from the top-left):

- **Objective panel** (assumed top-left, Arcade310 style): x 2–34%, y 3–22%. No computer glow, tunnel light or cyan world light behind it; it would merge with the panel's cyan edges.
- **Notifications:** x 70–98%, y 3–25%, with no bright sources behind.
- **Ability bar and health:** y 78–100%, with only floor behind.
- **Action box:** x 25–75%, y 30–72%. The current target sits inside.
- **Landmark band:** x 40–60%, y 22–40%. The computer wall sits here at C1 and C2.

Canonical cameras: estimates for a 70° vertical field of view at the default camera, to be confirmed by screenshots.

| Cam | Player at, facing | Expected framing |
|---|---|---|
| C1 Spawn | (0, 3, 70), -Z | computer wall (≈ 0, 32, -140) at x 50%, y 32%; dummies x 38–62%, y 42–45% |
| C2 Punch | (0, 3, 18.5), -Z | Dummy2 x 50%, y 54%; computer y 30% |
| C3 Moves | (0, 3, 40), -Z | Dummy1 / Dummy3 at x 25% / 75%, y ≈ 46% |
| C4 Parry | (-42, 3, 41), -Z | ParryDummy x 50%, y 53% |
| C5 Dash | (-30, 3, 4), +X | tunnel ring x 35–52%, y 14–44%, just clear of the panel's right edge; Batmobile x 40% |
| C6 Ultimate | (42, 3, 52), -Z | dummy x 50%, y 47%; gantry x 67% |
| C7 Exit | (0, 3, 60), +Z | Zeta tube x 42–58%, y 9–53%, the brightest item in view |

With Tutorial321's real panel rectangle:
1. Capture C1–C7.
2. Overlay the panel rectangle.
3. Confirm each target is inside the action box.
4. Confirm no world light brighter than grey 150 sits behind the panel ([Contrast over metal and moving worlds](../../../11%20UI%20and%20UX/Development%20Studies/UI%20and%20accessibility/Contrast%20over%20metal%20and%20moving%20worlds.md)).

## 3. The anchor contract

`workspace.TrainingGrounds.Anchors` holds invisible Parts that the tutorial reads by name.
- **Part spec:** `Part` 2 × 0.2 × 2, Anchored, CanCollide, CanTouch and CanQuery false, Transparency 1, CastShadow false, attribute `KeepOnRebuild = true`.
- **Position** is the floor point (local Y 3 + MapOffset). **LookVector** is the facing.
- **Placement:** characters go to `anchor.CFrame + Vector3.new(0, 3, 0)` (the R6 root height; Tutorial321 checks larger rigs).
- **anchors.json** follows the T315 convention: ry 0 faces -Z, 180 faces +Z, -90 faces +X.

Local positions below; world = local + (6000, 0, 0).

| Anchor | Local | Facing | Status |
|---|---|---|---|
| `Spawn` | (0, 3, 70) | -Z | required (master) |
| `Dummy1` / `Dummy2` / `Dummy3` | (-18, 3, 20) / (0, 3, 14) / (18, 3, 20) | +Z | required |
| `ExitPortal` | (0, 3, 82) | -Z | required; the tube threshold |
| `MovesStand` | (0, 3, 40) | -Z | proposed |
| `ParryDummy` / `ParryStand` | (-42, 3, 34) / (-42, 3, 41) | +Z / -Z | proposed |
| `DashStart` / `DashGoal` | (-30, 3, 4) / (18, 3, 4) | +X | proposed |
| `ZipTarget` | (0, 12, -38) | +Z | proposed; chapter 02 lip |
| `UltimateDummy` / `UltimateStand` | (42, 3, 34) / (42, 3, 52) | +Z / -Z | proposed |

Tutorial321 may rename or drop the proposed anchors. What it uses goes into `07 Game Design and Combat/SMASH Systems/Tutorial.md`.

**KeepOnRebuild procedure** (every re-import, rebuild or collision regeneration):
1. Move each `TrainingGrounds` descendant with `KeepOnRebuild = true` to `ServerStorage.Rebuild322Hold`, recording `HoldPath` and `HoldCFrame` attributes.
2. Rebuild.
3. Restore every held instance to its recorded path and CFrame, then empty the hold.
4. Run the check below. It must return all OK before anything else is touched.

```lua
local map = workspace:FindFirstChild("TrainingGrounds")
local off = map and map:GetAttribute("MapOffset") or Vector3.new(6000, 0, 0)
local want = {
	Spawn = {Vector3.new(0, 3, 70), Vector3.new(0, 0, -1)},
	Dummy1 = {Vector3.new(-18, 3, 20), Vector3.new(0, 0, 1)},
	Dummy2 = {Vector3.new(0, 3, 14), Vector3.new(0, 0, 1)},
	Dummy3 = {Vector3.new(18, 3, 20), Vector3.new(0, 0, 1)},
	ExitPortal = {Vector3.new(0, 3, 82), Vector3.new(0, 0, -1)},
}
local folder = map and map:FindFirstChild("Anchors")
local out = {}
for name, w in pairs(want) do
	local p = folder and folder:FindFirstChild(name)
	if not p then
		table.insert(out, name .. " MISSING")
	else
		local dp = (p.Position - (w[1] + off)).Magnitude
		local dl = p.CFrame.LookVector:Dot(w[2])
		local ok = dp < 0.05 and dl > 0.999 and p.Anchored and not p.CanCollide
			and p.Transparency == 1 and p:GetAttribute("KeepOnRebuild") == true
		table.insert(out, string.format("%s %s dPos=%.3f look=%.4f", name, ok and "OK" or "FAIL", dp, dl))
	end
end
return table.concat(out, "\n")
```

## 4. The exit Zeta tube and the lobby TrainingPortal

### 4.1 The Zeta tube

The exit is a **Zeta-tube teleporter**, built from the suit-pod kit (chapter 05: `GlassPod`, `SteelBrushed`, `LEDCyan`), so it shares ref2's engineering.

**Why not a lift:** a lift is the classic Batcave idiom, but it rises into darkness towards a place the player never sees. A teleport is what really happens.

- **Body:** a half-open cylinder centred (0, 3, 88) in the exit bay. Inner radius 6; the front 160° is open towards -Z, with its threshold at z 82 (`ExitPortal`).
- **Shell:** the back 200°, outer radius 7, steel ribs with four lit glass panels.
- **Height:** clear Y 3..19; a dark cap to Y 21 with a cyan underside ring (ref2).
- **Floor:** a radius-5 glass disc floating 0.06 above the deck. **No step.**
- **States:**
  - Idle: ring at 40%.
  - Active: ring at 100%, an inner Beam (Transparency ≥ 0.7), and a PointLight `#38D2FF` (≤ 1.2, range 18).
- **Trigger:** `ExitTube322.Trigger`, 8 × 8 × 6 centred (0, 7, 89), CanTouch only.
- **Budget:** ≤ 6k triangles and ≤ 30 motes (off on Low).
- **Railings** on the bay's outer edges.

**Behaviour.** Tutorial321 owns the logic; the map provides the parts and `State = "Idle" | "Active"`.
- **Always usable:** skipping is legitimate ([Skipping and resuming instruction safely](../../../07%20Game%20Design%20and%20Combat/Development%20Studies/Player%20onboarding/Skipping%20and%20resuming%20instruction%20safely.md)).
- **Hold to leave:** the player holds **1.0 s** inside the trigger while the ring fills, so backing away from Spawn never exits by accident.
- **Teleport:** a 0.35 s fade to navy, never a white flash. Nobody inside a cinematic can trigger it.
- **Fallback:** if Tutorial321 skips the tube, a minimal `ServerScriptService.ExitTube322` does exactly this.

### 4.2 The lobby TrainingPortal

The lobby portal is the T315 frame in the Hall of Legends north wall, at **(92.5, 6, 445.65), ry 0**, front facing +Z ([Training Grounds](../Training%20Grounds.md)). Verify the live instance's name and path and record them in `07 Game Design and Combat/SMASH Systems/Tutorial.md`.

- **Inbound:** to `Anchors.Spawn` facing north, behind a 0.35 s fade. Refused while the player is `InMatch`, in a duel or in a cinematic.
- **Outbound:** the tube returns the player to about **(92.5, 6, 452) facing +Z**. That is 6.35 in front of the portal (no re-trigger), facing the hall and PLAY ([Teaching PLAY readiness and map voting](../../../07%20Game%20Design%20and%20Combat/Development%20Studies/Player%20onboarding/Teaching%20PLAY%20readiness%20and%20map%20voting.md)). Add an invisible `TrainingReturn322` anchor there if Tutorial321 has none.
- **Optional restyle:** only the energy surface may change (navy, a thin cyan rim, a Figma bat glyph). The frame and the rest of the lobby stay as they are.

## 5. Void safety

### 5.1 Edges

Every abyss edge has a **visible** limit. Invisible collision sits only **in the plane of** a visible railing or rock lip, never in open air ([Energy barrier walls and ceiling as one readable boundary](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Energy%20barrier%20walls%20and%20ceiling%20as%20one%20readable%20boundary.md)).

| Edge | Visible | Collision | Leave on purpose? |
|---|---|---|---|
| Deck perimeter and exit bay | railing 3.5 + cyan LED base + amber trim | **guard wall Y 3..15**, 0.4 thick, in the railing's inner plane; openings only at the bridge mouths, exactly bridge-wide | **No.** 12 studs beats the 10.4 jump and knockback, so new players and dummies never fall |
| Bridges, causeway, stairs, terrace, penny ledge, turntable rim, driveway | railings (rock lip plus railing on the ledge) | rail wall to walking surface + 4.5, following slopes | yes; GroundGuard returns them |
| Gantry levels 27 and 51 | railing | + 6 | yes |

- **Bridge mouths:** guard walls turn the corner into the bridge rail walls with 0.5 overlap. No mouth gap exceeds 0.2.
- **Visibility fallback:** if the owner wants the deck limit itself visible, add a faint ForceField curtain from Y 6.5 to Y 15 (cyan, Transparency 0.85). This is section 12, question 1.

### 5.2 GroundGuard311 on this map

The integrator **reads GroundGuard311** before acceptance and records how it detects the void and where it returns players. The required behaviour:

- **Catch plane:** local **Y -20**. That is 23 below the deck (about 0.5 s of visible fall), well above the abyss water at -85, and below every walkable surface.
- **Abyss water and rock:** no collision, no query, no touch, so no body comes to rest above the plane.
- **Return:** `Anchors.Spawn` + (0, 3, 0), velocity zeroed, facing -Z, behind a 0.3 s fade. The tutorial step is kept.
- **Exempt:** anyone in a cinematic or on the HOLD310 trip.

If GroundGuard311 uses one global threshold that does not fit, use a per-map attribute (`VoidY = -20`) if it supports one. Otherwise propose the smallest change, with backup `GroundGuard311_pre322`, and get approval before editing.

### 5.3 Respawn

A player who dies on the deck respawns at `Anchors.Spawn` with the tutorial step kept. Verify which system owns this (Tutorial321, UniverseRounds or a SpawnLocation) and record it.

## 6. Collision proxies

### 6.1 Conventions for every zone

Collision is a simple separate world that follows the art ([Physics collision fidelity as a contract](../../../10%20Optimization%20and%20QA/Development%20Studies/Performance/Physics%20collision%20fidelity%20as%20a%20contract.md), [Collision proxies that respect visible openings](../../../05%20Models%20and%20Materials/Development%20Studies/Modeling%20and%20materials/Collision%20proxies%20that%20respect%20visible%20openings.md)).

- **Source:** each Blender group writes `collision.json` in the T315 format, `{"space": "Batcave local; add MapOffset", "boxes": [{name, centre, size, ry, pitch}]}`, with optional `shape` (box or cylinder), `material` and `kind` (floor, wall, ramp, guard, block).
- **Studio collision Parts** (`Collision322/C322_<Zone>_<Thing>_<n>`):
  - Anchored, CanCollide, CanQuery, Transparency 1, CanTouch and CastShadow off.
  - **Material** matches the surface (Metal, Slate, Concrete, Glass), so `Humanoid.FloorMaterial` plays the right footsteps.
- **Visual MeshParts:** CanCollide, CanTouch and **CanQuery** false, CollisionFidelity Box (set by the importer), Anchored. Zip assist, combat queries and floor rays therefore see only the clean collision world.
- **No snag edges:**
  - Meeting floor boxes have identical tops (± 0.005) and overlap by 0.5.
  - Every touchable edge is either flush or a wall at least 2 high; never a 0.05–2 lip.
- **Stair ramps:**
  - The top plane sits 0.05 below the tread nosings; thickness 1.
  - Pitch is 32.0° for the 1 / 1.6 stair.
  - The ramp runs 0.5 under each landing and stays 0..0.05 below the landing top.
- **Doorways:** the collision jambs sit 0.25 outside the visible ones, and the collision head 0.25 above. A proxy never seals a visible opening.
- **Rock within 12 of a walkway** (below floor + 20) gets a blocking box 0.5 inside the art. It stops players, and it also stops the camera from passing through `CanQuery = false` rock into the back-faces.
- **Moving visuals carry no collision:** the turntable collision stays a static cylinder.

### 6.2 Per-zone proxies

| Zone | Proxies |
|---|---|
| Deck | `C322_Deck_Main` centre (0, 2, 35), size (140, 2, 100); `C322_Deck_Bay` centre (0, 2, 90.5), size (20, 2, 11); guard walls (5.1) |
| Exit tube | six rib boxes Y 3..21; the cap as a 30° sloped block (no perching) |
| Causeway | bridge, landing and ramp boxes; the `ZipTarget` lip is a clean 90° edge |
| Terrace (Y 21) | floor 90 × 2 × 40; alcove rock blocks; console and chair boxes; a block 0.5 in front of the screens |
| Gantry | a floor per level (Y 3, 27, 51); bracing only where it crosses a walkway |
| Turntable | a vertical Cylinder Part, Size (2, 52, 52), centre (115, 2, -35); Batmobile body + cockpit boxes (truth size from 04) |
| Driveway | a rotated box per segment; slopes over 35° flagged; a block wall 30 studs into the tunnel |
| Vault | floor, walls, a Cylinder per pod (radius + 0.1), workbench and board boxes |
| Penny side | bridge, ramps, a Y 15 ledge floor, rock-lip blocks, a rotated penny box |
| Stalagmites | one box per base, to floor + 8 |
| Water, mist, beams | nothing |

### 6.3 Automated sweeps (Edit mode, after every collision change)

1. **Holes and lips:** cast a ray down every 1 stud over each walkable footprint (collision.json `floor` and `ramp` boxes). Target **0 holes, 0 unexpected lips**.
2. **Edges:** from 1 stud inside each walkable edge, cast outward at floor + 1 and floor + 4. Each ray must hit a guard within 1.5, except at mouths. Target **0 unguarded edges**.
3. **Headroom:** cast up 12 from every walkable cell; a hit closer than 10 fails. Over the deck, cast to Y 60; any hit is a camera intrusion.
4. **Openings:** cast a 4 × 5 ray grid through every doorway that chapters 02, 03 and 05 list. Target **0 sealed openings**.

**How to run them:** `workspace:Raycast` grids with `RaycastParams` set to Include `Collision322` only. The deck alone is 14,000 rays, which is fine in one Edit-mode call.

List every intended art-versus-collision difference in `out/collision_notes.md`.

### 6.4 Walking every route

The owner (or the lead with his go-ahead) walks each route in Play: forward, diagonally, then sideways near edges, dashing every 20 studs and jumping at landings. Log the **first obstructing feature** with its position ([World acceptance routes](../../../14%20Studio%20Production/Knowledge/Development/World%20design/World%20acceptance%20routes%20before%20a%20detailed%20art%20sign-off.md)).

- **R1 Main:** Spawn → stations → lane → causeway → both stair runs → terrace. Dash on the stairs; Batman zips from the lane.
- **R2 West:** West Wing Bridge → the penny ledge loop.
- **R3 East:** around the turntable and the Batmobile → driveway to the tunnel mouth (Y 40) and back. Check the camera on the slope and dash downhill.
- **R4 Gantry:** Y 3 → 27 → 51 → back. Check landing and exit space ([Vertical routes](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Vertical%20routes%20need%20readable%20landing%20and%20exit%20space.md)).
- **R5 Vault:** pod row and workbench. Dash sideways through the doorway.
- **R6 Perimeter:** body against the deck railing all the way round, zoom 11.5.
- **R7 Exit:** into the tube from each station; hold for 1.0 s, and cancel once.
- **R8 Jumps:** 10 points on the deck railings, where you can never get over; the causeway and gantry railings, where you can only on purpose.
- **R9 Falls:** deliberate falls at the causeway, gantry 27 and the penny ledge. Back at Spawn within 1.5 s, with the step kept.

**R6 camera check:** a CanCollide part is always queryable, so if CityShoulderCamera ray-tests for occlusion it will hit the invisible guards. If it pops in, record it and propose a camera filter as a separate approved change.

## 7. Streaming and loading

### 7.1 Persistent

`workspace.TrainingGrounds.ModelStreamingMode = Persistent`, like every pre-placed map ([Map placement and loading](../Map%20placement%20and%20loading.md)), honouring the complete-world rule ([Streaming research under the complete-world preference](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Streaming%20research%20under%20the%20complete-world%20preference.md)).

`PersistentPerPlayer` stays a researched option only: it breaks the owner's preference and "map is there" assumptions ([Streaming readiness and distant arenas](../../../10%20Optimization%20and%20QA/Development%20Studies/Performance/Streaming%20readiness%20and%20distant%20arenas.md)).

**Present is not downloaded.** Every walkable surface is a primitive Part with no asset behind it, so the floor is solid as soon as the model replicates, even while a MeshPart is still invisible.

### 7.2 WorldReady320

The loading screen's world-ready phase, **WorldReady320**, must cover `TrainingGrounds`. Read the newest loading-screen script in `ReplicatedFirst`, confirm how it decides "ready", and record it in [Loading screen](../../../11%20UI%20and%20UX/SMASH%20Production/Loading%20screen.md). The Batcave's condition:

1. **Presence:** `Collision322` has `CollisionCount322` children (a map attribute), and every anchor exists.
2. **Deck-critical content:** `ContentProvider:PreloadAsync` on about 30 ids listed in the map attribute `Preload322`, capped at **20 s**. The ids cover the deck plates and their maps, the inlays, the tube, the screen art, and the rock that fills C1.
3. **Everything else** loads in the background and never blocks.

**Who waits on it:** a **new player** routed into the tutorial blocks on steps 1 and 2, because the Batcave is their first world. A returning player blocks only on step 1. Tutorial321 decides who is new, and WorldReady320 reads the same fact. Otherwise a newcomer's first view is a grey cave with popping meshes ([Cold and warm load comparisons](../../../10%20Optimization%20and%20QA/Development%20Studies/Performance/Cold%20and%20warm%20load%20comparisons.md)).

### 7.3 Asset count and load time

**Cost model.** Every unique mesh and every texture image is one download, and the loading screen fetches in 10 lanes of 40, so total bytes drive the time. Keep the bytes down:
- Repeated stalactites and railing modules share MeshIds: about 150 or fewer unique meshes within the 260 MeshParts.
- Non-metal sets skip the metalness map (about 30 images saved).
- Small props use 512² maps.

**Targets** (cold and warm recorded separately, never averaged):
- **Cold** (a second device or a fresh Windows profile): the Batcave adds **≤ 6 s** to world-ready.
- **Warm:** ≤ 1 s.
- **New player, cold:** ≤ 25 s from join to first control.
- **A blocked non-critical asset:** the screen still finishes at the 20 s cap.

## 8. Performance budgets, measurement and quality tiers

### 8.1 Budgets

The master's whole-map budgets apply. These rows add deck limits that keep headroom for combat VFX ([Render cost versus visual complexity](../../../10%20Optimization%20and%20QA/Development%20Studies/Performance/Render%20cost%20versus%20visual%20complexity.md), [Transparency overlap investigation](../../../10%20Optimization%20and%20QA/Development%20Studies/Performance/Transparency%20overlap%20investigation.md)).

| Metric (scenario) | Budget |
|---|---|
| Frame time p95, S2, Graphics 10, owner's PC, 1080p | **≤ 16.7 ms** |
| Frame time p99, S2 | ≤ 22 ms |
| Worst frame, S2, outside the HOLD310 frames | ≤ 50 ms |
| HOLD310 return spike, S3 | ≤ 100 ms, never repeating; MicroProfiler dump kept |
| Idle p95, S0 | ≤ 12 ms |
| Client memory, deck minus lobby (camera never saw the cave), S0 | ≤ 350 MB; GraphicsTexture ≤ 160; GraphicsMeshParts ≤ 90 |
| Server memory delta | ≤ 150 MB |
| Lights | ≤ 28, ≤ 5 shadowed; **≤ 10 touching the deck, ≤ 1 shadowed** (D1) |
| Emitters | ≤ 40; estimated live (Rate × max Lifetime) ≤ 2,500 High, ≤ 1,250 Low; **≤ 300 inside the deck camera envelope** |
| Beams | ≤ 60; ≤ 30 visible from C1 |
| Translucent layers over the action box at C1 (haze excluded) | ≤ 3 |
| Looping sounds | ≤ 14; ≤ 6 audible at Spawn |

The lobby baseline is approximate (textures load when first seen); say so in the report.

### 8.2 Measuring

Record the device, graphics level, resolution, camera direction, player count, and cold or warm ([Frame pacing and tail latency](../../../10%20Optimization%20and%20QA/Development%20Studies/Performance/Frame%20pacing%20and%20tail%20latency.md)).

**Instruments:**
- Ctrl+Shift+F1 (stats overlay);
- Ctrl+F6 (MicroProfiler; dump every spike over 33 ms);
- F9 (Developer Console memory, client and server);
- Shift+F2 (render stats);
- an Edit-mode census over `TrainingGrounds`: Lights (shadowed separately), looped Sounds, emitters (Rate × Lifetime.Max summed), Beams and MeshParts.

**Scenarios** (Play, owner-started, in a test copy where possible):
- **S0:** Spawn, C1 view, 30 s idle.
- **S1:** a full tutorial.
- **S2:** 1 human + 5 owner-spawned NPCs (AdminNPC155) fighting at the dummy row with X/C/V/G and Q, plus the 3 dummies, 60 s.
- **S3:** one ultimate out and back.
- **S4:** walking R1 and R3.
- **S5:** S2 at Graphics 5 and at Graphics 1.

**Frame-time sampler:** the temporary `StarterPlayerScripts.ZZPerf322`, deleted after the run ([Testing](../../../10%20Optimization%20and%20QA/Production%20Guides/Testing.md)). Results go to `out/acceptance/perf_322.json`.

```lua
local RunService = game:GetService("RunService")
local Stats = game:GetService("Stats")
local tag = Enum.DeveloperMemoryTag
local samples, t0 = {}, os.clock()
local conn
conn = RunService.RenderStepped:Connect(function(dt)
	table.insert(samples, dt * 1000)
	if os.clock() - t0 < 60 then
		return
	end
	conn:Disconnect()
	table.sort(samples)
	local function pct(p)
		return samples[math.max(1, math.floor(#samples * p))]
	end
	print(string.format("ZZPerf322 n=%d p50=%.2f p95=%.2f p99=%.2f max=%.2f mem=%.0f tex=%.0f mesh=%.0f",
		#samples, pct(0.5), pct(0.95), pct(0.99), samples[#samples],
		Stats:GetTotalMemoryUsageMb(),
		Stats:GetMemoryUsageMbForTag(tag.GraphicsTexture),
		Stats:GetMemoryUsageMbForTag(tag.GraphicsMeshParts)))
end)
```

**If a budget fails:** park one group at a time in a test copy (rock, water FX, beams) and re-measure before cutting. Fewer triangles do not prove the bottleneck moved.

### 8.3 Quality tiers

Decoration goes before information ([Graceful visual quality tiers](../../../10%20Optimization%20and%20QA/Development%20Studies/Performance/Graceful%20visual%20quality%20tiers.md)).

**Tier selection:** chapter 07's controller reads `UserGameSettings.SavedQualityLevel` and the Low-effects setting (verify its name in `MenuRemaster310`) on arrival and on change. **Automatic counts as High**; add a frame-time watchdog only if low-end Automatic players measure over budget.

| Feature | High (Q 8–10, Automatic) | Medium (Q 4–7) | Low (Q 1–3 or Low effects) |
|---|---|---|---|
| D1, D2, R1, F1, lamp posts; station rings, telegraph, tube, edge LEDs; computer glow; Atmosphere | full | full | full (**protected**) |
| Waterfall Beam layers | 3 | 2 | 1 |
| Spray and mist particles | 100% | 75% | 50% |
| Shaft dust | on | 60% | off |
| Drips, bats, tube motes | on | on | off |
| Abyss ripple | scrolling | scrolling | static |

Server gameplay is identical in every tier.

## 9. Accessibility

Specific, honest accommodations ([Accessibility choices before overload](../../../07%20Game%20Design%20and%20Combat/Development%20Studies/Player%20onboarding/Accessibility%20choices%20before%20overload.md)):
- **Readability:** 1.3, 1.4 and 2.8.
- **No world text:** every marking is a glyph, so nothing needs reading or translating ([Language-light instruction](../../../07%20Game%20Design%20and%20Combat/Development%20Studies/Player%20onboarding/Language-light%20instruction%20with%20precise%20meaning.md)).
- **Never colour-only:** the telegraph and the tube ring fill in shape; the target disc changes brightness as well as hue.
- **ReducedFlashes:**
  - No lamp within 80 studs of the deck ever flickers, and distant flicker stops under ReducedFlashes.
  - Screens never blink faster than 1 Hz, and not at all under ReducedFlashes.
  - Bats never cross the deck's shaft pools under ReducedFlashes (a strobing shadow). Flocks are at least 90 s apart in any mode.
  - Every map transition is a fade.
- **Reduced motion:** the environment never moves the camera (no waterfall rumble, no ambient sway) ([Reduced motion with equivalent information](../../../11%20UI%20and%20UX/Development%20Studies/UI%20and%20accessibility/Reduced%20motion%20with%20equivalent%20information.md)).
- **Sound:** every tutorial cue on the map is visual. With sound on, the loudest environment loop at Spawn sits clearly under a punch impact (chapter 07 mixes it; C4 checks it).
- **Known gap:** settings are player attributes and are not saved between sessions. This map does not fix that; it goes to Open issues and is not claimed.

## 10. Acceptance test plan

**How the plan works:**
- **Evidence:** `Blender/Batcave322/out/acceptance/`; vault stills in `SmashBrain/06 Maps and Worlds/SMASH Maps/Media/Batcave 322/`.
- **Re-runs:** a fixed failure re-runs its item and the items next to it. For example, a collision fix re-runs B4–B6 and that zone's route.
- **Scope:** every claim states its method and scope. A harness pass is not visual approval, and an Edit still is not Play behaviour ([Reference-first creation and visual acceptance](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md)).

### Stage A: Blender outputs, before import

- **A1 Z-fight:** `blender -b --factory-startup --python Blender/HoJ187/zfight_check.py -- <every fbx> out=out/zfight_report.json`, run per FBX and on the merged import set.
  - Pass: **ZFIGHT 0, NEAR 0**. BACK is counted but does not fail.
  - The file / tris / ZFIGHT / NEAR / BACK table goes in `ACCEPTANCE.md`.
- **A2 Budgets:** the manifests show ≤ 650k triangles, ≤ 260 MeshParts, each object < 10k (< 20k for shell chunks and the Batmobile).
- **A3 Collision:** collision.json covers every walkable footprint with no 0.05–2 lips.
- **A4 Anchors:** anchors.json matches section 3.
- **A5 Blockout:** the lead approves the blockout before detail starts.
- **A6 Records:** `RECEIPTS.md` and an honest `SELF_GRADE.md` exist.

### Stage B: Studio Edit mode (integrator, at most 2 agents)

- **B1 Structure:** `Visual322`, `Collision322`, `Anchors`, the light, FX and audio folders, `ExitTube322`, `MapOffset (6000, 0, 0)` and Persistent are all present.
- **B2–B6 Checks:** the anchor check returns all OK; the census is within 8.1; the sweeps report 0 holes, 0 lips, 0 unguarded edges, 0 low ceilings and 0 camera intrusions.
- **B7 Property audit:**
  - no visual part has CanCollide, CanQuery or CanTouch true;
  - no collision part has Transparency below 1;
  - no unanchored map part except the dummies.
- **B8 Studio z-fight:** every visible face of the parts the integrator made (inlays, decal carriers, the tube disc) is ≥ 0.05 from any parallel face it overlaps.
- **B9 Edit captures:** the four master sight lines and C1–C7. Batcave lighting is applied and restored **in the same call**.

### Stage C: Play (started by the owner)

- **C1 Routes:** R1–R9 show no snag, hole or camera trap.
- **C2–C4 Tutorial runs**, each from punch 5 to the PLAY arrow, with every target framed per 2.8:
  - **C2:** a plain-dash hero (Iron Man).
  - **C3:** Batman. The circle appears only on the lane at \|x\| ≤ 25, and the zip works.
  - **C4:** a "move" hero (Naruto) with ReducedFlashes on and Graphics 1. Nothing flashes.
- **C5 Skip:** leave by the tube at step 2, then re-enter by the portal. The state stays coherent and no controls are captured.
- **C6 Falls (R9) and C7 Death:** back at Spawn within 1.5 s with the step kept.
- **C8 Ultimate:** both actors return to their marks; camera, HUD and Batcave lighting are restored; no GroundGuard firing.
- **C9 Performance:** S0–S5 pass every row of 8.1.
- **C10 Sight lines:** Play captures (particles animate only in Play) of the four master views and C1–C7, at Graphics 10 and 1, scored with the rubric below.
- **C11 Load:** cold and warm times meet 7.3.

**C10 rubric.** Each reference sits beside its screenshot at the same aspect. A pass means every must-have is present and within about 10% of screen of its reference position:

| View | Ref | Must-haves |
|---|---|---|
| Spawn (0, 8.5, 70), north | ref4, ref1 centre | computer glow brightest at x 50–60%, y 28–38%; stairs leading to it (x 40–55%, y 55–90%); platforms left and right; violet-blue haze; dark rock in the bottom corners |
| (65, 8.5, 0), east | ref3 | tunnel ring centre at about x 30–35%, y 30–40%, with concentric segments; the driveway falling towards the viewer; the top-lit Batmobile at its foot; a waterfall left of the ring; heavy stalactites on top |
| (-65, 8.5, 20), north-west | ref1 left third | the copper penny middle-left, the only warm hero colour; waterfalls behind; slab platforms with cyan-LED stairs |
| (90, 8.5, 60), south-east | ref2 | pods across x 25–90% with cyan rings and lit interiors; gadget boards; workbench; trusses with twin floods; a foreground railing |

Readability, at C1–C6:
- A black-costume hero beside each dummy reads by silhouette at a glance.
- Floor greys are within 1.3.
- Nothing clips to white.

### Stage D: owner review

**Packet**, in `Maps/Media/Batcave 322/`:
- the four reference pairs;
- C1–C7;
- the performance and zfight tables;
- a 60–90 s capture of a full tutorial run.

**Then:**
1. The owner plays it himself; his own playtest is the reliable check ([Testing](../../../10%20Optimization%20and%20QA/Production%20Guides/Testing.md)).
2. Ask him the section 12 questions.
3. **Done** means he says it is spot on. Record his words verbatim, with the date.

### Stage E: close-out

1. Every failed or skipped item goes to [Open issues](../../../99%20Vault%20Administration/History/Open%20issues.md) with its next check.
2. Remind the owner: Ctrl+S, then Publish.

## 11. Vault records to write

- **New `06 Maps and Worlds/SMASH Maps/Batcave 322.md`:** the as-built record in the style of [Training Grounds](../Training%20Grounds.md): layout, anchors, collision, GroundGuard311 findings, the WorldReady320 condition, measured performance, files, gaps.
- **[Maps index](../INDEX.md):** replace the T315 row with Batcave 322 (`TrainingGrounds`, X +6000, portal from the Hall of Legends).
- **[Training Grounds](../Training%20Grounds.md):** add a banner, "Retired 2026-10-21, replaced by Batcave 322". The history stays.
- **[Map placement and loading](../Map%20placement%20and%20loading.md):** add the missing row: `TrainingGrounds`, (6000, 0, 0), Persistent, never reset.
- **[Loading screen](../../../11%20UI%20and%20UX/SMASH%20Production/Loading%20screen.md):** WorldReady320 and the condition from 7.2.
- **`07 Game Design and Combat/SMASH Systems/Tutorial.md`** (the tutorial builder's note): a link to section 3, the final anchors, the ultimate activation path, the respawn owner.
- **[Testing](../../../10%20Optimization%20and%20QA/Production%20Guides/Testing.md):** a "Map acceptance sweeps (322)" section with the sweeps, the census and ZZPerf322.
- **[Timeline](../../../99%20Vault%20Administration/History/Timeline.md):** a dated entry.
- **[Open issues](../../../99%20Vault%20Administration/History/Open%20issues.md):** every unverified item.
- **`Blender/Batcave322/out/`:** `RECEIPTS.md`, `SELF_GRADE.md`, `ACCEPTANCE.md`, `zfight_report.json`, `collision_notes.md` and `acceptance/`.

## 12. Owner decisions and cross-chapter requests

**Ask the owner** (defaults first):
1. **Deck edge:** railing with an invisible guard to Y 15 (default), or a faint ForceField curtain above the railing?
2. **Exit:** the Zeta tube (default), or a Batcave lift?
3. **Lobby portal:** leave its surface as it is (default), or restyle the energy surface for the Batcave?
4. **Falls elsewhere:** off the deck, players can jump railings on purpose and are returned to Spawn (default). Or should every platform get a full guard?

**Requests to the other chapters:**
- **01:** spike tips over the deck at Y 60 or higher; rock blocking boxes near walkways; inward normals.
- **02:** the 1.1 sizes; flush inlays; bridge mouth widths; the zip lip at (0, 12, -38); ramps per 6.1.
- **03:** the screen wall centred about (0, 32, -140); no fast blinking.
- **04:** static turntable collision; steep slopes flagged; tunnel lights below clipping.
- **05:** the Zeta tube; guarded ledge edges.
- **06:** no drips in the clean zone; mist above Y 20 over the deck; abyss with no collision and no queries.
- **07:** D1, D2, R1 and F1; Beams faded by Y 35; the `Cinematic101Active` hand-off; the section 9 rules; the 8.3 tiers.
