> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# FilteringEnabled History

FilteringEnabled (FE) was the Workspace switch that stopped client changes from replicating to the server. It has been forced on for all games since 2018.

- Before FE ("Experimental Mode"), any client could delete or change parts and everyone saw it, so exploiters could wreck servers.
- FE made the server the gatekeeper: clients only change their own local view.
- Roblox removed the option to turn it off in 2018; `Workspace.FilteringEnabled` is now deprecated and effectively always true.
- FE did not end exploiting. It moved the attack surface to [[RemoteEvents]], [[RemoteFunctions]], and physics owned by the client ([[Network Ownership of Parts]]).
- Old tutorials saying "make it FE compatible" just mean "use remotes and do the work on the server".

## Links
[[Networking and Security]] · [[Client-Server Model]] · [[Replication]] · [[Client Changes Do Not Replicate]] · [[Exploits and Cheaters]] · [[Roblox Wiki]]
