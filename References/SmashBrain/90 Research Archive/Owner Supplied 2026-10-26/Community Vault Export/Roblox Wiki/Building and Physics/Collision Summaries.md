> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Collision Summaries

> [!success] Checked 2026-10-22
> [Collisions](https://create.roblox.com/docs/workspace/collisions).

`BasePart:BindToCollisionSummaries(callback)` returns a connection. The callback runs once per frame after the physics step, on the network owner only. The summaries are not replicated. Send a remote yourself if another client needs the hit.

`Touched` does not include where, which way, or how hard. A summary does. Each frozen entry has `Time`, `Part0` (the subscribed part), `Part1`, `Point`, `Normal` (points away from `Part0`), `RelativeVelocity` (before the solver), and `Area`. The head-on speed is `RelativeVelocity:Dot(Normal)`.

`CanCollide` false produces no summaries. Sleeping pairs are skipped. A non-convex part can report more than one summary for the same pair. Cost grows with how many parts you subscribe, not with every collision in the place. Do not call this from inside `Touched`.

## Links
[[CanCollide CanTouch and CanQuery]] · [[Collision Groups]] · [[Network Ownership of Parts]] · [[Building and Physics]]
