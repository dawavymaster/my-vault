> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Remote FireServer Budget

> [!success] Checked 2026-10-22
> [RemoteEvent](https://create.roblox.com/docs/reference/engine/classes/RemoteEvent) and [UnreliableRemoteEvent](https://create.roblox.com/docs/reference/engine/classes/UnreliableRemoteEvent).

`FireServer` is limited to about 500 calls per second per client. [[RemoteEvents]] share one pool. [[UnreliableRemoteEvent]] calls share a separate pool of about 500. The two types do not spend each other's budget. Server `FireClient` and `FireAllClients` are not described by this client limit.

A recurring aim or position remote will hit the cap if it fires every frame on a high frame rate. Send less often. The page calls 500 approximate.

If nothing is connected, the log can say `Remote event invocation discarded`. A reliable remote buffers a large number of events before that error. An unreliable remote does not make that buffering claim.

## Links
[[RemoteEvents]] · [[UnreliableRemoteEvent]] · [[Rate Limiting Remotes]] · [[Networking and Security]]
