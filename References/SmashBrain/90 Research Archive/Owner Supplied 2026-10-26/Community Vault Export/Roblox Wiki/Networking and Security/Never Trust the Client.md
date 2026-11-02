> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Never Trust the Client

> [!success] Checked 2026-10-22
> [Security and cheat mitigation tactics](https://create.roblox.com/docs/scripting/security/security-tactics).

Assume every client is modified. The tactics page says a determined exploiter can:

- Decompile any replicated LocalScript, and any ModuleScript that was replicated, even if that module never runs on the client.
- Take network ownership of their character and of unanchored parts.
- Fire `Touched` and `ProximityPrompt` activations at any range and any rate.
- Move their character and change local physics.
- Fire remotes at any rate with any arguments. They cannot change the first `Player` argument on the server.
- Change their local DataModel without the events you expected to see.
- Change any LocalScript that is running.

So: never send prices, rewards, damage, or "I won" from the client. Never hide secrets in replicated places. A button greyed out on the client is UX. The server still checks [[Remote Argument Validation]], [[Server Sanity Checks]], distance, and [[Rate Limiting Remotes]].

Design questions for a new feature are on [[Security Threat Model]].

## Links
[[Networking and Security]] · [[Security Threat Model]] · [[Server Authority]] · [[Exploits and Cheaters]] · [[Remote Argument Validation]] · [[What Replicates to Clients]] · [[Client-Side Anti-Cheat Limits]] · [[ProximityPrompts]] · [[Roblox Wiki]]
