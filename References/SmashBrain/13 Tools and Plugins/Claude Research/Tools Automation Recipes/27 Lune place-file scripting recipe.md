---
title: "Lune place-file scripting recipe"
tags: [tools, lune, luau, place-files, recipe, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# Lune place-file scripting recipe

## Purpose
Lune is a standalone Luau runtime that can open `.rbxl` and `.rbxm` files outside Studio, read and change their instances with the familiar API, and write them back. For SMASH it gives offline audits and transforms of a **copy** of the place, written in the same language as the game.

## Mechanism
- **`@lune/roblox`:**
  - `deserializePlace(contents)` returns a DataModel;
  - `deserializeModel(contents)` returns an array of instances;
  - `serializePlace(game, xml?)` and `serializeModel({instances}, xml?)` write binary by default, or XML;
  - it takes and returns file **contents**, so pair it with `@lune/fs` `readFile` and `writeFile`;
  - `Instance.new` even works for DataModel.
- **`@lune/net`:** `net.request(url or config)` for HTTP, and `net.serve(port, handler)`.
- **`@lune/process`:** environment, arguments and spawning.
- **`@lune/serde`:** JSON.
- **Danger:** `roblox.getAuthCookie()` reads the logged-in Roblox auth cookie for web API calls. **SMASH recipes must never use it.** The track rules forbid handling credentials, and Open Cloud API keys with narrow scopes are the supported route ([31](31%20Open%20Cloud%20API%20keys%20-%20scopes%20and%20hygiene.md)).

## Recipe 1: offline audit of a saved copy
```lua
-- audit.luau  (lune run audit.luau C:/work/smash_copy.rbxl)
local fs = require("@lune/fs")
local roblox = require("@lune/roblox")
local process = require("@lune/process")
local game = roblox.deserializePlace(fs.readFile(process.args[1]))
local big, remotes = {}, 0
for _, d in game:GetDescendants() do
    if d:IsA("LuaSourceContainer") and #d.Source > 195000 then
        table.insert(big, d:GetFullName())
    elseif d:IsA("RemoteEvent") or d:IsA("RemoteFunction") then
        remotes += 1
    end
end
print(("scripts over limit: %d, remotes: %d"):format(#big, remotes))
for _, p in big do print("  " .. p) end
```

## Recipe 2: extract one subtree as a model file
```lua
local fs = require("@lune/fs")
local roblox = require("@lune/roblox")
local game = roblox.deserializePlace(fs.readFile("smash_copy.rbxl"))
local templates = game:GetService("ServerStorage"):FindFirstChild("SkinTemplates327")
fs.writeFile("SkinTemplates327.rbxm", roblox.serializeModel({ templates }))
```
The `.rbxm` can be inserted into a test place, which is useful for reviewing skins in isolation.

## Applying it to SMASH
- **Audits:** Lune overlaps with [rojo syncback](24%20Rojo%20syncback%20-%20pull%20a%20saved%20place%20into%20files%20for%20diffing.md) and the Python [limits audit](30%20Offline%20script%20limits%20audit.md). Lune's advantage is reading properties and attributes, not just sources. For example, check that every skin piece is massless and non-colliding, as the 327s contract requires.
- **Transforms:** writing a modified place file is possible, but publishing it is an owner decision. Treat any written file as a candidate copy for the owner to open and inspect.
- **Not installed today.** Adding it is an owner-approved Rokit change ([22](22%20Rokit%20toolchain%20pinning%20recipe.md)).

## Failure checklist
- Passing a path to `deserializePlace`. It wants contents.
- Writing back over the only copy.
- Using `getAuthCookie`.
- Lune 0.x API changes between minor versions. Pin it.
- Properties Lune's reflection database doesn't know yet, from a newer engine, may round-trip imperfectly.

## Sources
- [Lune roblox library reference](https://lune-org.github.io/docs/api-reference/roblox), [examples](https://lune-org.github.io/docs/roblox/2-examples), and the net, process and fs API pages: fetched and read 2026-10-25.
- [Rojo porting guide](https://rojo.space/docs/v7/getting-started/existing-game/): suggests Lune for porting complex games.

## Evidence limits
Lune isn't installed, so neither recipe was run. The method names were confirmed from the official docs pages.

## Next exercise
After an approved install, run Recipe 1 on the scratch `lab.rbxl` and confirm it prints 0 and 0.

Related: [Track P index](INDEX.md) · [24 syncback](24%20Rojo%20syncback%20-%20pull%20a%20saved%20place%20into%20files%20for%20diffing.md) · [30 limits audit](30%20Offline%20script%20limits%20audit.md) · [33 Luau Execution](33%20Open%20Cloud%20Luau%20Execution%20recipe.md)
