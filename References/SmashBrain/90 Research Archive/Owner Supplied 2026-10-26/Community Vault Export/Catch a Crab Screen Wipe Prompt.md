> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Catch a Crab Screen Wipe Prompt

Paste into the Catch a Crab chat. Build A Nest's diagonal black wipe at the end of the loading screen (v165, `.tools/BuildANest/NestLoading.luau`, the end of the file). Written 2026-10-04 from the Build A Nest chat. Related: [[Catch a Crab]], [[Catch a Crab Loading Screen Prompt]].

```
Add a DIAGONAL BLACK SCREEN WIPE at the end of the Catch a Crab loading screen (instead of a fade) - a copy of Build A Nest's.
Before starting: use your skills (roblox-ui), read the vault (Design Rules "Loading screen exit = diagonal black wipe", Lessons Learned)
and run `graphify query "Build a Nest loading screen wipe"` in C:\Users\<user>\Notes\Roblox.
Reference to READ (never edit): .tools\BuildANest\NestLoading.luau - the last ~20 lines (after the 5 icons light up).

HOW IT WORKS:
- When loading is done (or skipped), make a Frame "Wipe" in the loading ScreenGui (IgnoreGuiInset, ScreenInsets None, DisplayOrder 1000),
  near-black (8,8,12), BorderSizePixel 0, AnchorPoint 0.5,0.5, Rotation 25, ZIndex above everything else in that gui.
- Size it from the screen so it ALWAYS covers it when centred: vp = camera ViewportSize, tilt = rad(25),
  W = vp.X*cos(tilt) + vp.Y*sin(tilt) + 60, H = (vp.X + vp.Y) * 2. Off-screen distance from its centre: reach = W/2*cos(tilt) + H/2*sin(tilt).
- Start at (-reach, vp.Y/2). Tween to the centre in 0.35 s (Quad In) -> the screen is fully black.
- Behind it: disconnect the drift/resize loops and DESTROY the loading screen root.
- Wait 0.08 s, tween to (vp.X + reach, vp.Y/2) in 0.4 s (Quad Out) -> the game shows from the left to the right with a slanted edge.
- Destroy the whole loading gui only after the wipe is off screen (the HUD/tutorial/pop-ups wait for the loading gui to be gone, so they
  appear after the wipe, never under it).

CHECK: loading finishes and the gui is removed (log how long), the wipe actually shows (slow it to 8 s once and screenshot it halfway -
you should see the slanted edge), on iphone_14 / iphone_16_pro_max / ipad_9th_generation / hd_1080 no screen corner stays uncovered at
the middle of the sweep. Then installed in EDIT mode, HTTP off, saved + published with SaveStudio.ps1 "Catch" -Publish, version checked
on Creator Hub, vault Changelog / Design Rules / Request History updated.
```
