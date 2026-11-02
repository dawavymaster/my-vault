---
title: K69 Source ledger
tags: [research, combat, sources, evidence]
date: 2026-10-25
status: source-ledger
implementation: false
---

# K69 Source ledger

**Purpose:** every source this track used, what was actually read, and its evidence state, so later work can tell official facts from leads and from things never reviewed.

## Mechanism
Evidence states used: **Official doc** (Roblox creator documentation, read as raw markdown/YAML from the public creator-docs repository mirror of create.roblox.com), **Primary external** (author's own article or repository), **Secondary** (someone summarizing another source), **Lead** (community post; unverified), **Not reviewed** (identified but not opened or not reachable), **Local code** (vault export).

## Application: the ledger

### Official Roblox documentation (read)
| Page | What was read |
|---|---|
| [Server authority model](https://create.roblox.com/docs/projects/server-authority) | Whole page |
| [Server authority techniques](https://create.roblox.com/docs/projects/server-authority/techniques) | Whole page |
| [RunService](https://create.roblox.com/docs/reference/engine/classes/RunService) | BindToSimulation, BindToAnimation, GetPredictionStatus, IsResimulating, SetPredictionMode, Misprediction, Rollback |
| [Workspace](https://create.roblox.com/docs/reference/engine/classes/Workspace) | AuthorityMode, UseFixedSimulation, GetServerTimeNow |
| [WorldRoot](https://create.roblox.com/docs/reference/engine/classes/WorldRoot) | Raycast, Blockcast, Spherecast, Shapecast, GetPartBoundsInBox/Radius, GetPartsInPart, method list |
| [OverlapParams](https://create.roblox.com/docs/reference/engine/datatypes/OverlapParams), [RaycastParams](https://create.roblox.com/docs/reference/engine/datatypes/RaycastParams) | All fields |
| [Remote events and callbacks](https://create.roblox.com/docs/scripting/events/remote) | Delivery guarantees, throttling, argument limits |
| [RemoteEvent](https://create.roblox.com/docs/reference/engine/classes/RemoteEvent), [UnreliableRemoteEvent](https://create.roblox.com/docs/reference/engine/classes/UnreliableRemoteEvent) | Descriptions, throttling, 1000-byte limit |
| [Security and cheat mitigation tactics](https://create.roblox.com/docs/scripting/security/security-tactics) | Whole page |
| [Securing the client-server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary) | Validation, NaN, weapon targeting, rate limiting, token bucket |
| [Network ownership, movement validation and physics](https://create.roblox.com/docs/scripting/security/network-ownership) | Whole page |
| [Access control and confidentiality](https://create.roblox.com/docs/scripting/security/access-control) | Replication, decompilation, naming |
| [Network ownership](https://create.roblox.com/docs/physics/network-ownership) | Whole page |
| [Mover constraints](https://create.roblox.com/docs/physics/mover-constraints), [LinearVelocity guide](https://create.roblox.com/docs/physics/constraints/linear-velocity), [LinearVelocity reference](https://create.roblox.com/docs/reference/engine/classes/LinearVelocity) | Guide text, property list |
| [BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart) | AssemblyLinearVelocity, ApplyImpulse, SetNetworkOwner, CanQuery |
| [Assemblies](https://create.roblox.com/docs/physics/assemblies) | Root part, velocity table |
| [Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid), [HumanoidStateType](https://create.roblox.com/docs/reference/engine/enums/HumanoidStateType) | ChangeState, SetStateEnabled, PlatformStand, BreakJointsOnDeath, RequiresNeck, EvaluateStateMachine; state list |
| [Animator](https://create.roblox.com/docs/reference/engine/classes/Animator), [AnimationTrack](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack), [Animation events](https://create.roblox.com/docs/animation/events), [Using animations](https://create.roblox.com/docs/animation/using) | Replication, LOD, Length, markers |
| [Attributes](https://create.roblox.com/docs/scripting/attributes) | Replication order |
| [Schedule code](https://create.roblox.com/docs/scripting/scheduler) | task library |
| [Input Action System](https://create.roblox.com/docs/input/input-action-system) | Contexts, actions, bindings, events |
| [Studio testing modes](https://create.roblox.com/docs/studio/testing-modes), [Network Simulator](https://create.roblox.com/docs/studio/network-simulator) | Multi-client, pause/step, scriptable services; presets and workflow |
| [StudioTestService](https://create.roblox.com/docs/reference/engine/classes/StudioTestService), [VirtualInput](https://create.roblox.com/docs/reference/engine/classes/VirtualInput), [UserInputService.CreateVirtualInput](https://create.roblox.com/docs/reference/engine/classes/UserInputService) | Member lists and descriptions |
| [Player:GetNetworkPing](https://create.roblox.com/docs/reference/engine/classes/Player), [Random](https://create.roblox.com/docs/reference/engine/datatypes/Random), [buffer](https://create.roblox.com/docs/reference/engine/libraries/buffer) | Descriptions |
| [Collisions](https://create.roblox.com/docs/workspace/collisions), [BallSocketConstraint](https://create.roblox.com/docs/reference/engine/classes/BallSocketConstraint) | Skimmed |

### Primary external (read)
- Gabriel Gambetta: [Client-side prediction and server reconciliation](https://www.gabrielgambetta.com/client-side-prediction-server-reconciliation.html), [Entity interpolation](https://www.gabrielgambetta.com/entity-interpolation.html), [Lag compensation](https://www.gabrielgambetta.com/lag-compensation.html).
- Glenn Fiedler: [Fix your timestep](https://gafferongames.com/post/fix_your_timestep/).
- Riot Games: [Peeking into VALORANT's netcode](https://www.riotgames.com/en/news/peeking-valorants-netcode) (first 100k of 103k characters).
- SnapNet: [Rollback](https://snapnet.dev/blog/netcode-architectures-part-2-rollback/), [Snapshot interpolation](https://snapnet.dev/blog/netcode-architectures-part-3-snapshot-interpolation/).
- GGPO: [site](https://www.ggpo.net/), [Developer guide](https://github.com/pond3r/ggpo/blob/master/doc/DeveloperGuide.md).
- Robert Nystrom: [Game Programming Patterns, State](https://gameprogrammingpatterns.com/state.html).
- Infil: [Fighting game glossary](https://glossary.infil.net/) (definitions extracted from its data file for about 40 terms); [Netcode intro](https://words.infil.net/w02-netcode.html) (introductory only).
- [SmashWiki: Buffer](https://www.ssbwiki.com/Buffer); [CritPoints: motion inputs](https://critpoints.net/2025/02/05/how-to-code-fighting-game-motion-inputs/).
- READMEs: [ClientCast](https://github.com/PysephWasntAvailable/ClientCast), [raycastHitboxRbxl](https://github.com/TeamSwordphin/raycastHitboxRbxl), [ShapecastHitbox](https://github.com/TeamSwordphin/ShapecastHitbox) (stub), [ByteNet](https://github.com/ffrostfall/ByteNet), [BridgeNet2](https://github.com/ffrostfall/BridgeNet2), [Zap](https://github.com/red-blox/zap), [Blink](https://github.com/1Axen/blink), [Red](https://github.com/red-blox/Red), [t](https://github.com/osyrisrblx/t), [TestEZ](https://github.com/Roblox/testez), [Jest Roblox](https://github.com/Roblox/jest-roblox), [Jest Lua](https://github.com/jsdotlua/jest-lua).
- Roblox Physics team post: [Introducing Shapecasts](https://devforum.roblox.com/t/introducing-shapecasts/2320655).

### Secondary
- [Edgegap: Overwatch netcode deep dive](https://edgegap.com/blog/game-backend-deep-dive-overwatch-2016-netcode-architecture-rollback) (summary of Tim Ford's GDC 2017 talk; claims not verified against the talk).

### Leads (community, unverified)
- DevForum: [What hitbox system is the best?](https://devforum.roblox.com/t/what-hitbox-system-is-the-best/2694514); [Most ideal melee system](https://devforum.roblox.com/t/what-is-the-most-ideal-way-for-a-melee-system/3915571); [Battleground knockback](https://devforum.roblox.com/t/2545817); [WCS framework](https://devforum.roblox.com/t/25-wcs-a-combat-system-framework/2843521); [Combat state machine](https://devforum.roblox.com/t/combat-state-machine-for-block-attack-stun-system/4660683).
- Search-result titles only (not opened): DevForum "Instance stitching for fast projectile has weird rollbacks", "Humanoid tripping upon getting up from ragdoll", "Trying to find a way to do smooth knockback correctly", "Linear Velocity lagging"; third-party "combat system" skill page; Godot and GameMaker buffer posts.

### Not reviewed
- GDC 2017 "Overwatch Gameplay Architecture and Netcode" and GDC 2018 "8 Frames in 16ms: Rollback Networking in Mortal Kombat and Injustice 2": GDC Vault in maintenance; YouTube pages gave titles only; no video watched.
- Valve Developer Wiki "Source Multiplayer Networking": blocked by a bot check (not bypassed).
- "Understanding Fighting Game Networking" (mauve.mizuumi.net): host did not resolve.
- WCS docs/repo, ShapecastHitbox source, RaycastHitbox DevForum thread.

### Local code (read)
- `Blender/Cine189/src2/ServerScriptService.SpiderCombat.lua` (selected ranges), `SpiderCombatServer.lua`, `CombatAssist088.lua`; `Blender/Cine189/src/Config.lua`. This export predates the 2026-10-17 and 2026-10-25 tuning.

## Sources
The ledger above is the source list for the whole track.

## Failure checklist
- Citing a lead as fact.
- Citing the export's numbers as live.
- Claiming the GDC talks were reviewed.

## Evidence limits
Web search budget: 6 searches used of about 15. GitHub's API was rate-limited (shared), so repository trees were not listed.

## Next exercise
When GDC Vault returns, watch the Overwatch and Mortal Kombat talks and update K07, K22 and K26 with primary claims.

Related: [K Combat Systems Engineering](INDEX.md) · [Sources and evidence](../../../14%20Studio%20Production/Knowledge/Development/Sources%20and%20evidence.md)
