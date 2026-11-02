DIRECTIONAL VFX LAB — original offline contact experiment

This bundle contains analytic RGBA images, diagnostic previews and checks.
It is not an imported Roblox effect, collision implementation or Forge preset.
No live game or application was modified.

Recorded environment: Python 3.12, NumPy 2.5.3, Pillow 12.3.0 on Windows.
Diagnostic labels use the existing C:/Windows/Fonts/consola.ttf font.

To regenerate in a separate copy with the recorded libraries:
  python directional_lab.py
  python independent_audit.py

The first command writes both variants, atlases, previews, specs and authoring
results. The second independently reads the saved files, rejects deliberately
damaged in-memory atlases, and regenerates 32 decoded frame arrays in a fresh
Python process. It does not rewrite the originals. No network, installation or
engine access is performed by these scripts.

The variants differ only in contactAccentOnset: 0.450s versus 0.600s.
The cyan tip reaches the authored x=184 boundary at 0.450s. Accent opacity
begins at zero and rises over 0.015s, so the onset is not a full-bright frame.
The orange aftermath schedule remains unchanged in the delayed variant.

timing-comparison.png rows: aligned dark, delayed dark, aligned light,
delayed light. Columns: 0.375, 0.450, 0.475, 0.525, 0.600, 0.675 seconds.
The gray panel is preview context only; it is absent from all RGBA exports.
Compositing is normal source-over in linear light, not a Roblox blend preview.

Each native 240x240 frame is copied without resizing into a 256x256 atlas cell
with 8px transparent padding. Sixteen cells form each 1024x1024 atlas. Frame i
samples i*1.2/16 seconds. The final three stored cells are blank. Pixel y points
down; no world-space/stud mapping has been established.

Direct still review found the delayed star reads like a second event after
residue has begun and the cyan streak disappears. Light-background gold and
orange are weak; the cyan streak parks at the boundary while fading. These are
recorded limitations, not a finished-effect quality claim.

Saved inspection comments describe this run only. Re-rendering resets the
renderer visual-review field to pending and requires a new visual review.
Read evidence-manifest.json and the connected notes for source URLs and limits.
No GPU mip, native flipbook, contact physics, runtime sync or multiplayer test
was performed. Same-machine repeatability does not establish other platforms.
