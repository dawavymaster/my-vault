---
title: "Core Loop — 6.4 Crew Roles"
created: 2026-11-02
type: design
status: draft
implemented_by:
  - src/client/Controllers/CrewController.luau
tags:
  - gdd
  - game-design
  - multiplayer
---

# 6.4 Crew Roles

## TL;DR
- Soft roles set by loadout: Cutter, Warden-breaker, Rigger, Medic-Mechanic, Navigator.
- Each gives a crew-wide benefit; mixed crews rewarded, never required.

Roles are **soft**. They are defined by the loadout a player brings, not a locked class, and each gives a crew-wide benefit so mixed crews are rewarded without being required.

| Role | Signature tool | Crew benefit | Solo viability |
|---|---|---|---|
| **Cutter** | Heavy cutter | Harvests large nodes 40% faster | High |
| **Warden-breaker** | Shock lance | Staggers elites, opens weak points | Medium |
| **Rigger** | Deployable winch & beacons | Places extra Beacon Anchors (+1 banking point per depth) | Medium |
| **Medic-Mechanic** | Patch kit | Faster revives, repairs skiff during extraction | Medium |
| **Navigator** | Advanced Salvage Lens | Shows vault locations and storm pressure of neighboring areas | High |

**Synergy example:** Rigger beacon + Navigator lens = the crew can safely "deep-bank" in the Eye Wall, which unlocks a role-mastery challenge.

---

## Related
- Parent: [[Multiplayer-Mechanics]]
- Hub: [[GDD/Core-Loop]]

## LihFolk References
- [[Character Select and Class Systems with Different Rigs]]
- [[Social Design and Multiplayer Play]]
