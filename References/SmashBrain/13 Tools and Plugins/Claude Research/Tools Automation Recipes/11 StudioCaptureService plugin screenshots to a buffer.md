---
title: "StudioCaptureService plugin screenshots to a buffer"
tags: [tools, studio, capture, plugin, recipe, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# StudioCaptureService plugin screenshots to a buffer

## Purpose
Record a newer, documented engine API for viewport screenshots. It returns pixels as a Luau `buffer`, so a script can measure an image (for example, the average colour of a region, or whether UI is present) without leaving Studio.

## Mechanism
`StudioCaptureService` (Studio only, plugin security) has three methods:
- `RequestScreenshotPermissionAsync()`: asks the user once. It can return false immediately if the global screenshot setting is off, or true if permission was granted in an earlier session.
- `CanCaptureScreenshot()`: false when there is a known reason a capture can't happen, such as this not being the active DataModel or there being no permission. True doesn't guarantee success.
- `CaptureScreenshot(options)`: returns a `StudioScreenshotCapture` straight away. The image fills in asynchronously.

The options are:
- `Position` and `CaptureSize` (Vector2);
- `OutputSize` (needs `ResampleMode` when it differs from `CaptureSize`);
- `Format`: `StudioCaptureScreenshotFormat` RGBA8 by default, or PNG;
- `UICaptureMode`: whether UI is included; the default captures everything.

A capture that doesn't fit fails rather than clipping.

The capture object has these members:
- `BufferStatus`: NotStarted, then Pending, then Ready or Error;
- `BufferFormat`;
- `GetBuffer()`;
- `GetErrors()`;
- `ScaleAsync()`.

With RGBA8 the buffer holds 4 bytes per pixel. With PNG it holds an encoded file.

## Recipe (plugin context)
```lua
local SCS = game:GetService("StudioCaptureService")
if not SCS:RequestScreenshotPermissionAsync() then return "no permission" end
if not SCS:CanCaptureScreenshot() then return "cannot capture now" end
local cap = SCS:CaptureScreenshot({ Position = Vector2.new(0, 0), CaptureSize = Vector2.new(640, 360) })
local deadline = os.clock() + 5
while cap.BufferStatus == Enum.StudioCaptureBufferStatus.Pending
    or cap.BufferStatus == Enum.StudioCaptureBufferStatus.NotStarted do
    if os.clock() > deadline then return "timeout" end
    task.wait(0.05)
end
if cap.BufferStatus ~= Enum.StudioCaptureBufferStatus.Ready then return cap:GetErrors() end
local buf = cap:GetBuffer() -- RGBA8: 640*360*4 bytes
local r, g, b, n = 0, 0, 0, 0
for y = 150, 210 do
    for x = 290, 350 do
        local o = (y * 640 + x) * 4
        r += buffer.readu8(buf, o); g += buffer.readu8(buf, o + 1); b += buffer.readu8(buf, o + 2); n += 1
    end
end
return { r = r / n, g = g / n, b = b / n }
```
Request PNG format when the image has to leave Studio (for example, posted to the [local receiver](21%20Local%20file%20server%20bridge%20recipe.md) on 127.0.0.1 for the PIL sheets).

## Applying it to SMASH
- **Automated "is the aura visible" check:** sample the region around the hero's torso in the capture and compare its mean colour with a no-aura baseline. That gives a number that reacts to colour, though it can't judge quality.
- **UI regression:** capture with UI included and with UI excluded, and diff them. Changed pixels outside the expected panel point to a layout regression.
- This complements the MCP `screen_capture`. Use this one when the measurement should run inside a test script.

## Failure checklist
- Reading the buffer before `Ready`.
- Assuming RGBA8 when PNG was requested, or the reverse.
- Getting the row stride wrong (width × 4).
- `CaptureSize` larger than the viewport makes the capture fail.
- A one-time permission prompt the owner never saw, because the session was unattended.
- Treating a colour-mean change as proof of a good effect.

## Sources
- [StudioCaptureService](https://create.roblox.com/docs/reference/engine/classes/StudioCaptureService) and [StudioScreenshotCapture](https://create.roblox.com/docs/reference/engine/classes/StudioScreenshotCapture): read as `.md` from create.roblox.com on 2026-10-25 (last_updated 2026-10-23). Found through the docs `llms.txt` index.

## Evidence limits
This is a new API documented two days before this research. It has not been run. Whether MCP `execute_luau` (Edit) has the plugin security these members need, and whether the permission prompt appears for MCP-driven code, are unknown.

## Next exercise
In a scratch place, run the recipe from Edit-mode MCP execution. Record whether a permission prompt appears, the status timeline, and the mean colour of a known grey part.

Related: [Track P index](INDEX.md) · [10 capture loop](10%20screen_capture%20verification%20loop.md) · [59 change detection](59%20Capture%20change%20detection%20and%20contact%20sheets.md) · [64 verification loops](64%20Verification%20loop%20library.md)
