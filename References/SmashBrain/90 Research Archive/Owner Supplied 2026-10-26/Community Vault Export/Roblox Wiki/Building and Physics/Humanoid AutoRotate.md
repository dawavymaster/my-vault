> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Humanoid AutoRotate

> [!warning] Checked 2026-10-22
> [Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid) and [RotationType](https://create.roblox.com/docs/reference/engine/enums/RotationType). The two pages do not describe `CameraRelative` the same way.

`AutoRotate` true makes the model gradually turn to face the direction it is moving. False leaves the model in its current rotation unless a rotating force is applied to `HumanoidRootPart`. The property saves. The class page does not state its default.

For a player character, `UserGameSettings.RotationType` also affects that turn. The property table says this only while `AutoRotate` is true:

- `CameraRelative` faces the camera. The context cell limits that to first person or shift-lock.
- `MovementRelative` is named, and the behavior cell is blank.

The enum page says `MovementRelative` is the default, and the body follows the movement direction. It says `CameraRelative` keeps the body aligned with the camera look the whole time, including when the character is not moving. That page does not mention first person, shift-lock, or `AutoRotate`. Keep both descriptions.

The setting itself is on [[User Game Settings]].

## Links
[[Humanoid Basics]] · [[User Game Settings]] · [[Player Camera Mode]] · [[Humanoid MoveTo]] · [[Building and Physics]]
