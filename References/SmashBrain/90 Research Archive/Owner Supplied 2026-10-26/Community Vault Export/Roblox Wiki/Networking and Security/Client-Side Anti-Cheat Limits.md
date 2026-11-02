> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Client-Side Anti-Cheat Limits

LocalScript anti-cheats can be deleted, disabled, or hooked by an exploiter, so they only stop low-effort cheaters.

- The exploiter controls the client environment, including your detection code and the remote it reports to.
- "Heartbeat" checks (client must ping the server) can be faked by replaying the ping.
- Still useful as a cheap filter for script kiddies and for catching obvious tampering early.
- Never make security decisions based only on client reports; confirm on the server.
- Spend effort on server checks first. See [[Anti-Cheat Design]].

## Links
[[Networking and Security]] · [[Anti-Cheat Design]] · [[Never Trust the Client]] · [[Exploit Executors]] · [[Server Authority]] · [[Roblox Wiki]]
