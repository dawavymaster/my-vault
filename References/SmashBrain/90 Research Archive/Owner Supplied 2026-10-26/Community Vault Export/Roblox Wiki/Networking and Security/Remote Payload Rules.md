> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Remote Payload Rules

What survives being sent through a remote or bindable. Knowing this avoids "my table arrived empty" bugs.

- Tables are copied; metatables are stripped and identity is lost.
- Mixed tables (array part plus non-string keys) lose data; use either a pure array or string keys.
- Functions cannot be sent through remotes.
- Instances are sent as references; if the receiver cannot see the instance (not replicated, streamed out), it arrives as `nil`.
- Exploiters can send any type, including `NaN`, `math.huge`, huge strings, or deep tables. See [[Remote Argument Validation]].
- Keep payloads small and send IDs, not whole objects. See [[Network Bandwidth Budgets]].

## Links
[[Networking and Security]] · [[RemoteEvents]] · [[RemoteFunctions]] · [[BindableEvents and BindableFunctions]] · [[Type Checking Remote Arguments]] · [[Luau Tables]] · [[Roblox Wiki]]
