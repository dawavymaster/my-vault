> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# VRService

VRService exposes VR headset and controller tracking so experiences can support VR players.

- `VREnabled` is the check before you read a tracked frame. Checked 2026-10-22 on [VRService](https://create.roblox.com/docs/reference/engine/classes/VRService).
- `GetUserCFrame` is relative to the camera. The class sample scales the position by `Camera.HeadScale`, keeps the rotation, and then multiplies by the camera CFrame.
- `UserCFrameChanged` is the update. `RecenterUserHeadCFrame` recenters the view.
- `AvatarGestures` true lets the headset and controllers move the head and hands. Turn it off when that fights a custom animation.
- `AutomaticScaling` set to `World` changes `Camera.HeadScale` so a smaller avatar sees the world as larger.
- Roblox provides a default VR camera and controls; most games only need to make UI readable in VR (avoid tiny screen-edge text).
- VR is a small audience; test with the Studio VR emulator before investing.

```lua
local VR = game:GetService("VRService")
if VR.VREnabled then
  local head = VR:GetUserCFrame(Enum.UserCFrame.Head)
end
```

## Links
[[Engine Services]] - [[User Input Service]] - [[HapticService]] - GuiService - [[RunService Frame Events]] - [[Roblox Wiki]]
