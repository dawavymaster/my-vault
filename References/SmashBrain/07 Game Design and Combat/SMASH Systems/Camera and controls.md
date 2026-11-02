---
title: Camera and controls
tags: [camera, controls, input]
---
# Camera and controls

## For players
Over-the-shoulder third-person camera with zoom. Holding RMB in the lobby looks around. The on-screen help line changes with the hero type.

## Where
- `StarterPlayerScripts.CityShoulderCamera` (LocalScript, 161 lines).
- `ReplicatedStorage.CityCharacterSystem` (`Config` module, `MovementRequest` remote).
- `ServerScriptService.CityCharacterController`: server movement and speed.
- `StarterPlayerScripts.CityDirectionalAnimation`: R6 animation controller.
- Arena combat keys: `ReplicatedStorage.SpiderCombat.Config`.

## How it works
- Tracks yaw and pitch (pitch starts at -8 degrees). Zoom is clamped to 6.5 to 11.5 studs, starting from `C.CameraDistance`.
- Listens on `SpiderCombat.FX` for `HeavyImpact` and `SniperRecoil` to add camera shake and recoil.
- Build 188: while the lobby UI frees the mouse (`LobbyUI171`), holding RMB looks around, unless a menu, the hero menu or spectating is active.
- 192 (2026-10-10): RMB look also works in matches whenever the mouse is free (camera unlocked with CTRL), not only in the lobby. Backup: CityShoulderCamera_pre192.
- `Humanoid.AutoRotate` is on when the player is admin-controlled, when `CameraLocked172` is false, in the lobby (`InLobby`), or while the lobby UI is open.
- Help lines:
  - Deathstroke: "M1 Fire, RMB Scope, Q Dash, V Switch weapon".
  - Superman: "SHIFT Fly faster, SPACE Jump, Q Dash".
  - Default: "M1 Attack, F Block, SHIFT Sprint, SPACE Jump, X/C/V/G Abilities, Q Dash".
- 191 (2026-10-10): RMB abilities removed; the special is a 2 s [Q dash](Q%20dash.md).

## Key tunables (SpiderCombat.Config)
JumpPower 64, JumpCooldown 0.45, PunchDamage 12, PunchCooldown 0.42, ParryWindow 0.18, BlockMeleeDamageMultiplier 0.4. Zoom 6.5 to 11.5.

Related: [Q dash](Q%20dash.md), [Movement and speed tiers](Movement%20and%20speed%20tiers.md), [Menus and UI](../../11%20UI%20and%20UX/SMASH%20Production/Menus%20and%20UI.md), [Game overview](INDEX.md)


## Crosshair hit confirmation — 2026-10-11 (198)
- Existing split-circle crosshair retained. HitFeedback198 listens to server Damage confirmations and adds four warm-white, dark-outlined diagonal strokes (7x2px), radius 18 → 14px over 90ms; holds opacity 60ms and fades by 260ms.
- Uses one reusable four-stroke group under CityCombatHUD.Crosshair; rapid hits restart it. Hidden crosshair, menus/cinematics/scoping and respawn suppress/reset it. Existing damage-number popup retained; removed its old tiny 180ms marker creation to avoid duplicates.
- Confirmed in Studio: 26 visible marker frames across three rapid hits, exactly four strokes, hidden afterward. No marker for ForceField rejection. Figma reference: [Hit feedback 198](https://www.figma.com/design/blDbLDPmg9K9ps3ry86QF2?node-id=46-98). Local reference/source/report: outputs/hit-feedback198/.
- Backup: UltimateBackups.SpiderClient_preHitFeedback198_20261011. New LocalScript HitFeedback198. No save/publish.
