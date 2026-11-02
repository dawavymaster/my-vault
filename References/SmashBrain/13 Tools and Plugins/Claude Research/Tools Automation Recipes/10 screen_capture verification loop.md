---
title: "screen_capture verification loop"
tags: [tools, studio, mcp, capture, verification, recipe, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# screen_capture verification loop

## Purpose
This is a repeatable loop for visual claims about static things (a map corner, a skin on a pose stand, a UI panel). The same camera is used every time, the before and after images are saved with ids, and both go on one comparison sheet the owner can judge. It doesn't establish motion quality: animation and VFX fluidity need motion review.

## Mechanism
The official `screen_capture` tool takes:
- a `capture_id` such as `ScreenCapture_1`;
- an optional `camera_position` with a `look_at_position` that temporarily moves the edit camera for that shot.

Fixed coordinates make a shot repeatable, which is the whole point of a regression check. The plugin route's `studio_capture_viewport(width, height)` writes a viewport-only PNG locally with no Studio panels. The community `capture_screenshot` needs "Allow Mesh / Image APIs" and works only in Edit with the viewport visible.

## The loop
1. **Define the shot list once** and keep it in the relevant hero or map note:
   ```text
   SHOT skin_front   cam=(0, 5.5, -9)  look=(0, 4.5, 0)   subject=Workspace.ZZ_PoseStand
   SHOT skin_side    cam=(9, 5.5, 0)   look=(0, 4.5, 0)
   SHOT skin_back    cam=(0, 5.5, 9)   look=(0, 4.5, 0)
   SHOT arena_wide   cam=(0, 80, -140) look=(0, 0, 0)
   ```
2. **Stage the subject.** Place stand-ins with `PrimaryPart` and `SetPrimaryPartCFrame`, not `PivotTo`: PivotTo sank clones by 2 studs and hid leg effects. Use the Ghost189 collision group, and skip-names so Presentation087 and CapePhysics089 don't attach (Testing note).
3. **Capture BEFORE** with ids `<task>_before_<shot>`.
4. **Apply the change.**
5. **Capture AFTER** with the same coordinates and ids `<task>_after_<shot>`.
6. **Build the sheet** with [57 comparison sheet](57%20PIL%20comparison%20sheet%20and%20diff%20metrics.md), and put the reference image in the first column when one exists.
7. **Check the capture actually changed** ([59](59%20Capture%20change%20detection%20and%20contact%20sheets.md)). An identical hash after a supposed change usually means the wrong window, a stale camera or a streamed-out subject.
8. **Look at it yourself, zoomed** ([F26 eyes on the artifact](../../../14%20Studio%20Production/Claude%20Research/Prompting%20Review%20Studio%20Production/26%20Eyes%20on%20the%20artifact.md)), then show the owner. Record pass or fail per shot in the receipt.

## Applying it to SMASH
- **Skins:** front, side and back on a neutral grey pose stand under fixed lighting. Then a second set at gameplay camera distance, because the owner judges readability at play distance.
- **UI:** capture with the Device Simulator set to a phone and to a desktop. The `rbx-device-simulator-lua` Studio skill covers this.
- **Maps:** the same four corners each pass. Add `studio_visual_probe` to confirm which parts are hit at the centre ray.
- **Lighting:** keep `Lighting.ClockTime` and the post effects identical between before and after, or the comparison is meaningless.

## Failure checklist
- The camera coordinates changed between shots.
- The subject was posed with PivotTo and sank.
- UI hidden in one shot and visible in the other.
- Streaming has removed distant parts (see [12](12%20StreamingEnabled%20capture%20gotchas.md)).
- A single still offered as proof of animation or VFX quality.
- A tiny ultra-wide desktop screenshot used instead of a viewport capture.
- The owner's Roblox Player window is on top, so Studio captures can't see the playtest (Testing note).

## Sources
- `mcp__Roblox_Studio__screen_capture`, `mcp__plugin_roblox-studio_roblox-studio__studio_capture_viewport` and `mcp__robloxstudio__capture_screenshot` schemas, read 2026-10-25.
- [Testing workflow](../../../10%20Optimization%20and%20QA/Production%20Guides/Testing.md): staging rules (SetPrimaryPartCFrame, Ghost189, skip names).
- [Reference-first creation and visual acceptance](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md): stills can't establish fluidity.

## Evidence limits
None of the three capture tools was called in this research. Capture resolution, colour accuracy and whether UI is included for each route are unknown.

## Next exercise
Define the four-shot list for the pose stand. Capture before and after a trivial change (moving a light by 1 stud). Confirm the hash check flags the change and that an untouched shot pair stays below the threshold.

Related: [Track P index](INDEX.md) · [11 StudioCaptureService](11%20StudioCaptureService%20plugin%20screenshots%20to%20a%20buffer.md) · [57 sheets](57%20PIL%20comparison%20sheet%20and%20diff%20metrics.md) · [F35 visual regression baselines](../../../14%20Studio%20Production/Claude%20Research/Prompting%20Review%20Studio%20Production/35%20Visual%20regression%20baselines.md)
