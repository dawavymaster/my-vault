---
title: Map placement and loading
tags: [maps, loading, rounds]
date: 2026-10-24
---
# Map placement and loading

Every map is pre-placed in the world, and each map model has a `MapOffset` (Vector3) attribute.

| Map | Model | MapOffset |
|---|---|---|
| [Metropolis](Metropolis.md) | CrossroadsCity | (0, 0, 0) |
| [Egyptian Village](Egyptian%20Village.md) | EgyptianVillage | (-6000, 0, 0) |
| [Gotham City](Gotham%20City.md) | GothamCity | (0, 0, -6000) |
| [Safehouse](Safehouse.md) | Safehouse | (-6000, 0, -6000) |
| [Watchtower](Watchtower.md) | Watchtower | (6000, 0, -6000) |
| [Hall of Justice Lobby](Hall%20of%20Justice%20Lobby.md) | lobby | X 0, Z 286..623 (no offset) |

- A match teleports players onto the placed copy. Nothing is cloned in at match start.
- Damaged maps (Egypt, Safehouse, Watchtower) are swapped for a pristine clone after the match by `resetDirty188` in UniverseRounds.
- Metropolis and Gotham are not reset.
- Scripts that place things on a map must add its `MapOffset`. Examples: Monorail188, `GothamGeometry175` (through `G.Offset`).

Related: [Maps](INDEX.md)

## Loading repair 325 — 2026-10-24

The lobby now completes its structure, character visuals and all 12 statues before reveal, including Skip. UniverseRounds builds lobby statue previews first. MapLoadClient179 defers arena visual requests until the lobby has revealed and the player is queued or in a match; one generation worker rejects obsolete completion reports. The existing server 60-second map timeout and Persistent world models are unchanged. Normal and delayed-Skip Studio checks passed; cold published-client and full arena-entry performance remain unverified. See [Loading screen](../../11%20UI%20and%20UX/SMASH%20Production/Loading%20screen.md) for measurements, backups and limitations.

## 332 maps on demand (2026-10-26, owner)
Owner: "make sure shit loads lightning quick ... put the map in storage and only load it when its needed, not the metropolis one tho, that one is always needed, and make sure to unload things that arent in the sight of the player". This supersedes the 2026-10-25 "everything should load and stay loaded" line.

- **Always in the world (Persistent):** CrossroadsCity (Metropolis), UniverseLobby, TrainingGrounds. The monorail, the screens, the Superman stage, the loading screen, the tutorial and new-player Batcave spawns all read their parts directly, so they are not streamed.
- **In ServerStorage.UniverseMaps, loaded only when voted:** EgyptianVillage (moved out of Workspace; the live copy became the template, the old stored copy is `UltimateBackups.EgyptianVillage_pre332`), PumpkinHollow, GothamCity, Watchtower and Safehouse. `loadMap` clones the voted map. `resetDirty188` now removes every stored map from the world once its round is over and players are back in the lobby, so the next vote loads a fresh, undamaged copy.
- KahndaqFire196 now binds to every Egypt copy as it arrives (it used to give up after 30 s).
- **Measured (local Studio, warm cache, same machine, before → after):**
  - client workspace after join: 20,345 → 15,597 instances (−23%) and 13,028 → 8,801 parts (−32%);
  - JoinVisualReady325: 4.25 / 3.56 s → 3.80 / 3.41 s, which is within run-to-run noise locally.
  - The download saving matters on real networks; that is not measured.
- **Round cycle verified in Play:**
  - lobby: no stored map in the world;
  - the vote picked Pumpkin Hollow, which loaded for the round;
  - back in the lobby it was removed again.
  - Egypt clones in 0.06 s on the server and arrives on the client in 0.3 s; its fires animate.
- **Not done:** streaming parts out inside Metropolis. Owner: "always needed". Distant stored maps no longer exist in the world at all.
- Backups: `UniverseRounds_pre332maps`, `KahndaqFire196_pre332`.
