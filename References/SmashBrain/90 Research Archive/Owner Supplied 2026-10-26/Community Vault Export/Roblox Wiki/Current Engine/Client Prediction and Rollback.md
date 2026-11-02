> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Client Prediction and Rollback

> [!success] Released
> Checked 2026-10-22. [Server authority model](https://create.roblox.com/docs/projects/server-authority).

How [[Server Authority Model]] hides latency.

- The client simulates a few frames ahead of the last known server state and shows that immediately.
- How far ahead depends on the latency between that client and the server.
- When the authoritative frame arrives, the client compares it to what it predicted for that same frame.
- On a mismatch it resets to the server frame and resimulates the frames in between, replaying local inputs.
- Other players' actions cannot be predicted, so some corrections are expected. A stun you did not know about is the docs' example.
- A visible snap means the correction was large. Smooth it in the render step, not by trusting the client position. See [[Server Authority Effects]].

The older notes [[Client Prediction]] and [[Latency Compensation]] describe the idea in general. This note is the engine's built-in version under `AuthorityMode = Server`.

## Links
[[Server Authority Model]] · [[BindToSimulation]] · [[Simulation Time]] · [[Client Prediction]] · [[Latency Compensation]] · [[Current Engine]]
