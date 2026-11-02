VFX appearance refinement lab. Original offline PNG experiment, Python/NumPy/Pillow.
Run appearance_lab.py followed by appearance_verify.py with Python from this folder.
baseline_renderer.py is an unchanged archival copy of the prior moving-effect renderer.
baseline-spec.json retains the long-lifetime case. Baseline intentionally repeats16 prior frames.
One authoring change: trailWidthAtBirth2.8→4.6 (pixel halfwidth amplitude, not Roblox full width).
Thirty-two240x240RGBA frames; two1024x1024atlases,4x4cells with8-pixel gutters.
The minification sheet separately evaluates120px display tiles; it does not change source effect parameters.
Neither atlas was imported or played in Roblox. Gutters do not prove absence of GPU mip bleeding.
Native edge/alpha/export invariants passed. Visual outcome remains beaded and weak over light backgrounds.
The sixteen-cell capture clock still omits the visible source endpoint/fade documented in the prior lab.
No asset packs, downloaded textures, model installations, network runtime, gameplay or live-app changes.
