> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Preferred Input

> [!warning] Checked 2026-10-22
> [UserInputService.PreferredInput](https://create.roblox.com/docs/reference/engine/classes/UserInputService#PreferredInput) and [PreferredInput](https://create.roblox.com/docs/reference/engine/enums/PreferredInput). The five device flags stay on [[Input Devices]].

`PreferredInput` is the primary input a player is likely using. The description calls the property read-only. The dump lists the access as ReadWrite, write security `None`, `can_load` false, and `can_save` true. The page does not publish a starting value for the property.

The enum lists four items.

- `KeyboardAndMouse` (0) means the player has connected or most recently interacted with a keyboard or mouse.
- `Gamepad` (1) means the player has connected or most recently interacted with a gamepad.
- `Touch` (2) means the device has touch capability and no other input method is available or was recently interacted with.
- `MicroGamepad` (3) means the player has connected or most recently interacted with a gamepad that has no thumbstick, such as a TV remote or another limited-input gamepad, and no standard gamepad is currently connected.

A touch-enabled device assumes touch is the default input. Connecting a bluetooth keyboard, mouse, or gamepad can switch the property to that input. The most recent interaction with a connected gamepad or keyboard and mouse can switch it again. The page's sample listens to `GetPropertyChangedSignal("PreferredInput")`. That sample names `Touch`, `Gamepad`, and `KeyboardAndMouse`. It does not name `MicroGamepad`.

The same page's scenario table:

- A phone with no other connected devices stays on `Touch`.
- A mobile device with a bluetooth keyboard and mouse, and no gamepad, is `KeyboardAndMouse`.
- A tablet with a bluetooth gamepad, and no keyboard or mouse, is `Gamepad`.
- An Xbox or PlayStation with a bluetooth keyboard and mouse, after the player most recently used the keyboard or mouse, is `KeyboardAndMouse`.
- A Windows or Mac PC with a gamepad, after the player most recently used the gamepad, is `Gamepad`.

> [!warning] The dump and the description do not say the same thing
> The description says the property is read-only. The dump says ReadWrite with write security `None`.

## Links

[[Input Devices]] · [[User Input Service]] · [[UI and Interface]]
