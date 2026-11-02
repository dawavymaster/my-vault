---
title: "StreamingEnabled capture gotchas"
tags: [tools, studio, streaming, capture, testing, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# StreamingEnabled capture gotchas

## Purpose
Explain why a Play-mode client capture or client probe can show missing geometry that is actually fine, or hide geometry that is actually broken. Give the settings and calls that make client-side evidence trustworthy.

## Mechanism
With `Workspace.StreamingEnabled`, which is the default for new places and can't be set from scripts, the client only holds the parts of the Workspace near its replication focus. That focus is the character's PrimaryPart unless `Player.ReplicationFocus` changes it.
- Inside `StreamingMinRadius` (default 64), content streams at top priority.
- Content can arrive out to `StreamingTargetRadius`.
- With the default `StreamOutBehavior` of LowMemory, distant regions leave only under memory pressure. With Opportunistic, they leave more readily.
- Models stream according to `ModelStreamingMode`:
  - **Nonatomic:** the default;
  - **Atomic:** the whole model at once;
  - **Persistent:** always present, sent before `Workspace.PersistentLoaded`;
  - **PersistentPerPlayer.**
- With the Legacy model behaviour, a Model's non-part children (scripts) replicate at join, while its parts arrive later.
- Client physics only runs in streamed areas.
- `Player:RequestStreamAroundAsync(position)` pre-fetches an area, and `Player:AddReplicationFocus()` adds a focus.

**Edit mode doesn't stream.** The edit camera sees everything. The same shot in a client capture may not.

## Consequences for evidence
1. A client capture of a distant arena landmark can show nothing, because the landmark hasn't streamed in. That isn't a missing asset.
2. A client probe doing `workspace:FindFirstChild("Statue")` can return nil for the same reason. Use `WaitForChild` with a timeout, or probe from the Server datamodel.
3. A cutscene camera that cuts far from the character shows holes on the client unless the area is pre-fetched. This is a real player-facing bug, not a test artefact.
4. Large captures at gameplay distance need the camera near the character, or a streaming request first.

## Recipe: a trustworthy client-side shot
Server side (Server datamodel or a test driver):
```lua
local p = game:GetService("Players"):GetPlayers()[1]
p:RequestStreamAroundAsync(Vector3.new(0, 0, 120)) -- the shot's look-at area; yields
return "streamed"
```
Client side, before capturing: wait until a known part in the shot exists (with a deadline). Only then capture.

To read the Workspace settings, use probe P6 in [04](04%20execute_luau%20read-only%20probe%20library.md). Record them in the receipt alongside the capture.

## Applying it to SMASH
- **Ultimates and cinematic cutscenes:** cameras travel far, for example orbiting shots and sky shots. Pre-fetch the cutscene's set area at the cutscene start, on the server, for each participant. Check the Studio Network Stats overlay (Shift+Ctrl+F3 in Studio) while testing.
- **The loading repair** (owner 2026-10-24: no grey or missing content after Skip): Persistent mode is for a small number of parts that client scripts must always have. It isn't a way around streaming for the whole lobby. Use pre-fetching around the spawn instead.
- **Hall of Justice and Metropolis Crossroads overview shots** should be captured in Edit mode for art review, and in Play only to check what players really see.

## Failure checklist
- Comparing an Edit capture with a Play capture and calling the difference a regression.
- Probing for a far part from the Client and concluding it was deleted.
- Setting a model to Persistent to "fix" a capture.
- Forgetting that `RequestStreamAroundAsync` yields and can fail; wrap it in a pcall.
- Ignoring client physics stopping outside streamed areas (debris and ragdolls freeze there).

## Sources
- [Instance streaming](https://create.roblox.com/docs/workspace/streaming): raw markdown read 2026-10-25. It covers the default and non-scriptable setting, radii defaults, StreamOutBehavior, model modes, Persistent guidance, client physics in streamed areas, RequestStreamAroundAsync, AddReplicationFocus and the Network Stats overlay keys.
- [Streaming techniques](https://create.roblox.com/docs/workspace/streaming/techniques): downloaded, skimmed.

## Evidence limits
SMASH's actual streaming settings weren't read in this session. Probe P6 will show them. Whether the official MCP `screen_capture` captures the edit view or the client view during Play is unresolved (see [02](02%20Three%20Studio%20MCP%20routes%20compared%20tool%20by%20tool.md)).

## Next exercise
Run probe P6. Then, in Play, capture the arena's far wall from the spawn with and without `RequestStreamAroundAsync`, and record the difference.

Related: [Track P index](INDEX.md) · [10 capture loop](10%20screen_capture%20verification%20loop.md) · [07 Play-mode](07%20Play-mode%20testing%20with%20Client%20and%20Server%20datamodels.md) · [Track N arena maps](../../../06%20Maps%20and%20Worlds/Claude%20Research/Arena%20Maps%20Lighting/INDEX.md)
