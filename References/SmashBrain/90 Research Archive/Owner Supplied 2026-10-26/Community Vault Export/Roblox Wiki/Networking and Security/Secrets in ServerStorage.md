> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Secrets in ServerStorage

Anything sensitive (API keys, admin lists, loot tables, anti-cheat thresholds) must live where clients cannot read it: ServerStorage or ServerScriptService.

- ServerStorage and ServerScriptService never replicate. See [[What Replicates to Clients]].
- ReplicatedStorage, Workspace, and LocalScripts are fully readable by exploiters, including ModuleScript source.
- Prefer the Secrets Store (`HttpService:GetSecret`) for API keys; it also keeps keys out of place files shared with collaborators.
- Never commit keys to a public Git repo or paste them into free models.
- Shared config modules: split into a public part (ReplicatedStorage) and a private part (ServerStorage).

## Links
[[Networking and Security]] · [[HTTP Request Security]] · [[What Replicates to Clients]] · [[Script Containers and Where Code Runs]] · [[HttpService]] · [[Rojo]] · [[Roblox Wiki]]
