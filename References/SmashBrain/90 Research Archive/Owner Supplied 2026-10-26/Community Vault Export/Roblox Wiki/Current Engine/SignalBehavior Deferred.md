> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# SignalBehavior Deferred

> [!success] Released
> Required by [[Server Authority Model]]. [Server authority model](https://create.roblox.com/docs/projects/server-authority).

`Workspace.SignalBehavior = Deferred` is required by [[Server Authority Model]]. Setting `AuthorityMode` to `Server` turns it on.

Listeners do not run nested inside the code that fired the event. They run after the current resumption finishes. Code that changes an instance and expects `GetPropertyChangedSignal` or `ChildAdded` to have already finished will see a different order.

This property is older than server authority. What changed in 2026 is that the engine mode will not run without it. Re-read [[RBXScriptSignal Connections]] before flipping an old place.

## Links
[[AuthorityMode Prerequisites]] · [[RBXScriptSignal Connections]] · [[Server Authority Model]] · [[Current Engine]]
