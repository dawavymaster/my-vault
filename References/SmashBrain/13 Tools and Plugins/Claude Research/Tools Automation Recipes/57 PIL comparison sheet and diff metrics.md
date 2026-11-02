---
title: "PIL comparison sheet and diff metrics"
tags: [tools, python, pillow, comparison, verification, recipe, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# PIL comparison sheet and diff metrics

## Purpose
Put the reference, the candidate and a highlighted difference panel side by side at the same size, with labels, and return one number (mean absolute difference). That number says how much changed between two renders or captures of the same shot. This is the image half of every verification loop.

## Mechanism
- Resize the candidate to the reference size with Lanczos filtering.
- `ImageChops.difference` gives the per-pixel absolute difference. Convert it to greyscale, amplify it ×3 into the red channel to make a heat panel, and take its mean as the metric (0 to 255).
- **What the metric is for.** It suits **same-shot regressions**: the same camera, before and after, or Studio against a Blender render of the same view. Between a hand-drawn reference and a 3D render the number is meaningless, so use the sheet for human judgement there. The toolkit's `reference_compare.py` adds mask overlap and landmarks for that case.

## The code (tested)
```python
import numpy as np
from PIL import Image, ImageDraw, ImageChops
def compare(ref, cand, out, label=("REFERENCE", "CANDIDATE")):
    a = Image.open(ref).convert("RGB")
    b = Image.open(cand).convert("RGB").resize(a.size, Image.LANCZOS)
    d = ImageChops.difference(a, b).convert("L")
    heat = Image.merge("RGB", (d.point(lambda v: min(255, v * 3)), Image.new("L", a.size, 0), Image.new("L", a.size, 0)))
    w, h = a.size
    sheet = Image.new("RGB", (w * 3, h + 24), (20, 20, 20))
    for i, (img, txt) in enumerate(((a, label[0]), (b, label[1]), (heat, "DIFF x3"))):
        sheet.paste(img, (i * w, 24)); ImageDraw.Draw(sheet).text((i * w + 6, 5), txt, fill=(255, 255, 255))
    sheet.save(out)
    return round(float(np.asarray(d).mean()), 2)
```
**Self-check (2026-10-25):** comparing an image with itself gave 0.0. Comparing a red square with the same square carrying a blue block over 41×41 of its 64×64 pixels gave more than 10. Both assertions passed.

## Interpreting the number (starting thresholds, to calibrate)
| Mean diff | Same-shot meaning |
| --- | --- |
| < 1 | identical within compression noise |
| 1 to 5 | small local change (a light moved, a decal tweak) |
| 5 to 20 | a visible change in part of the frame |
| > 20 | a big change, or the shot isn't actually the same (camera moved) |

Calibrate on SMASH captures. Record two untouched captures of one shot to measure the noise floor first.

## Applying it to SMASH
- **Studio regression:** the before and after pair from [10](10%20screen_capture%20verification%20loop.md). A large value on a shot that should be unchanged is a regression alarm.
- **Blender to Studio fidelity:** a Blender render of the same angle against a Studio capture. The heat panel shows material and import differences (wrong yaw shows up instantly as a mirrored heat pattern).
- **Owner review:** the sheet is the image to show. The number is for Claude's own triage and is never the acceptance itself (vault rule: no self-awarded visual pass).

## Failure checklist
- Using the metric across different cameras.
- Resizing distortion, when the aspect ratios differ (crop first).
- Treating a low diff as "looks good". It only means "looks the same".
- Not recording the noise floor.
- JPEG artefacts inflating diffs. Use PNG captures.

## Sources
- `Tools/Automation/imgtools.py` `compare()`, self-check run 2026-10-25.
- Local `Skins327/_lib/compare.py` (the labelled side-by-side precedent).
- SmashProductionToolkit README (`Blender/SmashProductionToolkit/README.md`): what `reference_compare.py` does and does not establish.
- [F25 side-by-side method](../../../14%20Studio%20Production/Claude%20Research/Prompting%20Review%20Studio%20Production/25%20Side-by-side%20comparison%20method.md).

## Evidence limits
The thresholds are untested starting points. Tested on synthetic images only.

## Next exercise
Capture one Studio shot twice with no change. Record the mean diff as the noise floor in [64](64%20Verification%20loop%20library.md).

Related: [Track P index](INDEX.md) · [10 capture loop](10%20screen_capture%20verification%20loop.md) · [59 change detection](59%20Capture%20change%20detection%20and%20contact%20sheets.md) · [47 renders](47%20Blender%20orthographic%20comparison%20renders.md)
