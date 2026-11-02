NON-MESH PULSE LAB — offline authoring evidence

Original Python/NumPy analytic ring and spark renderer. This bundle is not an
engine importer, Roblox asset pack, Forge preset or finished combat effect.
No live application was modified to produce it.

Recorded environment: Python 3.12, NumPy 2.5.3, Pillow 12.3.0 on Windows.
Diagnostic labels use the existing C:/Windows/Fonts/consola.ttf font.

To regenerate in a separate copy of this folder with the recorded libraries:
  python pulse_lab.py
  python color_revision.py
  python independent_atlas_audit.py
  python repeatability_probe.py

The first two commands write images and JSON results in their own folder.
The latter two open those results and run the declared checks. No installation,
network access or engine connection is performed by these scripts.

Read evidence-manifest.json for source URLs, test groups, parameter changes,
and hashes. Existing inspection comments describe this saved run; a new render
requires new direct visual review. color_revision.py intentionally resets its
visualOutcome to pending direct sheet inspection when rerun.

Atlas payloads are 240x240 RGBA pixels, copied without resizing into 256x256
cells with 8px transparent padding on each side. There are 16 cells per atlas
and 2 color variants. Frame i samples i*1.25/16 seconds. The analytic effect
ends at 1.0 seconds; the final three stored cells are intentionally transparent.

color-v1-v2-dark-light.png is the controlled comparison. Rows: v1 dark,
v2 dark, v1 light, v2 light. Columns: frames 2, 4, 7, 10. This is normal
source-over composition in linear light, not a Roblox LightEmission preview.
The darker v2 ring improves separation on the chosen light field but reduces
luminosity on dark; unchanged pale sparks remain weak on light. Circular
symmetry still reads like a scanner/HUD rather than finished impact VFX.

Base-level gutter tests do not establish freedom from GPU mip bleed. Named
spark seeds control baked offline trajectories, not native emitter randomness.
The 24/60 common-time check evaluates analytic math, not an engine scheduler.
Fresh-process equality is demonstrated on this installed machine only.
