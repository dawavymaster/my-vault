> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Seat Sit

> [!success] Checked 2026-10-22
> [Seat:Sit](https://create.roblox.com/docs/reference/engine/classes/Seat/Sit).

`Seat:Sit(humanoid)` forces the character with that `Humanoid` to sit in the seat. The method line does not say the call yields. It returns nothing. The signature writes the return as `()`.

The parameter type is `Instance`. The description calls that argument a `Humanoid`. There is no default. Security is `None`. Thread safety is `Unsafe`. The capabilities are `Basic` and `AvatarBehavior`.

The method text does not say a weld is created. The same class page says a character that touches an enabled seat is attached by a `Weld`. That weld is named `SeatWeld`, parented to the seat, and placed so the character is 2 studs above the seat. The `Sit` sentence does not say it creates that weld.

The page says a character can leave by jumping, or by destroying the seat weld. It also says a seat has a cooldown, currently 3 seconds, per character and per seat. That cooldown may change and should not be relied upon.

What `Occupant` stores stays on [[Seat Occupant]].

## Links
[[Seat Occupant]] · [[Humanoid Sit]] · [[Building and Physics]]
