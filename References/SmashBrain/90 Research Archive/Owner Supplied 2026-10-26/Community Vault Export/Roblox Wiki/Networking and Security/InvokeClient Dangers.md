> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# InvokeClient Dangers

`RemoteFunction:InvokeClient` makes the server wait on a client, and clients are untrusted. Avoid it.

- An exploiter can make the client callback yield forever, so the server thread hangs and never resumes.
- If the player leaves mid-call or the callback errors, the server call errors.
- The returned value is client-controlled, so it can be any type or a lie.
- Use a [[RemoteEvents|RemoteEvent]] both ways instead: server fires, client fires a reply, server matches it with a timeout.
- If you must use it, wrap in `task.spawn` + `pcall` and add your own timeout so nothing important waits on it.

```lua
-- Prefer: request/reply with two RemoteEvents and a timeout
Remotes.AskChoice:FireClient(player, options)
```

## Links
[[Networking and Security]] · [[RemoteFunctions]] · [[RemoteEvents]] · [[Never Trust the Client]] · [[Server Authority]] · [[task Library]] · [[Roblox Wiki]]
