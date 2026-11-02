> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# ViewportFrame

A ViewportFrame renders 3D objects inside 2D UI, used for pet previews, item cards, egg displays and character portraits.

- **Setup:** clone models into the ViewportFrame, create a Camera inside it, and set `CurrentCamera`.
- **Lighting:** only `Ambient`, `LightColor` and `LightDirection`; no shadows, post effects or full [[Lighting Technologies]].
- **Animation/physics:** put models inside a `WorldModel` child to play animations or raycast.
- **Spinning preview:** rotate the camera or model each frame with RunService.
- **Gotchas:**
  - Each ViewportFrame re-renders its contents; a grid of 100 live pet viewports is expensive. Render only visible cards, or use static images ([[UI Performance]]).
  - Clone models in; do not move originals out of Workspace.
  - Particles and Beams do not render inside ViewportFrames.

```lua
local cam = Instance.new("Camera")
cam.CFrame = CFrame.lookAt(Vector3.new(0, 2, 6), Vector3.zero)
cam.Parent = vpf
vpf.CurrentCamera = cam
petModel:Clone().Parent = vpf
```

## Links
[[UI and Interface]] · [[Roblox Wiki]] · RunService · [[UI Performance]] · [[Eggs and Gacha]] · [[ScrollingFrame and AutomaticCanvasSize]] · [[MeshParts]]
