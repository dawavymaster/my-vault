> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Replication Lag

The delay between a change on one side and it appearing on the other. Every remote and replicated property is affected.

- Total delay is roughly network ping plus server frame time plus queueing from bandwidth pressure.
- Other players' characters are shown slightly in the past and interpolated.
- Instances created on the server may not exist on the client yet when a remote referencing them arrives; send after creation or use `WaitForChild`.
- Rapid server property changes may be merged; the client may skip intermediate values.
- Hide lag with [[Client Prediction]], and be fair with [[Latency Compensation]].
- High lag inflates false positives in movement checks; see [[Speed and Fly Detection]].

## Links
[[Networking and Security]] · [[Replication]] · [[Ping and GetNetworkPing]] · [[Client Prediction]] · [[Latency Compensation]] · [[Network Bandwidth Budgets]] · [[Roblox Wiki]]
