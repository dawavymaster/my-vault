> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Catch a Crab Plot Icon Prompt

Paste into the Catch a Crab chat. A copy of Build A Nest's floating plot owner sign (NestServer `ownerSign`, NestClient "plot owner signs" loop), for the crab beaches. Written 2026-10-04 from the Build A Nest chat. Related: [[Catch a Crab]], [[Build a Nest]], [[Catch a Crab Admin Panel Prompt]].

```
Make the floating PLOT ICON over every Catch a Crab plot - a copy of Build A Nest's owner sign.
Before starting: use your skills, read the vault (Design Rules, Lessons Learned, Catch a Crab, Reference Images: "BN ref - plot owner
name sign", "BN ref - name signs over other plots") and run `graphify query "Build a Nest owner sign plot icon"` in C:\Users\<user>\Notes\Roblox.
Reference to READ (never edit): .tools\BuildANest\NestServer.luau `ownerSign` and .tools\BuildANest\NestClient.luau (the
"plot owner signs" loop with SIGN_ZOOM).

WHAT IT LOOKS LIKE:
- High above the middle of each owned plot (an invisible, anchored, non-collide "OwnerSignAnchor" part per plot), a BillboardGui sized in
  STUDS (UDim2.fromScale, e.g. 26 x 32) so it shrinks with distance and reads from anywhere on the map; MaxDistance ~600, LightInfluence 0.
- The owner's avatar HEADSHOT (Players:GetUserThumbnailAsync HeadShot 420x420, in pcall) in a DARK rounded frame (40,36,48, 15% see-through,
  UICorner 0.08, thick dark UIStroke) - owner: an orange square "looked weird". Under it a dark rounded band with their DisplayName
  in FredokaOne, white with a dark outline, TextScaled.
- Empty plot = no sign. Removed when the player leaves; made again when someone claims the plot.

HOW IT BEHAVES (owner feedback from Build A Nest):
- Your OWN sign is hidden in normal play (it blocked the view) and only shows when you zoom far out (camera-to-focus distance > ~45).
  Other players' signs always show, so you can find friends' plots.
- Never right in front of the camera: hide any sign whose anchor is closer than ~70 studs to the camera.
- High enough that nothing on the plot ever runs into it (check your tallest thing - hut, palms, the biggest crab - and leave room).
- Client loop only toggles .Enabled when it changes (cheap), runs ~10x a second, not every frame.
- Avatar pictures stay blank in Studio tests (they load in the live game) - don't "fix" that.

DONE WHEN: checked from your own plot, a neighbour plot and the hub, zoomed in and out, on iphone_14 / iphone_16_pro_max /
ipad_9th_generation / hd_1080 (show me screenshots); installed in EDIT mode, HTTP off, saved + published with SaveStudio.ps1 "Catch"
-Publish, version checked on Creator Hub, vault Changelog / Lessons / Request History updated.
```
