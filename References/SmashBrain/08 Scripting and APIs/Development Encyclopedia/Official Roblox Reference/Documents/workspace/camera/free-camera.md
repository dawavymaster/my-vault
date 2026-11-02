---
title: Free camera mode — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: workspace/camera/free-camera.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/workspace/camera/free-camera.md
license: CC-BY-4.0 prose; MIT code samples
---

# Free camera mode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/workspace/camera/free-camera.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

Roblox provides a custom debug **free camera mode** (freecam) to experience owners and editors, which detaches the camera from your character so you can fly it freely through your experience for capturing scenes the default camera can't reach. It's especially useful for capturing cinematic screenshots and videos, as well as spectating players in live games and debugging issues.

[Upstream media: Cinematic free camera montage](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/workspace/free-camera/Freecam-Showcase.mp4)


## Availability

You can use free camera mode in two places:

- **Roblox Studio** - freecam is available during [playtesting](../../studio/testing-modes.md#playtesting) sessions.
- **The live client** - you must be the experience owner, or be granted edit permissions in the experience.



Currently, freecam can only be toggled on with a keyboard (<kbd>Left Shift</kbd> + <kbd>P</kbd>). Once active, it can be controlled with either keyboard and mouse or a gamepad.



## How to toggle

Press <kbd>Left Shift</kbd> + <kbd>P</kbd> to toggle free camera mode on or off. When enabled, the camera detaches from your character and your on-screen UI is automatically hidden so you get an unobstructed view of the scene.

[Upstream media: Toggling free camera on and off with LeftShift+P](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/workspace/free-camera/Freecam-Toggle.mp4)


## Input Action System

The enhanced free camera capabilities described on this page — including the [configuration menu](#configuration-menu) and [cinematic post-processing](#custom-post-processing) — run on the [Input Action System](../../input/input-action-system.md) (IAS) and are available only when your experience is opted into the upgraded IAS player scripts.

To opt in, set [Workspace.PlayerScriptsUseInputActionSystem](../../reference/engine/classes/Workspace.md) to [Enabled](../../reference/engine/enums/RolloutState.md) to allow free camera controls to run on IAS so inputs sink cleanly alongside your default gameplay actions.

## Camera controls

In freecam mode, the camera can move and rotate to your desired positioning independent of the character and scene. The following controls are available to control the camera:

<table>
<thead>
  <tr>
    <th>Action</th>
    <th>Keyboard &amp; Mouse</th>
    <th>Gamepad</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>Move forward / left / back / right</td>
    <td><kbd>W</kbd> <kbd>A</kbd> <kbd>S</kbd> <kbd>D</kbd></td>
    <td>Left thumbstick</td>
  </tr>
  <tr>
    <td>Change elevation (up / down)</td>
    <td><kbd>E</kbd> / <kbd>Q</kbd></td>
    <td><kbd>R2</kbd> / <kbd>L2</kbd></td>
  </tr>
  <tr>
    <td>Rotate / pan the view</td>
    <td>Hold the right mouse button and drag, or pan on a trackpad</td>
    <td>Right thumbstick</td>
  </tr>
  <tr>
    <td>Zoom (field of view)</td>
    <td>Mouse scroll wheel, or trackpad pinch</td>
    <td><kbd>X</kbd> / <kbd>Y</kbd></td>
  </tr>
  <tr>
    <td>Roll (tilt left / right)</td>
    <td><kbd>Z</kbd> / <kbd>C</kbd> — double-tap either key to reset roll</td>
    <td><kbd>L1</kbd> / <kbd>R1</kbd> — double-tap to reset roll</td>
  </tr>
  <tr>
    <td>Move slower for precise framing</td>
    <td>Hold <kbd>Shift</kbd> while moving</td>
    <td>&mdash;</td>
  </tr>
  <tr>
    <td>Open the configuration menu</td>
    <td><kbd>&uarr;</kbd> (up arrow)</td>
    <td>D-pad Up</td>
  </tr>
</tbody>
</table>

### Movement

Use <kbd>W</kbd> <kbd>A</kbd> <kbd>S</kbd> <kbd>D</kbd> (or the left thumbstick) to fly the camera through your scene.

[Upstream media: WASD movement in free camera](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/workspace/free-camera/Freecam-Movement.mp4)


### Elevation

Use <kbd>E</kbd> and <kbd>Q</kbd> (or <kbd>R2</kbd> / <kbd>L2</kbd>) to raise and lower the camera vertically.

[Upstream media: Raising and lowering the free camera with E and Q](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/workspace/free-camera/Freecam-Elevation.mp4)


### Rotation

Hold the right mouse button and drag (or use the right thumbstick) to rotate and pan the view toward your subject.

[Upstream media: Rotating and panning the free camera view](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/workspace/free-camera/Freecam-Rotation.mp4)


### Field of view

Scroll the mouse wheel (or press <kbd>X</kbd> / <kbd>Y</kbd> on a gamepad) to zoom the field of view. Narrowing the field of view produces a tighter, more telephoto framing on distant subjects.

[Upstream media: Zooming the field of view with the mouse wheel](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/workspace/free-camera/Freecam-FOV.mp4)


### Roll

Use <kbd>Z</kbd> and <kbd>C</kbd> (or <kbd>L1</kbd> / <kbd>R1</kbd>) to roll the camera for a Dutch-angle effect. Double-tap either roll control to snap the camera back to the default level.

[Upstream media: Rolling the free camera for a Dutch-angle effect](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/workspace/free-camera/Freecam-Roll.mp4)


## Configuration menu

Press <kbd>&uarr;</kbd> (or D-pad Up) to open the on-screen **config menu**, which exposes deeper adjustments for fine-tuning your shot.

Navigate the menu with the following controls:

- <kbd>&uarr;</kbd> <kbd>&darr;</kbd> move the selection through the list.
- <kbd>&rarr;</kbd> enters a group or selects an item to edit.
- <kbd>&larr;</kbd> goes back to the previous level, or closes the menu from the top level.
- When editing an item, <kbd>&larr;</kbd> <kbd>&rarr;</kbd> adjust the value and <kbd>&uarr;</kbd> <kbd>&darr;</kbd> exit editing.

On a gamepad, use the D-pad in the corresponding directions.

[Upstream media: Opening and navigating the free camera config menu](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/workspace/free-camera/Freecam-Menu.mp4)


### Movement, rotation, roll, and field of view

Each of these motion controls exposes two independent settings in the config menu:

- **Speed** controls how fast the value changes. Increase it to cover ground, zoom, tilt, or pan more quickly; decrease it for fine, precise adjustments.
- **Stiffness** controls how the camera settles into an input change. Higher stiffness is snappy and follows your input tightly with little smoothing; lower stiffness adds damping so the camera eases in and out gradually for smoother, more cinematic motion.






**High speed** — the camera rotates quickly:

[Upstream media: Fast camera rotation with high speed](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/workspace/free-camera/Freecam-Speed-Fast.mp4)






**Low speed** — the camera rotates slowly for precise framing:

[Upstream media: Slow camera rotation with low speed](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/workspace/free-camera/Freecam-Speed-Slow.mp4)











**High stiffness** — the camera follows input tightly and stops sharply:

[Upstream media: Snappy camera rotation with high stiffness](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/workspace/free-camera/Freecam-Stiffness-Snappy.mp4)






**Low stiffness** — the camera eases in and out for smoother, more cinematic motion:

[Upstream media: Smooth camera rotation with low stiffness](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/workspace/free-camera/Freecam-Stiffness-Smooth.mp4)






### UI visibility

Control which on-screen interface stays visible so you can capture a clean shot or keep key information on screen.

- **Screen GUIs** — toggle the experience's on-screen UI overlays. Set to **On** to keep them visible, or **Off** to hide them for an unobstructed view.
- **Leaderboard** — toggle the player leaderboard. Set to **On** to keep it on screen, or **Off** to hide it.

[Upstream media: Toggling the experience](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/workspace/free-camera/Freecam-ScreenGuis.mp4)


[Upstream media: Toggling the player leaderboard](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/workspace/free-camera/Freecam-Leaderboard.mp4)


### Player Lock

Player Lock keeps the camera trained on a specific player's character as they move, so you can follow the action without manually tracking.

- **Enable** — turn Player Lock on or off. When on, the camera follows the chosen target; when off, the camera moves freely.
- **Target** — cycle through the players in the server to choose who the camera locks onto.

[Upstream media: Enabling Player Lock to follow a player](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/workspace/free-camera/Freecam-PlayerLock-Enable.mp4)


[Upstream media: Cycling the Player Lock target between players](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/workspace/free-camera/Freecam-PlayerLock-Cycle.mp4)


### Custom post-processing

Layer cinematic [post-processing effects](../../environment/post-processing-effects.md) onto your shot. **Enable** disables all existing post-processing effects in favor of custom freecam ones, and each effect below can then be toggled and fine-tuned on its own:

- [**Depth of Field**](../../environment/post-processing-effects.md#depth-of-field) blurs parts of the scene that aren't in focus — great for drawing the eye to a subject or softening a distant background.
- [**Bloom**](../../environment/post-processing-effects.md#bloom) exaggerates bright lights so light-colored areas glow, simulating a camera pointed at a strong light source.
- [**Blur**](../../environment/post-processing-effects.md#blur) applies a Gaussian blur across the entire view for soft, dreamy, or fully out-of-focus looks.
- [**Color Correction**](../../environment/post-processing-effects.md#color-correction) adjusts brightness, contrast, saturation, and tint to set the mood or grade the overall color of your shot.
- [**Sun Rays**](../../environment/post-processing-effects.md#sun-rays) casts a halo of light with rays around the sun, shaped by objects between the camera and the sun for realistic light and shadow.
- [**Color Grading**](../../environment/post-processing-effects.md#color-grading) changes how rendered colors map to the screen — switch between the vivid modern look and a less-saturated retro tone.

[Upstream media: Adjusting Depth of Field in the free camera post-processing menu](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/workspace/free-camera/Freecam-PostProcessing-DepthOfField.mp4)


[Upstream media: Adjusting Color Correction in the free camera post-processing menu](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/workspace/free-camera/Freecam-PostProcessing-ColorCorrection.mp4)


## GUI visibility shortcuts

Separate from the config menu's [UI visibility](#ui-visibility) toggles, Roblox provides engine-level keyboard shortcuts that hide categories of on-screen UI, useful for capturing a clean shot without any interface. They work in the **live client** and in a Studio **playtest**, and are available to the same audience as free camera — the experience owner or a user with edit permission (and always in Studio). Press the same shortcut again to restore.

These controls are currently available for keyboard only. Hold <kbd>Ctrl</kbd> (or <kbd>⌘</kbd> on macOS) and <kbd>Left Shift</kbd>, then press:

<table>
<thead>
  <tr>
    <th>Shortcut</th>
    <th>Hides / shows</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td><kbd>Ctrl</kbd><kbd>Left Shift</kbd><kbd>G</kbd></td>
    <td>The Roblox-provided **Core UI**, such as the top bar and menus.</td>
  </tr>
  <tr>
    <td><kbd>Ctrl</kbd><kbd>Left Shift</kbd><kbd>C</kbd></td>
    <td>Developer-created [ScreenGuis](../../reference/engine/classes/ScreenGui.md) (on-screen 2D UIs).</td>
  </tr>
  <tr>
    <td><kbd>Ctrl</kbd><kbd>Left Shift</kbd><kbd>B</kbd></td>
    <td>Developer-created [BillboardGuis](../../reference/engine/classes/BillboardGui.md) (world-space 3D billboards).</td>
  </tr>
  <tr>
    <td><kbd>Ctrl</kbd><kbd>Left Shift</kbd><kbd>N</kbd></td>
    <td>Player nameplates (names and health bars).</td>
  </tr>
</tbody>
</table>

**<kbd>Ctrl</kbd><kbd>Left Shift</kbd><kbd>G</kbd>** — toggle the Roblox Core UI:

[Upstream media: Hiding the Roblox Core UI with Ctrl+Left Shift+G](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/workspace/free-camera/Freecam-CtrlShiftG.mp4)


**<kbd>Ctrl</kbd><kbd>Left Shift</kbd><kbd>C</kbd>** — toggle the experience's on-screen GUIs:

[Upstream media: Hiding the experience](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/workspace/free-camera/Freecam-CtrlShiftC.mp4)


**<kbd>Ctrl</kbd><kbd>Left Shift</kbd><kbd>B</kbd>** — toggle developer-created BillboardGuis:

[Upstream media: Hiding BillboardGuis with Ctrl+Left Shift+B](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/workspace/free-camera/Freecam-CtrlShiftB.mp4)


**<kbd>Ctrl</kbd><kbd>Left Shift</kbd><kbd>N</kbd>** — toggle player nameplates:

[Upstream media: Hiding player nameplates with Ctrl+Left Shift+N](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/workspace/free-camera/Freecam-CtrlShiftN.mp4)

Related: [Subject index](../../../Indexes/workspace.md) · [Reference home](../../../INDEX.md)
