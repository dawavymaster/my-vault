> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-ui-gui
source: "Google Drive folder 'aihivemind' (brain/ui_gui), imported 2026-10-23, scrubbed"
---
# Kenney CC0 Packs for Roblox UI
Skills: [[skill_ui_gui]] (+ [[skill_vfx_particles]], [[skill_hud_design]])
Source: `rai/style-refs/{cartoon,fantasy,sci-fi,pixel,simulator,speed,sports}/sheet-*.png, *-preview.png`
- All Kenney packs are CC0: free to upload to Roblox, no credit needed. Good fast placeholder or final UI.
- UI Pack (cartoon): buttons, panels, sliders, checkboxes, arrows, stars in blue/green/grey/red/yellow. Flat with a darker bottom edge = "pressable" look.
- Fantasy UI Borders: ornate frames, dividers, transparent-center panels; use as 9-slice (ImageLabel ScaleType = Slice, SliceCenter = inner rect) so corners stay crisp at any size.
- RPG expansion: parchment and wood panels, arrows, sword/axe cursors, check marks. Sci-fi pack: angled panels, bars, crosshair/target reticles.
- Pixel Adventure UI: thin or thick outline variants; set ResampleMode = Pixelated on ImageLabels so pixels stay sharp.
- Game Icons (white/black 1x) + Board Game Icons: settings, home, sound, cart, trophy, dice, cards. Mono glyphs, tint with ImageColor3.
- Cursor pack: hands, arrows, busy/grab cursors; set Mouse.Icon or UserInputService.MouseIcon per context.
- Emotes pack: speech bubbles with icons (heart, !, ?, zzz); good as BillboardGui over NPC heads.
- Particle Pack (speed): smoke puffs, sparks, flares, rings, slashes, light rays as white-on-black/alpha; perfect ParticleEmitter textures, tint with Color sequence.
- Racing/Sports/Map/Tiny Dungeon packs are top-down 2D tiles; useful for minimaps, loading-screen art or 2D minigames, not 3D worlds.
- Workflow: crop the sprite you need from the sheet, upload as Decal/Image, or upload whole sheet and use ImageRectOffset/ImageRectSize (fewer assets, one load).
Related: [[particle_texture_basics]] · [[b_input_prompts_platform]] · [[b_one_layout_many_skins]]
