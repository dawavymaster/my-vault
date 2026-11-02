> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Humanoid States

> [!success] Checked 2026-10-22
> [HumanoidStateType](https://create.roblox.com/docs/reference/engine/enums/HumanoidStateType).

`GetState`, `ChangeState`, and `StateChanged` use this enum. Change a player's humanoid from a `LocalScript` on that player's client. Some states only work when the owning process sets them. The page's example is `Dead`.

The page publishes these items. It does not publish values 9 or 17.

- `FallingDown` (0) — tripped, and will try to get up in a few moments.
- `Ragdoll` (1) — deprecated. A fast object hit the humanoid. It can recover. Enter and leave it only with `ChangeState`.
- `GettingUp` (2) — standing back up after `FallingDown` or `Ragdoll`.
- `Jumping` (3) — just jumped. See `Humanoid.Jump`. It lasts briefly, then normally becomes `Landed` on the ground or `Freefall` in the air.
- `Swimming` (4) — swimming in Terrain water.
- `Freefall` (5) — in the air after a jump or a ledge.
- `Flying` (6) — the humanoid is not animated, as with `PlatformStand`. It lasts as long as the player flies.
- `Landed` (7) — touched the ground after `Freefall`. It lasts briefly.
- `Running` (8) — running on the ground.
- `RunningNoPhysics` (10) — deprecated. Running and not near other physical objects.
- `StrafingNoPhysics` (11) — not used by the default humanoid. `ChangeState` cannot set it.
- `Climbing` (12) — climbing, for example a truss or a ladder.
- `Seated` (13) — sitting in a [[Seat]] or [[VehicleSeat]]. See `Humanoid.Sit`.
- `PlatformStanding` (14) — platform standing. See `Humanoid.PlatformStand`.
- `Dead` (15) — the humanoid died. Setting this state kills it.
- `Physics` (16) — the humanoid applies no force and does not leave this state on its own. Enter and leave it only with `ChangeState`.
- `None` (18) — an unusable placeholder if an unknown state is triggered internally.

The intro says some states only allow manual setting, so the humanoid can give up control. The item list names that rule for `Ragdoll` and `Physics`. This page does not say which states can be disabled.

## Links

[[Humanoid State Enable]] · [[Humanoid Jump]] · [[Humanoid Basics]] · [[Seat]] · [[VehicleSeat]]
