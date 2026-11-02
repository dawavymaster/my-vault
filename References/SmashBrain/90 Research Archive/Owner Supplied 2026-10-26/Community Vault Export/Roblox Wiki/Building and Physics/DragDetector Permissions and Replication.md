> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# DragDetector Permissions and Replication

> [!success] Released
> Checked 2026-10-22. [3D drag detectors](https://create.roblox.com/docs/ui/3D-drag-detectors).

`PermissionPolicy` decides who can grab a [[DragDetector]].

| Policy | Who |
|---|---|
| `Everybody` | Default. Any player. |
| `Nobody` | No player. |
| `Scriptable` | A function from `SetPermissionPolicyFunction(player, part)`. If you forget to register one, or it returns a bad value, nobody can drag. |

`RunLocally` false (default): the client reads input and the server performs the drag. Event handlers and registered functions belong in server Scripts.

`RunLocally` true: nothing about the drag replicates. Handlers belong in client scripts, and you fire a remote yourself if the server must know. That mode is the one exploiters can lie about. Use it for a local preview, not for awarding an item.

The client-server boundary page, checked the same day, says drag events honor `Enabled` and `PermissionPolicy`, and that events inherited from `ClickDetector` do not. Other properties are not checked on the server. See [[Client Triggered Instances]].

## Links
[[DragDetector]] · [[Client Triggered Instances]] · [[Never Trust the Client]] · [[RemoteEvents]] · [[Server Authority Model]] · [[Building and Physics]]
