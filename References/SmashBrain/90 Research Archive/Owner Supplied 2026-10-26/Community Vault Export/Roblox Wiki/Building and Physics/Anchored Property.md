> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Anchored Property

`BasePart.Anchored = true` freezes a part in place: the physics engine never moves it, and gravity and collisions do not affect it.

- **Use for:** all static map geometry. Anchored parts are much cheaper for the physics engine.
- **Moving anchored parts:** set `CFrame` directly or tween it with TweenService. They teleport each step, so riders on a moving anchored platform do not get carried unless you add velocity yourself.
- **Assemblies:** if any part in a rigidly joined group is anchored, the whole [[Physics Assemblies|assembly]] is anchored. If that joint breaks, physics applies to the free part again.
- **Touched:** two anchored parts never fire `Touched` on each other. An anchored part can still have a nonzero [[Assembly Velocity|assembly velocity]].
- **Ownership:** a server change to `Anchored` changes network ownership. Ownership cannot be set while the part is anchored.
- **Gotcha:** a forgotten unanchored part falls through the map or flies off at runtime. Check the map before publishing.
- **Network ownership** cannot be set on anchored parts.

```lua
for _, d in workspace.Map:GetDescendants() do
    if d:IsA("BasePart") then d.Anchored = true end
end
```

## Links
[[Building and Physics]] · [[BaseParts]] · [[Roblox Physics]] · [[Physics Assemblies]] · [[Network Ownership of Parts]] · [[Weld and WeldConstraint]] · TweenService · [[Roblox Wiki]]
