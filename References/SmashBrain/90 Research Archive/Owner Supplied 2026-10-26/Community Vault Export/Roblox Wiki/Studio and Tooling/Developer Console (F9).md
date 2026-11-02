> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Developer Console (F9)

The Developer Console is the in-game debug panel, opened with F9 (or typing `/console` in chat) in a live server or Studio test. It shows logs, memory, network and script stats for both client and server.

- **Tabs**: Log, Memory, Network, Scripts, Data Stores, Server Jobs, Action Bindings, [[MicroProfiler]] (exact list varies).
- **Client vs Server**: a toggle switches views. Server data shows only for users with edit permission on the game.
- **Log**: the live-game version of the [[Output Window]]; best place to see errors players hit.
- **Memory**: memory by category (Luau heap, instances, graphics, sounds). See [[Memory Usage Tools and Luau Heap]].
- **Network**: data sent/received per remote. Great for finding spammy [[RemoteEvents]].
- **Server command line**: editors can run Luau on the live server from the Log tab. Powerful and risky.
- **Gotchas**:
  - Normal players only see client logs, never server ones.
  - Numbers in Studio differ from live servers; check in a real server.
  - On mobile, open it via chat `/console`.

## Links
[[Studio and Tooling]] | [[Roblox Wiki]] | [[Output Window]] | [[MicroProfiler]] | [[Memory Usage Tools and Luau Heap]] | [[Script Profiler]] | [[RemoteEvents]]
