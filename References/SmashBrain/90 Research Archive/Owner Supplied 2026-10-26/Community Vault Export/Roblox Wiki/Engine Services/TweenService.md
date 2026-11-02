> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# TweenService

TweenService smoothly animates properties (Position, Size, Color, Transparency, CFrame and more) over time with easing.

- `TweenService:Create(instance, TweenInfo, goals)` returns a Tween; call `:Play()`, `:Pause()`, `:Cancel()`.
- `TweenInfo.new(time, easingStyle, easingDirection, repeatCount, reverses, delayTime)`. Defaults are 1 second, `Quad`, `Out`, repeat 0, reverses false, delay 0. `-1` repeats forever. The object cannot be edited after you create it. Checked 2026-10-22 on [TweenInfo](https://create.roblox.com/docs/reference/engine/datatypes/TweenInfo).
- A tween can move several properties at once. A second tween of the same property on the same instance cancels the first. The tween belongs to that one instance. Call `Create` again for another object.
- Compatible types are number, boolean, `CFrame`, `Rect`, `Color3`, `UDim`, `UDim2`, `Vector2`, `Vector2int16`, `Vector3`, and `EnumItem`.
- `tween.Completed:Wait()` chains the next step. `GetValue(alpha, style, direction)` samples an easing curve without creating a tween.
- Run UI and cosmetic tweens on the client. A server tween replicates the property every frame. See [[Join Load and Replication Cost]].
- Tweening an anchored part's CFrame does not carry standing players. Use a physics constraint for a moving platform.

```lua
local TS = game:GetService("TweenService")
TS:Create(frame, TweenInfo.new(0.25, Enum.EasingStyle.Back, Enum.EasingDirection.Out),
  {Size = UDim2.fromScale(0.4, 0.4)}):Play()
```

## Links
[[Engine Services]] - [[Join Load and Replication Cost]] - RunService - [[Lighting Service]] - [[ScreenGuis]] - [[BaseParts]] - [[Debris Service]] - [[Roblox Wiki]]
