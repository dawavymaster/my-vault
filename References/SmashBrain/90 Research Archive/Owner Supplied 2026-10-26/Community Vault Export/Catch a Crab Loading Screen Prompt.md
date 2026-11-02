> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Catch a Crab Loading Screen Prompt

Paste into the Catch a Crab chat. Same loading screen as Build A Nest (`.tools/BuildANest/NestLoading.luau`), with crabs instead of birds. Written 2026-10-04 from the Build A Nest chat. Related: [[Catch a Crab]], [[Build a Nest]], [[Catch a Crab Shop UI Prompt]].

```
Make the Catch a Crab LOADING SCREEN - a copy of Build A Nest's, but with crabs instead of birds.
Before starting: use your skills, read the vault (Design Rules, Lessons Learned, Catch a Crab, Reference Images) and run
`graphify query "Build a Nest loading screen"` in C:\Users\<user>\Notes\Roblox.
Reference to READ (never edit): C:\Users\<user>\Notes\Roblox\.tools\BuildANest\NestLoading.luau. Write yours as
.tools\CatchACrab\CrabLoading.luau -> a LocalScript ReplicatedFirst.CrabLoading.

WHAT IT LOOKS LIKE:
- Full screen, edge to edge (ScreenInsets None, IgnoreGuiInset, DisplayOrder 1000), dark navy background (16,18,28).
- Wallpaper: the official Catch a Crab game icon tiled edge to edge (no gaps), 170 px tiles, drifting slowly diagonally (16 px/s).
  Brightness that the owner approved: wallpaper ImageTransparency 0.6 under a black shade at 0.5 - clearly visible but calm.
  (0.9 + 0.75 shade was "barely see it"; full bright was "overstimulating".)
- The game icon big and bright in the middle (330 px, rounded corners, pops in with a Back tween).
- Under it a row of 5 CRAB silhouettes (one-colour crab icon, 1st Outline style, upload it if you need one) that start grey (120,120,130)
  and turn crab orange-red as each loading step finishes, with a little pop sound + scale bounce; they bob up and down in a wave
  left to right.
- Bottom hint: "Loading..." then "Tap anywhere to skip" / "Click anywhere to skip" (FredokaOne).

HOW IT LOADS (real, not a fake timer):
1 game:IsLoaded()  2 your save is in (the server's Loaded/Plot attributes)  3 your plot is in the world
(World.Plots.PlotN with Beach + Hut)  4 PreloadAsync every image in your PlayerGui (after the HUD is built)
5 sounds + textures/meshes in World. Skipping only works once steps 1-3 are done; never wait more than 25 s; fade out 0.3 s.

GOTCHAS FROM BUILD A NEST:
- Never put a UIScale on the full-screen root (on phones it shrank the whole screen into a corner) - only scale the icon, the crab row
  and the hint. Test iphone_14, iphone_16_pro_max, ipad_9th_generation, hd_1080.
- RemoveDefaultLoadingScreen() at the top; disconnect RenderStepped + destroy the gui at the end.

DONE WHEN: screenshots on all 4 devices (show me), installed in EDIT mode, HTTP off, saved + published with SaveStudio.ps1 "Catch" -Publish,
version checked on Creator Hub, vault Changelog / Lessons / Request History updated.
```
