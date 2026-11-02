> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# FindFirstChild and WaitForChild

`FindFirstChild` returns a child immediately or `nil`; `WaitForChild` yields until the child exists. Use the right one depending on whether the object is guaranteed to be there yet.

- `parent:FindFirstChild(name, recursive?)` - instant; `recursive = true` searches all descendants (slower).
- `WaitForChild` does not yield if a child with that name already exists. A `timeOut` in seconds returns `nil` when it expires. With no timeout, a wait past 5 seconds prints a warning that the thread may yield indefinitely, and the call keeps waiting. Checked 2026-10-22 on [Instance](https://create.roblox.com/docs/reference/engine/classes/Instance).
- **Client code** should `WaitForChild` things that replicate (GUIs, `ReplicatedStorage` contents, character parts), because they can arrive after the script starts. With StreamingEnabled parts in Workspace may never arrive.
- **Server code** can usually index directly (`workspace.Map`) for objects placed in Studio.
- Variants: `FindFirstChildOfClass("Humanoid")`, `FindFirstChildWhichIsA("BasePart")` (inheritance), `FindFirstAncestor`, `FindFirstAncestorOfClass`, `FindFirstAncestorWhichIsA`.
- Dot indexing (`model.Head`) errors if missing and clashes with property names (a child named "Name"). Use these methods for safety.
- In strict mode, `FindFirstChild` returns `Instance?` - refine it ([[Luau Type Refinement]]).

```lua
local char = player.Character or player.CharacterAdded:Wait()
local humanoid = char:WaitForChild("Humanoid") :: Humanoid
local tool = char:FindFirstChildWhichIsA("Tool")
if tool then print(tool.Name) end
```

## Links
[[Luau Language]] - [[Instance.new and Parent]] - [[Luau Type Refinement]] - [[Luau Strict Mode]] - StreamingEnabled - [[Replication]] - [[Roblox Wiki]]
