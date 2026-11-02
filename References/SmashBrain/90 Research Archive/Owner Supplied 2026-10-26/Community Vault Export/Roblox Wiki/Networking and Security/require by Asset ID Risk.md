> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# require by Asset ID Risk

`require(123456789)` loads a ModuleScript from the website at runtime. The module's owner can change it any time, so your server runs code you never reviewed.

- Server-only; works for modules you own or modules made publicly available.
- The classic backdoor vector: a hidden script requires a remote module that later gets updated with malicious code.
- Even trusted libraries can be hijacked if the owner's account is compromised.
- Safer: copy the module source into your game (or use [[Rojo]]/Wally packages with pinned versions) and review it.
- Audit your place for numeric `require` calls regularly. See [[Backdoors in Free Models]].

## Links
[[Networking and Security]] · [[Backdoors in Free Models]] · [[LoadStringEnabled Risks]] · [[ModuleScripts]] · [[Rojo]] · [[Roblox Wiki]]
