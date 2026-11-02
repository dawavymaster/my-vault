---
title: "Local post-processing without leaking into gameplay"
tags: [development, art, cinematography]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Local post-processing without leaking into gameplay

Roblox distinguishes post-processing under Lighting from effects under a player's Camera. [Official scope distinction](https://create.roblox.com/docs/environment/post-processing-effects).

SMASH cinematic grading should have an explicit owner and lifetime. A temporary desaturation, tint or bloom accent should belong to the active presentation request and end when that request ends. Do not overwrite unrelated environmental art direction with a sequence's temporary state. The return should restore the correct current context, which may differ from the context that existed at cinematic start.

Keep the base map look and the cinematic overlay conceptually separate. This makes it possible to review Gotham's dark atmosphere without a lingering hero tint, or Metropolis's bright palette without a previous cutscene's contrast adjustment. Record which effect communicates each beat and remove redundant filters that merely amplify one another. The owner specifically rejects blinding white and heavy bloom, so intensity must be judged in the final composite.

The failure case is a red tint remaining after interruption, or one player's cinematic grade affecting everyone because it was placed in the wrong scope. Another is an old cleanup removing a newer cinematic's effect. For future validation, start and interrupt sequences in quick succession, then change scene context before completion. Compare the final image with a clean baseline and inspect ownership of every temporary effect. Include a reduced-effects presentation review so the action remains understandable without extreme flashes or blur. The research establishes a lifecycle requirement, not evidence that current scripts already violate it.

Related: [Discipline index](INDEX.md) · [Camera ownership as a temporary lease](Camera%20ownership%20as%20a%20temporary%20lease.md) · [Cinematic interruption with a useful fallback shot](Cinematic%20interruption%20with%20a%20useful%20fallback%20shot.md) · [Depth of field that supports the action hierarchy](Depth%20of%20field%20that%20supports%20the%20action%20hierarchy.md)

## Sources and evidence scope

- [Roblox - Post-processing effects](https://create.roblox.com/docs/environment/post-processing-effects)
