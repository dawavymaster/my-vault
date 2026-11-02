> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Humanoid Name Display

> [!warning] Checked 2026-10-22
> [Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid), [HumanoidDisplayDistanceType](https://create.roblox.com/docs/reference/engine/enums/HumanoidDisplayDistanceType), [NameOcclusion](https://create.roblox.com/docs/reference/engine/enums/NameOcclusion), and [Character name/health display](https://create.roblox.com/docs/characters/name-health-display). The class page does not publish a default or a maximum for these four properties.

A name or health bar is drawn only when the `Humanoid` is inside a `Model` that also contains a `BasePart` named `Head`, and those two sit at the same level in the model. All four properties save.

`DisplayDistanceType` chooses whose distances count.

- `Viewer` uses this humanoid's own `NameDisplayDistance` and `HealthDisplayDistance` to decide which other humanoids it can see. The enum calls this the lowest priority. It is ignored when the other humanoid is `Subject` or `None`.
- `Subject` lets this humanoid control its own name and health bar. Others see them only inside this humanoid's two distances. The enum calls this the second highest priority.
- `None` hides this humanoid's name and health bar in every case. The enum calls this the highest priority.

The class page does not say which of those three is the default.

`NameDisplayDistance` and `HealthDisplayDistance` are the distances used with that mode. Both are floats. Their property blurbs say "distance" and do not name a unit, a default, or a maximum. The class-page sample calls a name distance of 100 "100 studs," and it says a health distance of 0 hides the health bar at every distance. The display guide's sample comments also call example values of 20 and 15 studs. Those numbers are examples. They are not a default and they are not a cap.

StarterPlayer is a different pair of properties. `StarterPlayer.NameDisplayDistance` and `StarterPlayer.HealthDisplayDistance` each default to 100 studs, and a `Player` copies those. The Humanoid class page does not publish that 100 as the humanoid default.

`NameOcclusion` controls hiding behind walls. The class page says it covers the name and the health bar, and that the choices are all names, enemy names, or no occlusion. If the local player has no humanoid, the class page says the property applies to the subject humanoid instead.

The enum items are `NoOcclusion`, `EnemyOcclusion`, and `OccludeAll`. Their sentences name humanoid names and do not mention the health bar. `NoOcclusion` skips the raycast. `EnemyOcclusion` and `OccludeAll` raycast, and a name label is not drawn that frame when the character's head is behind a solid part. The enum page does not say which value is the default, and it does not define "enemy."

The display guide says occlusion also hides the health bar. `EnemyOcclusion` hides the display only from humanoids on a different [[Teams and Spawn Locations|team]]. A part with `Transparency` above 0.99 does not occlude. A model that contains a humanoid does not occlude either.

> [!warning] The pages do not agree
> The class-page sample sets `DisplayDistanceType` to `Viewer`, then says a `NameDisplayDistance` of 100 makes that humanoid's name visible to other humanoids within 100 studs. `Viewer` uses the viewer's distances. `Subject` is the mode that uses the subject's distances.
> The enum items and the enum raycast describe names only. The class page and the display guide include the health bar.
> The enum page says the local player's `NameOcclusion` drives the raycast. The guide sets the property on the hidden character and treats that character's value as what hides it. The class page only moves the property onto the subject when the local player has no humanoid.

## Links
[[Humanoid Basics]] · StarterPlayer · [[Teams and Spawn Locations]] · [[Building and Physics]]
