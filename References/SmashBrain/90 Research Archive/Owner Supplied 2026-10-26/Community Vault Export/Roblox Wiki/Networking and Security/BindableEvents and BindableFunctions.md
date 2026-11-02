> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# BindableEvents and BindableFunctions

Bindables send messages between scripts on the same side (server to server, or client to client). They never cross the network.

- `BindableEvent:Fire(...)` / `.Event`; `BindableFunction:Invoke(...)` / `.OnInvoke`.
- Useful for loose coupling between server systems, but a [[ModuleScripts|ModuleScript]] with a signal or direct function call is usually simpler and keeps types.
- Arguments are copied. Tables lose metatables, identity, and mixed keys. See [[Bindable Argument Copies]].
- A client-side bindable is fully controllable by exploiters, so do not use it as a security gate.
- Not a substitute for [[RemoteEvents]] when crossing client and server.

## Links
[[Networking and Security]] · [[Bindable Argument Copies]] · [[RemoteEvents]] · [[RemoteFunctions]] · [[Remote Payload Rules]] · [[ModuleScripts]] · [[Script vs LocalScript vs ModuleScript]] · [[Roblox Wiki]]
