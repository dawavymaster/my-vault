> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# What Replicates to Clients

A quick map of which containers the client can see. Anything the client can see, an exploiter can read.

- **Replicated to all clients**: Workspace (subject to StreamingEnabled), ReplicatedStorage, ReplicatedFirst, Lighting, Teams, SoundService, Chat-related services, Players.
- **Copied per player**: StarterGui -> PlayerGui, StarterPack -> Backpack, StarterPlayerScripts -> PlayerScripts.
- **Never replicated**: ServerStorage, ServerScriptService. Server `Script` source is not sent to clients.
- **LocalScripts and ModuleScripts in replicated places**: their bytecode is downloaded, so exploiters can decompile them. Never put secrets or trusted logic there.
- Player-specific data should go in a folder under the Player or via remotes, not in a shared place every client reads.

## Links
[[Networking and Security]] · [[Replication]] · [[Secrets in ServerStorage]] · [[Script Containers and Where Code Runs]] · [[Exploits and Cheaters]] · [[ModuleScripts]] · [[Roblox Wiki]]
