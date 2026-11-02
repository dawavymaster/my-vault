> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Script vs LocalScript vs ModuleScript

The three script types decide *where* code runs, which decides what it can be trusted with.

- **Script**: runs on the server (with `RunContext = Legacy` or `Server`), or on clients if `RunContext = Client`. Trusted when server-side.
- **LocalScript**: runs on one client, only in client containers (PlayerScripts, PlayerGui, Backpack, character, ReplicatedFirst). Untrusted.
- **ModuleScript**: does not run by itself; runs when `require`d, on whichever side required it. Each side gets its own copy and state.
- A module in ReplicatedStorage is readable by exploiters even if only the server uses it; server-only modules go in ServerScriptService/ServerStorage.
- See [[Script Containers and Where Code Runs]] and [[RunContext Property]].

## Links
[[Networking and Security]] · [[Script Containers and Where Code Runs]] · [[RunContext Property]] · [[Client-Server Model]] · [[ModuleScripts]] · [[Luau]] · [[Roblox Wiki]]
