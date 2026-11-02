---
title: "Capture change detection and contact sheets"
tags: [tools, python, pillow, verification, capture, recipe, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# Capture change detection and contact sheets

## Purpose
Two small image tools for automated loops:
1. **"Did anything change?"** A perceptual hash compares two captures. It catches the most common silent failure: Claude believes it changed something and captures again, but the picture is identical because the capture hit the wrong window, a stale camera or a streamed-out subject.
2. **Contact sheets.** A grid of many frames (a turntable, a capture sequence, flipbook frames) with labels, so a whole sequence can be inspected in one image.

## Mechanism
- **Average hash:** shrink the image to 16×16 greyscale, then mark each pixel above or below the mean, giving 256 bits. The number of differing bits (the Hamming distance) between two hashes measures structural change and ignores tiny noise. More than 8 differing bits counts as "changed" (a starting threshold).
- **Contact sheet:** thumbnails at a fixed width with preserved aspect ratio, laid out in columns, with a label strip per cell (index, time or angle).

## The code (tested)
```python
import numpy as np
from PIL import Image, ImageDraw
def ahash(path, n=16):
    g = np.asarray(Image.open(path).convert("L").resize((n, n), Image.BILINEAR)).astype(float)
    return (g > g.mean()).flatten()
def changed(p1, p2, max_bits=8):
    return int((ahash(p1) != ahash(p2)).sum()) > max_bits
def contact_sheet(paths, out, cols=4, thumb=320, labels=None):
    ims = [Image.open(p).convert("RGB") for p in paths]
    th = int(thumb * ims[0].height / ims[0].width); rows = -(-len(ims) // cols)
    sheet = Image.new("RGB", (cols * thumb, rows * (th + 18)), (15, 15, 15))
    for i, im in enumerate(ims):
        x, y = (i % cols) * thumb, (i // cols) * (th + 18)
        sheet.paste(im.resize((thumb, th), Image.LANCZOS), (x, y + 18))
        ImageDraw.Draw(sheet).text((x + 4, y + 3), labels[i] if labels else f"#{i}", fill=(255, 220, 90))
    sheet.save(out)
```
**Self-check (2026-10-25):** identical images gave "not changed". A 64×64 red square against the same square with a blue block gave "changed". A 6-image, 3-column contact sheet was written without errors.

## Recipe: change gate in a capture loop
```python
before, after = "caps/skin_front_before.png", "caps/skin_front_after.png"
if not changed(before, after):
    raise SystemExit("capture identical after a supposed change: wrong window, stale camera, or streamed-out subject")
```
Then build the comparison sheet ([57](57%20PIL%20comparison%20sheet%20and%20diff%20metrics.md)) for the human look.

## Applying it to SMASH
- **Every Studio capture loop** ([10](10%20screen_capture%20verification%20loop.md)) runs the change gate on shots meant to change, and the inverse (expect unchanged) on control shots meant to stay the same.
- **Motion review support:** capturing frames from a playing cutscene at fixed intervals and laying them on a contact sheet shows poses and phase timing at a glance. It **doesn't** prove fluidity. The vault rule requires normal-speed motion review for that. Use the sheet to find which interval to watch closely.
- **Turntables** ([48](48%20Turntable%20and%20silhouette%20renders.md)) and **flipbook order checks** ([58](58%20PIL%20flipbook%20sheet%20packer.md)).

## Failure checklist
- A threshold too tight, so noise counts as change. Calibrate on two untouched captures.
- A threshold too loose, so a small decal change is missed. Use the mean-diff metric for small changes.
- Mixed aspect ratios in one contact sheet (the first image sets the cell height).
- Presenting a contact sheet as evidence of smooth animation.

## Sources
- `Tools/Automation/imgtools.py` (`ahash`, `changed`, `contact_sheet`), self-check run 2026-10-25.
- [Reference-first creation and visual acceptance](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md): stills can't establish fluidity.

## Evidence limits
The thresholds are uncalibrated. Average hash misses pure colour shifts that keep the same structure. Pair it with the mean diff for colour work.

## Next exercise
Calibrate: three untouched captures of one SMASH shot give the noise bits, and one 1-stud light move gives the signal bits. Set `max_bits` between them.

Related: [Track P index](INDEX.md) · [57 diff metrics](57%20PIL%20comparison%20sheet%20and%20diff%20metrics.md) · [10 capture loop](10%20screen_capture%20verification%20loop.md) · [64 verification loops](64%20Verification%20loop%20library.md)
