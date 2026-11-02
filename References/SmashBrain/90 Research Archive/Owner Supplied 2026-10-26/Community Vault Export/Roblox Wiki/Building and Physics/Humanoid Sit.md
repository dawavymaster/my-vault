> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Humanoid Sit

> [!success] Checked 2026-10-22
> [Humanoid.Sit](https://create.roblox.com/docs/reference/engine/classes/Humanoid#Sit) and [Humanoid.SeatPart](https://create.roblox.com/docs/reference/engine/classes/Humanoid#SeatPart).

> [!warning] The `SeatPart` dump says ReadWrite with write security None. The description only says it is a reference to the current seat and does not say what a script write does.

Setting `Sit` to true forces the humanoid into a sitting state. The property is a boolean that also indicates whether the humanoid is currently sitting. If the humanoid is not attached to a seat while sitting, it trips over with no collision in its legs. It can leave the sitting state by jumping. The page publishes no default. `Sit` is ReadWrite, security None, and it does not load or save.

`SeatPart` is the seat the humanoid is currently sitting in. It is a `Seat` or a `VehicleSeat`, or `nil` when the humanoid is not sitting in a seat. It is a `BasePart`. It is ReadWrite, security None, and it does not load or save.

The `Sit` section says the seat can be read from `SeatPart`, and that sitting can be detected with `Seated`. `Seated` fires when the humanoid sits in or gets up from a `Seat` or a `VehicleSeat`. `active` is true and `currentSeatPart` is that seat while sitting. `active` is false and `currentSeatPart` is `nil` after getting up.

Health stays on [[Humanoid Health]].

## Links
[[Humanoid Health]] · [[Building and Physics]]
