> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Creator Store Models and Backdoors

The Creator Store (Toolbox in Studio) offers free models, meshes, audio and plugins. Useful for prototyping, but free models can hide malicious scripts called backdoors.

- **Backdoor:** hidden code that lets a stranger run commands in your game, usually via `require(someAssetId)`, `loadstring`, `getfenv`, or obfuscated strings.
- **Check every insert:** search the model in Explorer for Script/LocalScript/ModuleScript; delete any script you don't need.
- **Red flags:** scripts named like "Vaccine", "Fix" or "Weld"; long encoded strings; `require` with a number; scripts deep inside meshes.
- **Settings:** keep `LoadStringEnabled` off in ServerScriptService unless truly needed.
- **Prefer:** verified creators, Roblox-made assets and mesh-only models. Script yourself.
- **Licensing:** respect asset permissions; audio and meshes may be restricted.
- **Plugins** can do the same harm; only install from trusted creators.

## Links
[[Building and Physics]] · [[MeshParts]] · [[Importing 3D Models from Blender]] · [[Exploits and Cheaters]] · [[Server Authority]] · [[Studio Plugins]] · [[ModuleScripts]] · [[Roblox Wiki]]
