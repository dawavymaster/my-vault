> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Server Authority

The server is the single source of truth for anything that matters: currency, inventory, damage, progression, and win conditions.

- The client sends *intent* ("I clicked buy", "I swung"), the server computes the *result*.
- Store player state in server-side tables or the server's data module, not in client-editable values.
- Client UI shows server state, pushed via remotes or replicated values (attributes, leaderstats set by the server).
- Combine with [[Client Prediction]] so the game still feels instant: show the result locally, then correct to the server's answer.
- Roblox's engine [[Server Authority Model]] (checked 2026-10-22) is the opt-in mode `Workspace.AuthorityMode = Server`. It is documented as the current model, not a beta. It predicts on the client and rolls back to the server. The prerequisites are streaming, deferred signals, fixed simulation, and the Input Action System player scripts. Currency and rewards still follow the bullets above even when that mode is off.
- Weakest spots when the engine mode is off: client-owned physics ([[Network Ownership of Parts]]) and any remote that trusts a client value.

## Links
[[Networking and Security]] · [[Never Trust the Client]] · [[Client-Server Model]] · [[Server Authority Model]] · [[Secure Currency Handling]] · [[Server Sanity Checks]] · [[Client Prediction]] · DataStoreService · [[Roblox Wiki]]
