> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Server Authority Model

> [!success] Released
> Checked 2026-10-22. [Server authority model](https://create.roblox.com/docs/projects/server-authority).

The engine mode where the server owns game state and clients only report inputs. Clients predict locally, then roll back and resimulate when the server disagrees. This is the feature that blocks fly, speed, and teleport hacks on character movement. It is not the same note as [[Server Authority]], which is the general rule that the server decides currency, drops, and rewards.

- Turn it on with `Workspace.AuthorityMode = Server`. That also flips the five prerequisites in [[AuthorityMode Prerequisites]].
- Default character movement becomes server-owned. Cars and other gameplay objects can stay server-owned without the old "server ownership feels laggy" cost, because of [[Client Prediction and Rollback]].
- Core simulation lives in [[BindToSimulation]], in a ModuleScript required on both sides.
- Custom synced state uses [[Simulation Attributes]]. Properties marked with simulation access are predicted automatically.
- Inputs that affect the simulation go through the [[Input Action System]], not `UserInputService.InputBegan`.
- Force prediction per instance with [[SetPredictionMode]].
- Mispredictions from other players are normal. Tuning is about making the correction small, not eliminating it.
- [[RemoteEvents]] still exist for discrete messages (score, pickup). They are not ordered with property updates. See [[Server Authority Effects]].

## For our games
Walking and any competitive movement should use this once the prerequisites are acceptable (streaming on, deferred signals, fixed simulation, IAS player scripts). Currency, eggs, and receipts stay on the normal server modules either way. Do not turn this on in a live place without a playtest: it changes signal timing and streaming.

## Links
[[Current Engine]] · [[Server Authority]] · [[Client Prediction]] · [[Never Trust the Client]] · [[Network Ownership of Parts]] · StreamingEnabled
