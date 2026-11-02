> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Playtest Modes (Play, Play Here, Run)

Studio's Test tab has three solo playtest modes. Each starts a local server and (except Run) a client with your character.

- **Play (F5)**: spawns you at a SpawnLocation like a real join. Runs a server and a client in one window; use the Client/Server toggle to switch which view the Explorer shows.
- **Play Here**: same as Play, but spawns your character where the camera is. Great for testing one spot of a big map.
- **Run (F8)**: simulates the server only, no character, no client scripts. Good for physics and server logic.
- **Stop (Shift+F5)**: ends the test and throws away any changes made during it.
- **Pause / resume**: available from the Test tab, works with the [[Luau Debugger Breakpoints and Watch|debugger]].
- **Gotchas**:
  - Changes made while testing are lost on Stop. To keep one, copy it, stop, then paste.
  - Solo Play hides some network issues (latency is near zero). Use [[Team Test and Multi-Client Testing]] for [[RemoteEvents]] timing.
  - DataStores only work with [[Game Settings Security Options|API access]] turned on.
  - `RunService:IsStudio()` returns true in all modes.
- Combine with [[Device Emulator]] to test phone layouts.

## Links
[[Studio and Tooling]] | [[Roblox Wiki]] | [[Team Test and Multi-Client Testing]] | [[Device Emulator]] | [[Output Window]] | [[Client-Server Model]] | RunService
