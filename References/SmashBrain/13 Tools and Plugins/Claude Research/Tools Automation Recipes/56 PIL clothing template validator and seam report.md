---
title: "PIL clothing template validator and seam report"
tags: [tools, python, pillow, clothing, validation, recipe, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# PIL clothing template validator and seam report

## Purpose
Before any shirt or pants PNG is uploaded, check automatically that:
- it is exactly 585×559;
- every one of the 18 body panels is fully painted, because unpainted pixels show the body colour through gaps;
- edges that meet on the body have matching colours, because a mismatch shows as a visible seam line.

## Mechanism
- **Size:** Roblox's classic template is 585×559.
- **Coverage:** for each panel rectangle, the fraction of pixels with alpha above 0. Anything under 98% is flagged.
- **Seams:** for edge pairs that touch on the 3D body, compare the 1-pixel strips and report the mean absolute RGB difference. For example, the torso front's right edge meets the torso-left panel's left edge, per the project's orientation note: image-left on the front is the character's right. A low number means the seam is continuous.

## The code (tested)
```python
import numpy as np
from PIL import Image
TEMPLATE = {
    "TorsoFront": (231, 74, 128, 128), "TorsoBack": (427, 74, 128, 128),
    "TorsoRight": (165, 74, 64, 128), "TorsoLeft": (361, 74, 64, 128),
    "TorsoUp": (231, 8, 128, 64), "TorsoDown": (231, 204, 128, 64),
    "RLimbL": (19, 355, 64, 128), "RLimbB": (85, 355, 64, 128), "RLimbR": (151, 355, 64, 128),
    "RLimbF": (217, 355, 64, 128), "RLimbU": (217, 289, 64, 64), "RLimbD": (217, 485, 64, 64),
    "LLimbF": (308, 355, 64, 128), "LLimbL": (374, 355, 64, 128), "LLimbB": (440, 355, 64, 128),
    "LLimbR": (506, 355, 64, 128), "LLimbU": (308, 289, 64, 64), "LLimbD": (308, 485, 64, 64),
}
def check_template(path):
    im = Image.open(path).convert("RGBA")
    problems = [] if im.size == (585, 559) else [f"size {im.size} != (585, 559)"]
    a = np.asarray(im)[:, :, 3]; cover = {}
    for name, (x, y, w, h) in TEMPLATE.items():
        cover[name] = round(float((a[y:y + h, x:x + w] > 0).mean()), 3)
        if cover[name] < 0.98: problems.append(f"{name} only {cover[name]:.0%} painted")
    return problems, cover

def seam_report(path, pairs=(("TorsoFront", "right", "TorsoLeft", "left"),)):
    rgb = np.asarray(Image.open(path).convert("RGB")).astype(int)
    def strip(name, side):
        x, y, w, h = TEMPLATE[name]; p = rgb[y:y + h, x:x + w]
        return {"left": p[:, 0], "right": p[:, -1], "top": p[0], "bottom": p[-1]}[side]
    out = {}
    for a, sa, b, sb in pairs:
        s1, s2 = strip(a, sa), strip(b, sb); n = min(len(s1), len(s2))
        out[f"{a}.{sa}|{b}.{sb}"] = round(float(np.abs(s1[:n] - s2[:n]).mean()), 1)
    return out
```
**Self-check (2026-10-25, Pillow 12.3.0):**
- a synthetic template with all 18 panels filled passed with no problems;
- the same template with a 60×67 hole punched in TorsoFront was flagged ("TorsoFront only ...% painted");
- a uniform template gave a seam difference of 0.0.

The full file is `Tools/Automation/imgtools.py` (`python -I imgtools.py out_dir`).

## Which seam pairs to check (SMASH convention)
Derive these from the orientation rules in `figma_prelude.js`:
- the torso front edges against the torso side panels;
- the torso back against the sides;
- the top of each limb's front against the limb Up panel;
- each limb's four side panels wrapping around.

Start with the torso ring, which shows most:
- (TorsoFront right, TorsoLeft left)
- (TorsoLeft right, TorsoBack left)
- (TorsoBack right, TorsoRight left)
- (TorsoRight right, TorsoFront left)

Confirm the directions on one test garment in Studio before trusting the numbers ([E26 seam continuity](../../../11%20UI%20and%20UX/Claude%20Research/Skins%20Clothing%20UI%20Craft/INDEX.md)).

## First real run: Skins327 textures (2026-10-25, read-only)
Run on the ten `Blender/Skins327/*/tex/{shirt,pants}.png` files.
- **Size:** all ten are 585×559.
- **Coverage flags, mostly intended:**
  - all five pants leave `TorsoUp` unpainted. That is expected, because the shirt covers the torso top;
  - KingdomComeSuperman's shirt leaves `RLimbD` and `LLimbD` (the hand bottoms) unpainted;
  - OGThor's shirt leaves the limb U and D panels unpainted, consistent with bare arms.

  An allow-list per skin is needed so intended gaps don't raise alarms.
- **Torso-ring seam differences** (mean RGB difference). Most pairs are under 3. The outliers:
  - **GreenLanternBatman shirt:** 38.4 and 38.5 where the sides meet the back;
  - **OGThor shirt:** about 26 on three of the four junctions;
  - **SupermanPrime shirt:** about 14.6 front to sides;
  - **KingdomComeSuperman shirt:** about 13.5 sides to back.

  These are **prompts for a visual check, not verdicts**. They may be deliberate side stripes or cape-strap edges, or real seam breaks. They have also not been confirmed against the seam-pair directions in Studio.

## Applying it to SMASH
- Run it on every `tex/shirt.png` and `tex/pants.png` before upload, and in CI ([40](40%20GitHub%20Actions%20lint%20and%20format%20workflow.md)).
- Deliberate unpainted panels, such as bare arms that show skin, are allowed only when they are intended. Pass an allow-list for those panels.
- Use seam numbers above roughly 30 as prompts for a closer look, not as automatic failures. Some designs put a stripe on the seam on purpose.

## Failure checklist
- The wrong orientation in seam pairs, which gives meaningless numbers.
- JPEG input, which has no alpha, so coverage reads as 100%. Require PNG.
- An image that is 585×559 but scaled from 2× art and blurred. The size check passes while sharpness suffers, so look at it too.
- Treating a pass as aesthetic approval.

## Sources
- `Tools/Automation/imgtools.py`, written and run 2026-10-25 (the self-check output "imgtools self-check OK").
- Panel coordinates from local `figma_prelude.js` and `render.py`; the template size from [Classic clothing](https://create.roblox.com/docs/avatar/classic-clothing).

## Evidence limits
Synthetic images only. The seam-pair directions beyond the first pair are derived, not yet confirmed on a body in Studio.

## Next exercise
In Studio, capture the GreenLanternBatman327 skin's back three-quarter view and judge whether the 38-point side-to-back differences show as a visible seam. That also confirms the pair directions used here.

Related: [Track P index](INDEX.md) · [52 template builder](52%20Figma%20Plugin%20API%20clothing%20template%20builder.md) · [E09 anatomy](../../../11%20UI%20and%20UX/Claude%20Research/Skins%20Clothing%20UI%20Craft/09%20Classic%20clothing%20template%20anatomy.md) · [57 sheets](57%20PIL%20comparison%20sheet%20and%20diff%20metrics.md)
