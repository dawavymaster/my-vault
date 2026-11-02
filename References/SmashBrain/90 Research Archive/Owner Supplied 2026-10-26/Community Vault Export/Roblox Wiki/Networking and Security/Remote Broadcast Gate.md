> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Remote Broadcast Gate

> [!success] Checked 2026-10-22
> [Securing the client-server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary).

`FireAllClients` and `FireClient` repeat whatever you pass them. If the handler forwards a client argument, every other client runs it.

A spell, emote, or chat relay has to check, on the server, before the broadcast:

- The type is the one you expect. A table standing in for a Vector3 is not a Vector3.
- Numbers are finite. `math.isfinite` is the check the page names. A range test does not reject NaN, because every comparison with NaN is false. On a Vector3, a component that is not equal to itself is NaN.
- The player is allowed to do it, and they are inside the range on the server.
- A per-player limit is holding. Spam of a sound or a camera shake is a grief, not just a wasted remote.

Drop the request. Do not echo the bad payload back.

The same page says not to `require`, delete, or load an asset from a path the client picked. Check the class and the parent of any Instance, not only `typeof`.

## Links
[[RemoteEvents]] · [[Type Checking Remote Arguments]] · [[Rate Limiting Remotes]] · [[Distance Checks]] · [[Networking and Security]]
