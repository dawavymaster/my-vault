> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# UnreliableRemoteEvent

A remote event that may drop or reorder messages in exchange for lower latency and bandwidth. Same API as [[RemoteEvents]].

- Use for data that is quickly outdated: cursor/aim direction, cosmetic VFX triggers, frequent position hints.
- Do not use for anything that must arrive: purchases, damage results, inventory changes.
- Payloads larger than 1000 bytes are dropped. Studio logs how many bytes you went over. Buffers are compressed before send, so `buffer.len` is not the size the limit sees. Checked 2026-10-22 on [UnreliableRemoteEvent](https://create.roblox.com/docs/reference/engine/classes/UnreliableRemoteEvent).
- `FireServer` shares a budget of about 500 calls per second per client with every other unreliable remote. See [[Remote FireServer Budget]].
- Arrival is not guaranteed, and order is not guaranteed, even when you did call `FireClient` or `FireServer`.
- Methods: `FireServer`, `FireClient`, `FireAllClients`. Events: `OnServerEvent`, `OnClientEvent`. The first server argument is still the real `Player`.
- Still needs [[Remote Argument Validation]] and [[Rate Limiting Remotes]] on the server side.
- Helps stay inside [[Network Bandwidth Budgets]] because dropped packets are not resent.

## Links
[[Networking and Security]] · [[RemoteEvents]] · [[Remote FireServer Budget]] · [[Network Bandwidth Budgets]] · [[Client Prediction]] · [[Remote Payload Rules]] · RunService · [[Roblox Wiki]]
