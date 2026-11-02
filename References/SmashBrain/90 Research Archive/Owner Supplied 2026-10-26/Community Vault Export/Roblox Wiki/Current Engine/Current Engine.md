> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Current Engine

What changed in Roblox development after the [[Roblox Wiki]] was built on 2026-10-04. Checked 2026-10-22 against Creator docs and public DevForum announcements. Private Discord chats are not a source: if it is not in the docs or a staff announcement, it is not in this folder.

> [!success] Released
> Lime on the graph and in the sidebar. Safe to design around, with the limits written on each note.

> [!warning] Beta
> Amber. Opt-in Studio betas. Do not make a live game depend on them until the beta flag is gone.

## Netcode
- [[Server Authority Model]]
- [[AuthorityMode Prerequisites]]
- [[Client Prediction and Rollback]]
- [[BindToSimulation]]
- [[SetPredictionMode]]
- [[Simulation Attributes]]
- [[Simulation Time]]
- [[Server Authority Inputs]]
- [[Server Authority Effects]]
- [[Improved Physics Replication]] (opt-in, then a June 15 2026 rollout was announced)

## Input
- [[Input Action System]]
- [[InputContext]]
- [[InputAction Types]]
- [[InputBinding]]
- [[InputAction Events]]
- [[PreferredBinding]]
- [[IAS Player Scripts]]
- [[Reserved Inputs]]
- [[InputActionLabel]] (beta)
- [[Input Action Manager]] (beta)

## UI styling
- [[UI Styling]]
- [[StyleSheet and StyleRule]]
- [[Style Tokens and Themes]]
- [[Style Selectors]]
- [[Style Queries]]

## Live config
- [[ConfigService]]
- [[Config Snapshots]]
- [[Conditional Configs]]
- [[Config Limits]]

## Characters and meshes
- [[Character Controller Library]] (beta)
- [[CCL Abilities]] (beta)
- [[CCL Inputs Sensors and Callbacks]] (beta)
- [[EditableMesh Quads]] (Studio beta, 2026-09-23)
- [[EditableImage]]
- [[Content Data Type]]
- [[Data Model Content]] (announced as a Studio beta, March 2026)

## Streaming, Studio, monetization, discovery
- [[Multiple Replication Foci]]
- [[Studio Script Sync]]
- [[Managed Pricing]]
- [[Subscriptions 2026]]
- [[US 18 Plus DevEx Rate]]
- [[Home Recommendations 28 Day Retention]]
- [[Roblox Kids and Select]]
- [[Scoped User Identifiers]] (early test as of 2026-06-08)
- [[Engine API Diff September 2026]]

## How this sits on the old wiki
The older note [[Server Authority]] means "never trust the client." The 2026 engine feature is [[Server Authority Model]]. ContextActionService still works; new input should be the [[Input Action System]]. [[Regional Pricing]] and [[Price Optimization Testing]] are now one switch: [[Managed Pricing]].

## Links
[[Roblox Wiki]] · Roblox Dev Index · Scripting and Architecture · [[Networking and Security]] · [[UI and Interface]] · [[Monetization and Economy]] · [[Studio and Tooling]]
