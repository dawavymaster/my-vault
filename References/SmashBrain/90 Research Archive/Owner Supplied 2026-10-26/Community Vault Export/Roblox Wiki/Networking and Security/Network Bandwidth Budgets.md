> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Network Bandwidth Budgets

Each client has limited network throughput; going over it causes delayed replication, rubber-banding, and high ping.

- Big costs: firing remotes every frame, changing many properties per frame on the server, lots of unanchored physics parts, huge tables in remotes.
- Send events on change, not every frame. Batch updates (send one table every 0.1-0.2 s).
- Send IDs and small numbers, not whole data blobs. See [[Remote Payload Rules]].
- Do cosmetic animation (tweens, spinning coins) on the client instead of the server.
- Use [[UnreliableRemoteEvent]] for frequent droppable data.
- Measure: Developer Console (F9) network stats and the Studio network/stats panels; keep per-player traffic modest (tens of KB/s at most).

## Links
[[Networking and Security]] · [[Replication Lag]] · [[UnreliableRemoteEvent]] · StreamingEnabled · [[Remote Payload Rules]] · [[MicroProfiler]] · TweenService · [[Roblox Wiki]]
