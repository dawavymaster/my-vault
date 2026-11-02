> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Client Changes Do Not Replicate

When a LocalScript changes the world, only that player sees it. This is the most common beginner bug and the core of Roblox security.

- Creating, deleting, or recoloring a part from a LocalScript does not affect the server or other players.
- Setting a leaderstats value on the client changes only the local display; the server value is unchanged.
- **Exceptions**: physics of parts the client has network ownership of (including its own character), Humanoid state/animations played on the local character, and some sound/tool behaviors.
- Use this on purpose for local-only effects (VFX, UI, client-only decorations).
- If others must see it, fire a remote and let the server do it.

## Links
[[Networking and Security]] · [[Replication]] · [[Network Ownership of Parts]] · [[RemoteEvents]] · [[Physics Exploits]] · [[FilteringEnabled History]] · [[Roblox Wiki]]
