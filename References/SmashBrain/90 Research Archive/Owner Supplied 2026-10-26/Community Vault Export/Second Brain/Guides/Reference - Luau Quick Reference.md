> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, guide, reference]
---
# Reference - Luau Quick Reference

A one-page cheat sheet for daily scripting.

## Basics
```lua
local x = 10            -- always local
x += 1                  -- compound ops: += -= *= /= //= %= ^= ..=
local s = `Coins: {x}`  -- string interpolation (backticks)
local n = #"hello"      -- length = 5
print(10 // 3, 10 % 3, 2 ^ 3) --> 3 1 8   (// = floor division)
if x ~= 5 and not done then end -- ~= is "not equal"
local label = if x > 5 then "big" else "small" -- if-expression
```

## Tables
```lua
local arr = { "a", "b", "c" }       -- arrays start at 1
table.insert(arr, "d"); table.remove(arr, 1)
local i = table.find(arr, "c")      -- index or nil
local dict = { Coins = 5, ["Max HP"] = 100 }
for key, value in dict do end       -- generalized iteration (no pairs needed)
for idx, value in ipairs(arr) do end -- stops at the first nil
local copy = table.clone(dict)      -- shallow copy
table.sort(arr, function(a, b) return a > b end)
local frozen = table.freeze({ MAX = 10 }) -- read-only constants
```

## Functions
```lua
local function add(a: number, b: number): number
	return a + b
end
local function sum(...: number) local t = 0 for _, v in { ... } do t += v end return t end
local ok, err = pcall(riskyFunction, arg) -- catch errors
```

## Scheduling (task library)
| Use | Not |
|---|---|
| `task.wait(s)` | `wait()` |
| `task.spawn(fn, ...)` runs now, in a new thread | `spawn()` |
| `task.defer(fn)` runs at the end of this frame | |
| `task.delay(s, fn)` | `delay()` |
| `task.cancel(thread)` | |

## Instances
```lua
local part = Instance.new("Part")
part.Anchored = true
part.Parent = workspace                       -- set Parent last
local hum = model:FindFirstChildOfClass("Humanoid")
local gui = player:WaitForChild("PlayerGui")  -- client: wait for replicated things
if obj:IsA("BasePart") then end
obj:SetAttribute("Damage", 10); obj:GetAttribute("Damage")
obj:GetAttributeChangedSignal("Damage"):Connect(fn)
local conn = part.Touched:Connect(fn); conn:Disconnect()
signal:Once(fn)                               -- auto-disconnects after one fire
obj:Destroy()
```

## Types and strictness
- Put `--!strict` at the top of a file for full type checking; `--!nonstrict` is the default.
- `typeof(v)` returns Roblox types ("Vector3", "Instance"); `type(v)` returns only Lua types.
- Useful type syntax: `local t: { [string]: number } = {}`, `type Pet = { Name: string, Level: number }`, `value :: any` (cast).

## Math and vectors
`math.clamp(x, min, max)`, `math.round`, `math.floor`, `math.random(1, 6)`, `Random.new():NextNumber()`, `(a - b).Magnitude`, `v.Unit`, `CFrame.lookAt(from, to)`, `cf * CFrame.new(0, 0, -3)` (3 studs in front), `a:Lerp(b, alpha)`.

## Official / source docs
- https://luau.org/syntax
- https://create.roblox.com/docs/luau

## Related notes
- [[Reference - Common Bugs and Fixes]]
- Repo - Luau

## Skills
- Skill - Scripting (Luau)
- Skill - Studio Basics

## In my existing vault
- Luau Syntax Basics
- Luau Tables
- Luau String Interpolation
- Luau Type Annotations
- task Library
- Luau Generalized Iteration
- Luau Common Gotchas

Back to Second Brain Home
