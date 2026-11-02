> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Seat Occupant

> [!warning] Checked 2026-10-22
> [Seat.Occupant](https://create.roblox.com/docs/reference/engine/classes/Seat#Occupant). The dump says ReadWrite with write security None. The description does not say a script write is kept.

`Occupant` is a `Humanoid`. The page says it is the humanoid that is sitting in the seat. When a character sits, the property is set to that humanoid. `Seat:Sit` can force a character with the given humanoid to sit in the seat. It is ReadWrite, security None, and it does not load or save. Thread safety is ReadSafe.

The page does not say what `Occupant` is when the seat is empty. The sample treats a missing occupant as no humanoid and prints that the player got up. That sample is not a stated empty value.

Whether a disabled seat stays occupied stays on [[Seat Disabled]]. How sitting is detected stays on [[Humanoid Sit]].

## Links
[[Seat Disabled]] · [[Humanoid Sit]] · [[Building and Physics]]
