> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Script Memory Leaks

> [!success] Current guidance
> Checked 2026-10-22. [Improve performance](https://create.roblox.com/docs/performance-optimization/improve).

A connection keeps the callback and everything it captured alive. `Destroy` on the instance that owns the signal disconnects that signal. It does not disconnect connections you made from that callback onto some other instance.

The engine does not destroy a `Player` when they leave, and it does not destroy their character unless you ask. Connections on `Player` and on the character, including `CharacterAdded`, leak for the life of the server.

- Turn on `Workspace.PlayerCharacterDestroyBehavior` so the player and the character are destroyed after they leave. See [[Instance Destroy and Cleanup]].
- Or destroy them yourself, deferred, from `CharacterRemoving` and `PlayerRemoving`.
- Delete per-player table entries in `PlayerRemoving`. A table keyed by the player object also keeps that player alive.
- Watch the developer console: a climbing `LuaHeap`, a climbing `InstanceCount`, or one script dominating `PlaceScriptMemory`.

Servers stay up for days. A client session does not, so the same leak is much louder on the server.

## Links
[[Instance Destroy and Cleanup]] · [[RBXScriptSignal Connections]] · [[Players Service]] · [[Luau Weak Tables and Caches]] · [[Luau Language]]
