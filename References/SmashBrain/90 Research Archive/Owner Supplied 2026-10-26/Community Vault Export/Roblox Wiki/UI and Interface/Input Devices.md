> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Input Devices

> [!warning] Checked 2026-10-22
> [UserInputService](https://create.roblox.com/docs/reference/engine/classes/UserInputService). `KeyboardEnabled`, `MouseEnabled`, `TouchEnabled`, `GamepadEnabled`, and `VREnabled` are on that class page. Lock modes stay on [[Mouse Behavior]].

`true` means that input is available, except for VR. `KeyboardEnabled` true means a keyboard is available, so `IsKeyDown` and `GetKeysPressed` can be used. `MouseEnabled` true means a mouse is available, so `GetMouseLocation` can be used. `TouchEnabled` true means a touch screen is available, so `TouchStarted` and `TouchMoved` can be used. `GamepadEnabled` true means a gamepad is available, so `GetConnectedGamepads` can be used. `VREnabled` true means the user is using a virtual reality device, and then the VR members are on [[VRService]].

`TouchScreenEnabled` is a different property. It is read-only, `RobloxScriptSecurity`, and defaults to false. The engine sets it true on a device with a physical touch screen. `TouchEnabled` reports false on some touch-capable desktop hardware, such as a Windows laptop with a touch screen, so those devices are not switched to mobile-style controls. `TouchScreenEnabled` is the property that reflects the device's true touch capability.

`GetConnectedGamepads` returns the gamepads that are connected, as an array of `UserInputType`. The array is empty when none are connected. The page publishes no count. `GetGamepadConnected` checks one `UserInputType`. `GamepadConnected` fires when a gamepad is connected to the client. `GamepadDisconnected` fires when one is disconnected.

A gamepad can connect or disconnect while the client is running, because those two events fire then. `PreferredInput` also changes when a player connects a bluetooth keyboard, mouse, or gamepad, and when they most recently use one of those. The page's sample listens to `GetPropertyChangedSignal("PreferredInput")` for that change during play. The five enabled properties do not say they become true when a device is connected later.

> [!warning] The dump and the descriptions do not say the same thing
> Each of the five properties is described as what the device has, or, for VR, that the user is using a headset. The property dumps list the access as ReadWrite, `can_load` false, and `can_save` true. The descriptions do not say a script write changes the device.

## Links
[[Mouse Behavior]] · [[User Input Service]] · [[VRService]] · [[UI and Interface]]
