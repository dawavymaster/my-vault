> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Replication

Replication is the engine copying instances and property changes from the server to clients automatically. It mostly flows one way: server to client.

- Server changes to replicated containers (Workspace, ReplicatedStorage, ReplicatedFirst, Players, Lighting, Teams, SoundService, StarterGui etc.) are sent to every client.
- Client changes stay local, except a few exceptions like physics of parts the client owns and some character/animation data. See [[Client Changes Do Not Replicate]].
- Instances in ServerStorage and ServerScriptService never replicate. See [[What Replicates to Clients]].
- Replication is not instant; expect [[Replication Lag]] and use `WaitForChild` on the client.
- With StreamingEnabled, Workspace parts only replicate near the player.
- Attributes replicate like properties; values set on the client do not.
- Huge numbers of property changes per frame eat bandwidth. See [[Network Bandwidth Budgets]].

## Links
[[Networking and Security]] · [[Client-Server Model]] · [[What Replicates to Clients]] · [[Network Ownership of Parts]] · StreamingEnabled · [[Replication Lag]] · [[BaseParts]] · [[Roblox Wiki]]
