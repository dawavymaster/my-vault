Phase-preserving VFX lab. Original sampling experiment, 2026-10-16.
The directional_renderer.py file is an unchanged copy of the preceding lab renderer, retained for reproducibility. New phase_lab.py changes one capture timestamp, not image-generation parameters.
Run phase_lab.py then independent_audit.py and sampling_sensitivity.py with the existing Python, NumPy and Pillow environment. No installation or live engine is required.
32 native 240x240 RGBA files; 2 atlases of 1024x1024, 4x4 cells with 8px gutters; 2 diagnostic sheets. Native payloads are not upscaled.
The 15 unchanged paired cells are intentionally retained as controls. These are original generated diagnostic images, not new external reference videos.
Analytic envelope peak: 0.46475s on a 10us search grid. Uniform cell7: 0.525s. Revised cell7: 0.46475s. Equal dwell:75ms. Selected peak reaches display60.25ms late under the diagnostic equal clock.
Source-timed hold is another offline policy and freezes the peak too long. Neither policy is a Roblox emulator. A0.8 envelope threshold is not a human salience or runtime brightness threshold.
All timing and image checks are offline. Engine upload, GPU filtering, mip behavior, actual OneShot playback, crossfading, performance and gameplay synchronization remain untested.
The contact panel is preview-only. It is not a collision result. Straight-alpha diagnostic compositing does not establish Roblox LightEmission behavior.
No optional moving-streak experiment was added. No game, approved locomotion, UI, Forge instance, installed app or asset pack was changed.
