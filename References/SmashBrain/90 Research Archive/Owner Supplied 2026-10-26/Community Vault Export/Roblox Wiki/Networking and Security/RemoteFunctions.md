> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# RemoteFunctions

> [!success] Checked 2026-10-22
> [RemoteFunction](https://create.roblox.com/docs/reference/engine/classes/RemoteFunction) and [Remote events and callbacks](https://create.roblox.com/docs/scripting/events/remote).

`InvokeServer` yields until the server callback returns. It only works from a `LocalScript`. The server callback's first argument is the real `Player`. If you assign more than one callback, only the last one runs.

`InvokeClient` is supported. It only works from a `Script`. If the client errors, the server errors too. If the client disconnects during the call, `InvokeClient` throws. If the client callback does not return a value, the server yields forever. The class page still recommends `FireClient` when the server does not need a result. See [[InvokeClient Dangers]].

A missing `OnServerInvoke` or `OnClientInvoke` does not yield forever. The events guide queues the invocation until a callback is assigned. That queue has the same kind of limits as a [[RemoteEvents|RemoteEvent]] queue: limited in count and memory. The guide does not publish those numbers. The `RemoteEvent` class page says a reliable remote buffers a large number of events, then logs `Remote event invocation discarded`.

Neither page publishes a byte size for a reliable remote. The only payload byte limit they name is the [[UnreliableRemoteEvent]] drop at 1,000 bytes. Do not treat that number as a `RemoteFunction` cap.

Invocations and responses are retransmitted while both sides stay connected. One thread can have only one call in flight, because the call yields. Other threads can invoke at the same time, and a yielding callback can return out of order. Order against a `RemoteEvent` is not guaranteed.

If the result is not needed, use a `RemoteEvent`. Still validate arguments. See [[Remote Argument Validation]] and [[Rate Limiting Remotes]].

## Links
[[Networking and Security]] · [[RemoteEvents]] · [[InvokeClient Dangers]] · [[UnreliableRemoteEvent]] · [[Remote FireServer Budget]] · [[Remote Payload Rules]] · [[Remote Argument Validation]] · [[Rate Limiting Remotes]] · [[Roblox Wiki]]
