> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Script Capabilities

> [!warning] Client beta
> Checked 2026-10-22. [Script capabilities](https://create.roblox.com/docs/scripting/capabilities). The page says this is experimental. Turn it on by setting `SandboxedInstanceMode` from Default to Experimental. This is not the Studio plugin permission prompt. See [[Plugin Security and Permissions]].

A sandboxed Model, Folder, or Script limits what scripts inside it can do. The `Capabilities` set is the allow list. A nested sandbox only keeps the capabilities both containers share. An empty overlap means no capabilities.

Missing a capability errors. The message names the action and the first missing capability. `getfenv` and `setfenv` are not available inside a sandbox.

Useful limits:

- `RunClientScript` and `RunServerScript` decide whether that script is allowed to start. A ModuleScript does not need them to be required.
- Without `AccessOutsideWrite`, lookups outside the container return nil, and events pass nil instead of an outside Instance. The script can still call `GetService`. The page says to avoid granting this capability.
- `CreateInstances` is required for `Instance.new`, `fromExisting`, and `Clone`, and the class still needs its own engine capability.
- `LoadString` still also needs the server `LoadStringEnabled` switch.
- `LoadUnownedAsset` is `require` by asset id or `AssetService:LoadAssetAsync`.
- `HttpService:JSONEncode`, `JSONDecode`, and `GenerateGUID` need no extra capability. Other HTTP calls need `Network`.

A Bindable or Remote callback runs with the capabilities of the script that connected it, not the script that fires it. A sandboxed script cannot fire a Bindable or Remote whose container has a wider capability set.

Requiring a ModuleScript from outside the sandbox does not give the module `AccessOutsideWrite` for the whole call in the way people expect: the called function can see the caller's instances. Other capability checks still apply. Prefer a Bindable when the sandbox should not inherit the caller's world.

A Script can only be reparented into a container with the same capabilities or a subset.

## Links
[[Plugin Security and Permissions]] · [[LoadStringEnabled Risks]] · [[require by Asset ID Risk]] · [[Backdoors in Free Models]] · [[AssetService]] · [[Networking and Security]]
