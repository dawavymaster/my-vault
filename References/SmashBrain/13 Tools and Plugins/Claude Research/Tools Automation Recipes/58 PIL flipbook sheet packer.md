---
title: "PIL flipbook sheet packer"
tags: [tools, python, pillow, vfx, flipbook, recipe, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# PIL flipbook sheet packer

## Purpose
Pack individually authored VFX frames (exported from Figma or Blender) into a ParticleEmitter flipbook sheet that Roblox accepts: an exact grid, square cells, a sensible size, a transparent background and correct frame order. A sheet that isn't an exact multiple of its grid triggers Roblox's "FlipbookIncompatible" error.

## Mechanism (Roblox)
- `ParticleEmitter.FlipbookLayout` is None, Grid2x2 (4 frames), Grid4x4 (16), Grid8x8 (64), or Custom (with `FlipbookSizeX` and `FlipbookSizeY`).
- **The texture size must be an exact multiple of the layout size,** or `FlipbookIncompatible` reports the error.
- `FlipbookFramerate` sets the speed (with a random range). `FlipbookMode` is Loop, OneShot, PingPong or Random. `FlipbookBlendFrames` crossfades between frames.
- Frames read left to right, then top to bottom.
- The project's VFX rule: effects are spatial non-mesh ParticleEmitters, Beams, Trails and flipbooks with real origins and depth (owner 2026-10-16), and only Green Lantern constructs may be mesh.

## The code (tested)
```python
from PIL import Image
def pack_flipbook(frames, out, grid):
    assert grid in (2, 4, 8), "FlipbookLayout presets are Grid2x2, Grid4x4, Grid8x8"
    assert len(frames) <= grid * grid, "too many frames for grid"
    cell = Image.open(frames[0]).size[0]
    side = cell * grid
    assert side <= 1024, f"sheet {side}px exceeds 1024; shrink cells to {1024 // grid}px"
    sheet = Image.new("RGBA", (side, side), (0, 0, 0, 0))
    for i, f in enumerate(frames):
        im = Image.open(f).convert("RGBA").resize((cell, cell), Image.LANCZOS)
        sheet.paste(im, ((i % grid) * cell, (i // grid) * cell))
    sheet.save(out)
    return side
```
**Self-check (2026-10-25):** 16 frames of 64 px in a 4×4 grid produced a 256×256 sheet, and the assertion passed.

The 1024 cap is a **project choice** for mobile memory (track D performance budget), not an engine limit. Roblox textures go up to 4096. Raise the cap only with a measured reason.

## Recipe
1. Export the frames at a single cell size (for example 128 px for a 4×4 grid, giving 512 px), named `burst_00.png` to `burst_15.png`.
2. Run `pack_flipbook(sorted(glob("burst_*.png")), "burst_4x4.png", 4)`.
3. **Contact-check** the sheet ([59](59%20Capture%20change%20detection%20and%20contact%20sheets.md)): the order should read cleanly left to right.
4. Validate the alpha: frame edges must fade to 0, or the cell borders show as squares.
5. Upload as Image ([35](35%20Assets%20API%20upload%20recipe.md)). Set `FlipbookLayout = Grid4x4`, `FlipbookMode = OneShot` for bursts, and a framerate that matches the frames' authored timing. For example, 16 frames over 0.4 s means a 40 fps target, with the particle `Lifetime` matching.

## Applying it to SMASH
- **Impact bursts, smoke puffs and lightning flicker frames** are the uses track D documents. Its flipbook note holds the art direction.
- **Lifetime against frame count:** with OneShot, `Lifetime` should equal frames ÷ framerate, or the animation is cut off or freezes on the last frame.
- **Keep sheets per effect**, not mega-atlases. Particle emitters take one texture each.

## Failure checklist
- Non-square cells.
- A frame count that doesn't fill the grid without intent. Empty cells show as blank frames in Loop mode.
- Opaque backgrounds.
- A sheet side not divisible by the grid.
- Lifetime not matched to the framerate.
- An oversized sheet for a tiny on-screen effect.

## Sources
- [ParticleEmitter reference](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter) (flipbook properties and the FlipbookIncompatible text) and the [ParticleFlipbookLayout enum](https://create.roblox.com/docs/reference/engine/enums/ParticleFlipbookLayout): raw YAML read 2026-10-25.
- [Texture specifications](https://create.roblox.com/docs/art/modeling/texture-specifications): 4096 maximum.
- `Tools/Automation/imgtools.py` self-check.
- [D07 flipbook authoring](../../../03%20VFX/Claude%20Research/Nonmesh%20VFX%20Craft/07%20Flipbook%20authoring%20for%20Roblox.md).

## Evidence limits
Synthetic frames only. Custom layouts (non-square grids) aren't handled by this packer.

## Next exercise
Pack a 16-frame test burst and run it in a scratch place with OneShot. Confirm there is no FlipbookIncompatible error, and that Lifetime equals 16 divided by the framerate.

Related: [Track P index](INDEX.md) · [D07 flipbooks](../../../03%20VFX/Claude%20Research/Nonmesh%20VFX%20Craft/07%20Flipbook%20authoring%20for%20Roblox.md) · [54 export pipeline](54%20Figma%20to%20Roblox%20export%20pipeline.md) · [59 contact sheets](59%20Capture%20change%20detection%20and%20contact%20sheets.md)
