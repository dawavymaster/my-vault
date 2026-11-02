> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Movement Validation

> [!warning] The movement page and the server-authority guide disagree
> Checked 2026-10-22. [Network ownership, movement validation, and physics](https://create.roblox.com/docs/scripting/security/network-ownership). That page still says server authority is in beta and "will be released soon." The [server authority guide](https://create.roblox.com/docs/projects/server-authority) documents `Workspace.AuthorityMode = Server`. Confirm the property in Studio before you treat either sentence as the rollout status. See [[Server Authority Model]].

Clients own their character physics until that mode is on. A distance-over-time check is enough for a ground shooter and fails for vehicles, flight, and knockback. Latency makes honest position updates arrive in bursts.

What the page says works in practice:

- Average position over time. A single sample flags unstable connections.
- A leaky bucket allows a burst and flags a sustained cheat. A hard cutoff on one frame does the opposite.
- Project onto the plane that matters. For ground movement, use XZ so a jump is not a teleport.
- Games that teleport on purpose need an exemption the server sets, not a remote the client sends.
- Tune how often you sample, how much error you allow, and what you do on a hit. There is no universal number.

[[Speed and Fly Detection]] is that heuristic. It is not a proof. Rewards should not depend on the client having walked somewhere the server never checked.

## Links
[[Physics Exploits]] · [[Network Ownership of Parts]] · [[Speed and Fly Detection]] · [[Teleport Detection]] · [[Server Authority Model]] · [[Networking and Security]]
