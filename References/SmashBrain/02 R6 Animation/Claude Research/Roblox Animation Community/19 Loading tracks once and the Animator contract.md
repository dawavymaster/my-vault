---
title: "Loading tracks once and the Animator contract"
tags: [research, animation, roblox, api, replication, track-h, claude-campaign]
date: 2026-10-25
---

# Loading tracks once and the Animator contract

**Purpose:** consolidate official rules and community fixes for loading animations so combat clips start instantly, replicate, and don't leak tracks.

## Mechanism (own words)

Official rules:
- `Humanoid:LoadAnimation` and `AnimationController:LoadAnimation` are deprecated (2020 staff announcement). Calling them on a client before the server's Animator exists creates a client-only Animator whose tracks never replicate. Always create the Animator on the server and use `WaitForChild("Animator")` on clients.
- Animations started by a player's client on its own character's Animator replicate to server and others. Animators **not** in a player character must be played from the server to replicate.
- `Animator:LoadAnimation` always creates a **new** track. Don't call it to "get" a track; keep a reference, or use `Animator:GetTrackByAnimationId` (2026 API) to find one already loaded.
- The Animator must be in Workspace before LoadAnimation, or it errors with "Cannot load the AnimationClipProvider Service".

Community fixes:
- The AnimationClipProvider error on CharacterAdded (2395900, 13k views): wait one `RunService.Stepped` before loading, because the character may not be parented yet. `CharacterAppearanceLoaded` was also suggested; one reply notes `CharacterAdded:Wait()` alone can fire before the Animator is ready.
- Track limits: replies cite a cap of about 256 simultaneously playing tracks (3277097) and loaded tracks "in the 200s" per Animator (1555936). Treat both as community claims.
- ObjectValues don't keep a track alive; store loaded tracks in a Luau table (1555936 reply).
- First-play hitch (1863307): load at script start, not inside the input handler.

## SMASH loading contract (proposal)

1. On character spawn, after `Animator` is found and parented, load each hero's clip set once into a table keyed by move name.
2. Never call LoadAnimation in an input handler.
3. On respawn, discard the old table (old tracks die with the old Animator).
4. Long cutscenes: one clip per shot (2-3 min max, per 3277097's advice) rather than one 10-minute clip.

## Failure checklist

- [ ] `Humanoid:LoadAnimation` in new code.
- [ ] LoadAnimation called per attack.
- [ ] Track table not reset on respawn.
- [ ] Animator created on the client.
- [ ] Loading before the character is in Workspace.

## Sources and what was read

- Roblox staff announcement: "Deprecating LoadAnimation on Humanoid and AnimationController", https://devforum.roblox.com/t/857129. Read.
- Roblox reference, Animator: https://create.roblox.com/docs/reference/engine/classes/Animator. Read in full.
- DevForum (leads): 2395900, 1555936, 3277097, 1863307 (https://devforum.roblox.com/t/ID). Read.

## Evidence limits

The track caps are community statements, not documented numbers.

## Next exercise

Count tracks on one SMASH character after 5 minutes of combat (`#animator:GetPlayingAnimationTracks()` plus the loaded table size) in a local test.

Related: [Track H index](INDEX.md) · [Client-side VFX](17%20Client-side%20VFX%20from%20AnimationPlayed.md) · [Suppress with tiny weight](15%20Suppress%20with%20tiny%20weight%20instead%20of%20Stop.md) · [Editor-versus-game triage](18%20Editor-versus-game%20mismatch%20triage.md)
