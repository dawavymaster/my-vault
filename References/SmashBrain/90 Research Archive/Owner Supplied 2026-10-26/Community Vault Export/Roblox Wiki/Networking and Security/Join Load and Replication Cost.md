> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Join Load and Replication Cost

> [!success] Current guidance
> Checked 2026-10-22. [Improve performance](https://create.roblox.com/docs/performance-optimization/improve).

Before the player can play, the client receives all of `ReplicatedFirst`, all of `ReplicatedStorage`, the initial `Workspace`, and anything you preloaded.

- New places have StreamingEnabled on. Without it, the whole Workspace arrives before spawn. Turning it on later means instances may be missing. Test every `WaitForChild` path.
- `ReplicatedFirst` should be the loading screen, not a map. Heavy work there delays the rest of the join.
- `ReplicatedStorage` replicates even if the client does not need it yet. Shared modules belong there. Big models and audio belong in ServerStorage until they are needed.
- `PreloadAsync` is for the loading UI, the menu icons, and the spawn. Preloading Workspace, or waiting on `RequestQueueSize` until it hits zero, stretches the join. That property also jumps around, so it is a bad "done" signal. Offer a skip. See [[ContentProvider PreloadAsync]].
- A LocalScript that builds a huge table during join delays the first playable frame. Spread it out. See [[Script Computation Cost]].

## Replication after join

- Do not fire a remote every frame, and do not send the whole inventory when one item changed.
- Creating or destroying a big tree replicates to everyone. Strip Animation Editor metadata out of rigs before you clone them.
- `TweenService` on the server replicates the property every frame, looks late, and wastes bandwidth. Tween on the client.
- Explosions, beams, and first-person viewmodels should be created on the client. The server only needs the outcome.

MicroProfiler: `ProcessPackets` for incoming traffic, `Allocate Bandwidth and Run Senders` for what the server sends.

## Links
StreamingEnabled · [[ReplicatedFirst]] · ReplicatedStorage · [[ContentProvider PreloadAsync]] · [[Network Bandwidth Budgets]] · [[Remote Payload Rules]] · [[Networking and Security]]
