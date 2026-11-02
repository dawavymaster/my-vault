> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Team Test and Multi-Client Testing

Studio can start a local server with several fake clients, and in [[Team Create]] it can start a shared test server that teammates join together.

- **Local multi-client**: Test tab > Clients and Servers > choose number of players > Start. Opens one server window and N client windows (Player1, Player2...).
- **Team Test**: in a Team Create place, Test tab > Team Test. Starts a cloud test server with the current edits; collaborators click Join.
- **Use for**: trading, parties, PvP, leaderboards, anything with [[RemoteEvents]] between players, and checking [[Replication]].
- **Cleanup**: "Cleanup" or closing the server window stops all clients.
- **Gotchas**:
  - Each client is a full Studio window; 3-4 clients can be heavy on RAM.
  - Local multi-client players have fake negative user IDs, so ownership checks for game passes behave differently.
  - Team Test servers time out after a while with nobody in them.
  - Data saved during tests is real if API access is on.
- For live-like latency, add Network simulation in Studio settings (incoming replication lag).

## Links
[[Studio and Tooling]] | [[Roblox Wiki]] | [[Playtest Modes (Play, Play Here, Run)]] | [[Team Create]] | [[Device Emulator]] | [[Replication]] | [[RemoteEvents]]
