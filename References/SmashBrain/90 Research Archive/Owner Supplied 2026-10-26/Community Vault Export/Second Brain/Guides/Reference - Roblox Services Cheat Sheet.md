> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, guide, reference]
---
# Reference - Roblox Services Cheat Sheet

Always get services with `game:GetService("Name")` at the top of a script. **S** = server only, **C** = client only, **S/C** = both. Every service and member below was checked against the creator-docs API reference (Oct 23, 2026).

## Containers (where things live)
| Service | Side | What it's for |
|---|---|---|
| `Workspace` | S/C | The 3D world. `Raycast`, `Spherecast`, `Blockcast`, `GetPartBoundsInRadius`, `GetPartsInPart`, `Gravity` |
| `ReplicatedStorage` | S/C | Shared ModuleScripts, RemoteEvents/Functions, assets both sides need |
| `ServerScriptService` | S | Server Scripts (clients can't see it) |
| `ServerStorage` | S | Server-only assets (maps, tools to clone); clients can't see it |
| `StarterGui` | → C | ScreenGuis copied into each player's PlayerGui |
| `StarterPlayer` | → C | `StarterPlayerScripts`, `StarterCharacterScripts`, default WalkSpeed/JumpPower, `EnableMouseLockOption` |
| `Lighting` | S/C | Sky, time of day, atmosphere and post effects |
| `Teams` | S/C | Team objects for team games |

## Gameplay and engine
| Service | Side | Key members |
|---|---|---|
| `Players` | S/C | `PlayerAdded`, `PlayerRemoving`, `GetPlayers()`, `GetPlayerFromCharacter()`, `LocalPlayer` (client) |
| `RunService` | S/C | `Heartbeat` (after physics), `PreSimulation`, `PostSimulation`, `PreRender` / `RenderStepped` (client, before frame), `BindToRenderStep`, `IsServer()`, `IsClient()`, `IsStudio()` |
| `TweenService` | S/C | `Create(instance, TweenInfo, goals)`, `GetValue` (easing math) |
| `CollectionService` | S/C | `GetTagged`, `GetInstanceAddedSignal`, `GetInstanceRemovedSignal` ([[Guide - CollectionService Tags]]) |
| `PathfindingService` | S/C | `CreatePath(params)` → `Path:ComputeAsync`, `GetWaypoints`, `Blocked` ([[Guide - NPC Pathfinding Patrol and Chase]]) |
| `PhysicsService` | S | `RegisterCollisionGroup`, `CollisionGroupSetCollidable` |
| `Debris` | S/C | `AddItem(instance, seconds)` auto-destroy |
| `ProximityPromptService` | S/C | `PromptTriggered` for all prompts ([[Guide - ProximityPrompts]]) |
| `SoundService` | S/C | Global sound settings, `PlayLocalSound` (client) |
| `TextChatService` | S/C | Chat channels and commands |

## Input and UI (client)
| Service | Key members |
|---|---|
| `UserInputService` | `InputBegan`/`InputEnded` (check `gameProcessedEvent`), `PreferredInput`, `TouchEnabled`, `GamepadEnabled`, `MouseBehavior` |
| `ContextActionService` | `BindAction`, `BindActionAtPriority`, `UnbindAction`, `SetTitle`, `SetImage`, `SetPosition` ([[Guide - Mobile and Console Input]]) |
| `GuiService` | Gamepad UI selection, safe-area insets |
| `HapticService` | Controller / phone vibration |
| `ContentProvider` | `PreloadAsync` for loading screens |

## Data and cross-server (server)
| Service | Key members |
|---|---|
| `DataStoreService` | `GetDataStore` → `GetAsync`, `UpdateAsync`, `SetAsync`, `RemoveAsync`; `GetOrderedDataStore` ([[Guide - DataStore Save System]], [[Guide - Daily Rewards with DataStore]]) |
| `MemoryStoreService` | `GetSortedMap`, `GetQueue`, `GetHashMap`: fast, temporary, cross-server (matchmaking, live leaderboards) |
| `MessagingService` | `PublishAsync`, `SubscribeAsync`: messages between servers (global announcements) |
| `TeleportService` | `TeleportAsync` to other places/servers |
| `HttpService` | `JSONEncode`, `JSONDecode`, `GenerateGUID` (web requests need HTTP enabled; treat responses as untrusted) |

## Money, badges, policy
| Service | Key members |
|---|---|
| `MarketplaceService` | `UserOwnsGamePassAsync`, `PromptGamePassPurchase`, `PromptProductPurchase`, `ProcessReceipt` callback ([[Guide - Game Passes and Developer Products Shop]]) |
| `BadgeService` | `AwardBadgeAsync`, `UserHasBadgeAsync` (old `AwardBadge` is deprecated) |
| `PolicyService` | `GetPolicyInfoForPlayerAsync`: check region rules (e.g. paid random items) before showing them |
| `SocialService` | Invite prompts |
| `AnalyticsService` | Funnel / economy / custom events for the Analytics dashboard |

## Gotchas
- `game.Workspace` and the global `workspace` work, but `GetService` is the consistent habit (and works for services that aren't created until requested).
- Anything in ServerStorage/ServerScriptService is invisible to LocalScripts. Shared stuff goes in ReplicatedStorage.
- Every `...Async` call can **yield and error**: wrap in `pcall` and don't call it every frame.
- `Instance:AddTag`/`HasTag`/`SetAttribute`/`GetAttribute`/`GetAttributeChangedSignal` live on every Instance, not on a service.

## Official / source docs
- https://create.roblox.com/docs/reference/engine (Classes list)

## Related notes
- [[Reference - Luau Quick Reference]]
- [[Reference - Common Bugs and Fixes]]
- [[Reference - Performance Checklist]]
- [[Guide - RemoteEvent Security and Server Validation]]

## Skills
- Skill - Scripting (Luau)
- Skill - Studio Basics
- Skill - Networking and Client-Server

## In my existing vault
- Engine Services
- Client-Server Model
- task Library

Back to Second Brain Home
