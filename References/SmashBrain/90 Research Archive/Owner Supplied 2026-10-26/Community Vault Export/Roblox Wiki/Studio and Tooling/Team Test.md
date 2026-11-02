> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Team Test

> [!success] Checked 2026-10-22
> [Studio testing modes](https://create.roblox.com/docs/studio/testing-modes). Server & Clients and Team Test are separate dropdown options.

Server & Clients starts the local multi-client playtest. Team Test is the collaborative session. The page states a client count only for Server & Clients.

- Server & Clients launches multiple Studio sessions. One session acts as the server. Each other session acts as a client.
- Choose the number of client sessions before Play. The page says 1–2 is usually enough, and the maximum is eight client sessions.
- Play or `F7` starts that simulation. End Session from any of those sessions closes every simulated client and the simulated server.
- The Party Simulator section calls those players local test players. Changing the Server & Clients count adds or removes them from the simulated parties.
- The same page says `StudioTestService` can start a server with up to 8 simulated clients. That is the scripted path, and it is Studio-only.
- Team Test, in collaboration mode, opens a new Studio session with your character inserted. Other collaborators join by pressing Play from the mezzanine in their own Studio session. Only one team test can run at a time. End Session closes it and kicks the testers. This section states no client count.

> [!warning] The page does not call the server a local process
> Server & Clients says one Studio session acts as the server, and End Session calls that session a simulated server. The players are called local test players. The page never says the server is a local process.

## Links
[[Playtest Modes (Play, Play Here, Run)]] · [[Team Test and Multi-Client Testing]] · [[Team Create]] · [[Device Emulator]] · [[Studio and Tooling]]
