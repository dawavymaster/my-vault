> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# RunContext Property

`Script.RunContext` chooses where a Script runs regardless of its container: `Legacy`, `Server`, `Client`, or `Plugin`.

- `Legacy` (default): old behavior, runs on the server only in server-run containers like Workspace and ServerScriptService.
- `Server`: runs on the server in any container that the server sees (including ReplicatedStorage).
- `Client`: runs on every client in any replicated container, e.g. ReplicatedStorage or Workspace, like a LocalScript that does not need StarterPlayerScripts.
- Careful: a `Server` or `Client` Script in ReplicatedStorage runs automatically, which surprises people who put it there "for storage".
- Client RunContext scripts are still client code: untrusted and readable.

## Links
[[Networking and Security]] · [[Script vs LocalScript vs ModuleScript]] · [[Script Containers and Where Code Runs]] · [[Client-Server Model]] · [[Never Trust the Client]] · [[Roblox Wiki]]
