> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Client Triggered Instances

> [!success] Checked 2026-10-22
> [Securing the client-server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary).

ProximityPrompt, ClickDetector, and DragDetector are not remotes. An exploiter can still fire their events from any distance, including when `Enabled` is false or `MaxActivationDistance` is 0.

| Object | What the server actually checks |
|---|---|
| ProximityPrompt `Triggered` | Distance. Still do your own check for a reward. |
| ProximityPrompt hold and end events | Nothing. `HoldDuration` can be shortened on the client, and the server accepts a hold even when its own `HoldDuration` is 0. |
| ClickDetector | Nothing, on any event, even if it is not parented to a clickable part. |
| DragDetector drag events | `Enabled` and `PermissionPolicy`. Other properties are not checked. |
| DragDetector events inherited from ClickDetector | Nothing. |

`Enabled`, `MaxActivationDistance`, and `RequiresLineOfSight` can be changed on the client, so a replicated prompt is visible from anywhere on that machine.

Before the handler grants anything: the object is meant to be enabled, the character exists and is close enough on the server, the player is in a legal state, and the action is rate limited. See [[Rate Limiting Remotes]].

If the prompt sits on an unanchored part, the owner can drag that part onto their character and pass a distance check. Anchor it, or set network ownership, for anything that pays out. See [[Network Ownership of Parts]].

## Links
[[ProximityPrompts]] · [[DragDetector Permissions and Replication]] · [[Distance Checks]] · [[Rate Limiting Remotes]] · [[Never Trust the Client]] · [[Networking and Security]]
