> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Backdoors in Free Models

Some Toolbox models and plugins hide scripts that give a stranger remote control of your server, usually via `require(assetId)` or `loadstring`.

- Signs: scripts inside meshes/parts named oddly ("Weld", "Vaccine", "Fix"), obfuscated code, long strings of numbers, `getfenv`, `require` with a numeric ID.
- Backdoors can add admin commands, insert inappropriate content (risking moderation of your game), or steal data.
- Search the whole game for `require(`, `loadstring`, and `getfenv` before publishing; Studio's Find All (Ctrl+Shift+F) helps.
- Only use assets from trusted creators; prefer meshes/parts without scripts.
- Malicious plugins can inject scripts too. See [[Studio Plugins]].

## Links
[[Networking and Security]] · [[require by Asset ID Risk]] · [[LoadStringEnabled Risks]] · [[Exploits and Cheaters]] · [[Studio Plugins]] · [[Roblox Studio]] · [[Community Standards]] · [[Roblox Wiki]]
