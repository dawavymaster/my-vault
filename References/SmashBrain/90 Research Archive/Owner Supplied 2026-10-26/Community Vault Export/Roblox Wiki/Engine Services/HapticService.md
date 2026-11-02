> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# HapticService

> [!warning] Superseded for new work
> Checked 2026-10-22. [HapticService](https://create.roblox.com/docs/reference/engine/classes/HapticService) says to use [[HapticEffect]].

HapticService sets motor intensity on gamepads, VR controllers, and phones. It runs only in a LocalScript, a ModuleScript required by one, or a Script whose `RunContext` is Client.

- `IsVibrationSupported` and `IsMotorSupported` check the device before `SetMotor`.
- `SetMotor` uses the first number in its values argument. The page does not publish a 0 to 1 cap. The user's haptic setting scales the output. `GetMotor` returns nil until `SetMotor` has been called.
- Almost every example passes `UserInputType.Gamepad1`. That value is mapped to the device.
- Turn the motor off after a short time. A stuck vibration is the failure mode.

```lua
local HS = game:GetService("HapticService")
local pad = Enum.UserInputType.Gamepad1
if HS:IsVibrationSupported(pad) then
  HS:SetMotor(pad, Enum.VibrationMotor.Large, 0.6)
  task.delay(0.15, HS.SetMotor, HS, pad, Enum.VibrationMotor.Large, 0)
end
```

## Links
[[HapticEffect]] - [[Engine Services]] - ContextActionService - [[User Input Service]] - [[VRService]] - [[task Library]] - [[Roblox Wiki]]
