> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Humanoid MoveTo

> [!success] Checked 2026-10-22
> [Humanoid:MoveTo](https://create.roblox.com/docs/reference/engine/classes/Humanoid/MoveTo) and [MoveToFinished](https://create.roblox.com/docs/reference/engine/classes/Humanoid/MoveToFinished).

`MoveTo(location)` sets `WalkToPoint`. The optional part sets `WalkToPart`. The humanoid still walks toward `location`, and if that part moves, the goal stays at the same offset from the part.

The walk times out after 8 seconds. `MoveToFinished` then fires with `reached` false and the humanoid stops. Reaching the goal within 8 seconds fires it with `reached` true. Calling `MoveTo` again before the timeout resets the timer. The page's sample refreshes every 6 seconds. That interval is the sample, not a second limit.

The walk also ends when the character is within about 1 stud of the goal, when `WalkToPoint` or `WalkToPart` changes, when `Move` is called with a new direction, or when a script changes the root part's `CFrame`.

## Links
[[Humanoid Basics]] · [[Path Blocked]] · [[PathfindingService]] · [[Building and Physics]]
