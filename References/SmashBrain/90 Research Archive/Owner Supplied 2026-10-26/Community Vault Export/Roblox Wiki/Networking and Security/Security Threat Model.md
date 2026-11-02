> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Security Threat Model

> [!success] Checked 2026-10-22
> [Security and cheat mitigation tactics](https://create.roblox.com/docs/scripting/security/security-tactics).

Ask this before a feature ships. The answers belong in the server, not in a LocalScript.

- If the client can send any value for every argument, what is the worst result?
- What if they fire it more than 1,000 times a second? What rate is actually legal?
- Can they use it to wreck someone else's game?
- What is the most CPU, memory, or DataStore budget it can burn?
- What is the least state you can replicate and still let the client draw it?

Put gameplay modules in ServerScriptService. A ModuleScript in ReplicatedStorage is readable, and the tactics page says exploiters can decompile it even when it never runs on the client. Workspace is the same kind of container.

The server decides the price, the balance, and whether the character is actually at the shop. The client asks. See [[Never Trust the Client]] for what the client is able to fake.

## Links
[[Never Trust the Client]] · [[Server Authority]] · [[Secrets in ServerStorage]] · [[Remote Argument Validation]] · [[Rate Limiting Remotes]] · [[Networking and Security]]
