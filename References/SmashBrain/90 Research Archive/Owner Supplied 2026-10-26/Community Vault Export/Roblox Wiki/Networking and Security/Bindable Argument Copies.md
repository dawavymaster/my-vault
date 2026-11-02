> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Bindable Argument Copies

> [!success] Checked 2026-10-22
> [Bindable events and callbacks](https://create.roblox.com/docs/scripting/events/bindable).

`Fire` does not yield. Each connected function gets its own thread, so one error does not stop the others. The connected functions do not run in a defined order.

Tables are copied. The listener does not get the same table identity, and a metatable is dropped. Non-string keys, including an Instance, become strings. A table that mixes numeric keys and string keys can lose entries. Do not put nil in an index.

A `BindableFunction` has one `OnInvoke`. A later assignment replaces the earlier one. If nothing is assigned, `Invoke` never resumes. A callback with no `return` gives back nil. The table it returns is also a copy.

Put a server bindable in `ServerScriptService` and a client bindable in `ReplicatedStorage`. Neither one crosses the network.

## Links
[[BindableEvents and BindableFunctions]] · [[Remote Payload Rules]] · [[ModuleScripts]] · [[Networking and Security]]
