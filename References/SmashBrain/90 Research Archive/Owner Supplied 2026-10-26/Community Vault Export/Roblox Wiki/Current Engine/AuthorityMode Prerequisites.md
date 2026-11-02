> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# AuthorityMode Prerequisites

> [!success] Released
> Checked 2026-10-22. [Server authority model](https://create.roblox.com/docs/projects/server-authority).

Setting `Workspace.AuthorityMode` to `Server` also sets these. Confirm them on Workspace before you publish.

| Property | Required value |
|---|---|
| `AuthorityMode` | `Server` (`Enum.AuthorityMode` also has `Automatic`) |
| `NextGenerationReplication` | enabled |
| `PlayerScriptsUseInputActionSystem` | enabled |
| `SignalBehavior` | `Deferred` |
| `UseFixedSimulation` | enabled |
| `StreamingEnabled` | enabled |

- Deferred signals mean connections run after the current event finishes. Code that assumed immediate `Connect` callbacks can change order. Read [[RBXScriptSignal Connections]] again before flipping this on an old place.
- StreamingEnabled means far parts may be missing on the client. Pair with [[ModelStreamingMode]] and `Player:RequestStreamAroundAsync`.
- IAS player scripts are the new default control scripts. Audit any fork of the old PlayerModule. See [[IAS Player Scripts]].
- Fixed simulation is what makes [[Simulation Time]] rewind during rollback.

## Links
[[Server Authority Model]] · [[Input Action System]] · StreamingEnabled · [[SignalBehavior Deferred]] · [[Current Engine]]
