> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, guide, reference]
---
# Reference - Common Bugs and Fixes

Symptom, likely cause, fix. Check the **Output** window first: errors name the script and line, and clicking them jumps there.

| Symptom / error | Cause | Fix |
|---|---|---|
| `attempt to index nil with 'X'` | the object before `.X` doesn't exist (yet) | `WaitForChild` on the client; `FindFirstChild` + `if` on the server; check spelling and case |
| `Infinite yield possible on 'WaitForChild(...)'` | the name is wrong, or it's server-only (ServerStorage/ServerScriptService) and the client can't see it | fix the name; move it to ReplicatedStorage |
| Change works in my LocalScript but nobody else sees it | client changes don't replicate | do it on the server (RemoteEvent to ask) |
| LocalScript never runs | it's in Workspace or ServerScriptService | put it in StarterPlayerScripts, StarterCharacterScripts, StarterGui or a Tool (or use a Script with `RunContext = Client`) |
| Script never runs | it's in ReplicatedStorage/ServerStorage, or `Disabled` | ServerScriptService or Workspace |
| Touched fires 10+ times | no debounce; every body part touches | debounce per player; check `Players:GetPlayerFromCharacter(hit.Parent)` |
| Studio freezes on Play | `while true do` without `task.wait()` | add `task.wait()` |
| Data doesn't save in Studio | API access off, or the server closes before saving | Game Settings > Security > Enable Studio Access to API Services; save in `BindToClose` |
| Data resets / rollbacks | overwrote with defaults after a failed load; no session locking | don't save if the load failed; use [[Guide - ProfileStore Save System]] |
| `attempt to perform arithmetic on nil` / string | a value is nil, or "5" is a string | `tonumber()`, default values: `x = x or 0` |
| UI looks wrong on phones | Offset sizes, no AnchorPoint, ignoring the topbar inset | Scale UDim2, UIAspectRatioConstraint, `ScreenGui.ScreenInsets` |
| Character falls through / flings | unanchored parts, colliding accessories or welds | anchor the map; `CanCollide = false` + `Massless` on carried parts |
| Animation doesn't play for others | played on a fresh Humanoid without an Animator, or the asset belongs to another creator | load it via `Humanoid.Animator`; publish it under the experience owner (you or your group) |
| Sound/animation/mesh ID works for me only | asset permissions | the asset must be owned by the experience owner or shared with it |
| Memory climbs over time | connections never disconnected; tables keyed by Player never cleared | `:Disconnect()`, clear on `PlayerRemoving`, `Destroy()` clones |
| `ProcessReceipt` grants twice / never | multiple ProcessReceipt assignments; returning Granted before saving | one handler; record PurchaseId; save, then return Granted |
| Remote does nothing | listening on the wrong side (`OnServerEvent` in a LocalScript) | client fires `FireServer`, server listens `OnServerEvent` |
| `Requested module experienced an error while loading` | the ModuleScript errored at the top level | open the module; the real error is printed just above |

## Debug workflow
1. Reproduce with the fewest steps. 2. `print` / breakpoints (click left of a line number) to see what really runs. 3. Read the actual values with the Watch window. 4. Change one thing at a time. 5. Test with **2 players** (Test tab > Clients and Servers) for anything multiplayer.

## Official / source docs
- https://create.roblox.com/docs/studio/debugging
- https://create.roblox.com/docs/scripting/security/client-server-boundary

## Related notes
- [[Reference - Luau Quick Reference]]
- [[Reference - Performance Checklist]]
- [[Guide - RemoteEvent Security and Server Validation]]
- [[Guide - DataStore Save System]]

## Skills
- Skill - Bug Fixing and Debugging
- Skill - Scripting (Luau)
- Skill - Networking and Client-Server

## In my existing vault
- Luau Common Gotchas
- Client Changes Do Not Replicate
- Script Memory Leaks
- Luau Deprecated wait spawn delay
- FindFirstChild and WaitForChild
- MicroProfiler

Back to Second Brain Home
