> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Studio Camera

> [!success] Checked 2026-10-22
> [Studio interface](https://create.roblox.com/docs/studio/overview) (old ui-overview link dead; checked 2026-10, source: https://create.roblox.com/docs/studio/overview) for the 3D viewport, and [Studio](https://create.roblox.com/docs/reference/engine/classes/Studio) for the settings object. The script-editor line range is a different viewport: [[ScriptEditorService]].

The 3D viewport is the Workspace. WASD moves the camera, Q and E move it down and up, and F focuses the selection. Right-drag looks around. The scroll wheel zooms, and so do Ctrl or Cmd with `=` and `-`. `O` also zooms out. Comma and period rotate. If F has a focused part, comma and period orbit that part. Middle-drag pans.

Shift, held with a movement key, changes the camera speed. The page does not say that change is slower.

Holding right mouse and scrolling changes the scroll speed. That control is a Studio beta: File > Beta Features > New Studio Camera Controls. The visualization menu in the viewport also sets the scroll speed. The page publishes no studs-per-second number.

The `Studio` settings object lives under Studio Settings > Studio. Its class blurb says it represents script editor settings, and the same page also publishes the camera properties. Every camera property below is ReadOnly in the dump, and the dump also lists a write security. The page does not say a plugin write succeeds. None of them publish a default number.

PluginSecurity read and write:

- `Camera Speed` is studs per second while movement keys are held.
- `Camera Shift Speed` is studs per second while Shift is held with those keys.
- `Camera Mouse Wheel Speed` is how many studs one wheel step moves.
- `Camera Zoom to Mouse Position` zooms toward the cursor. The description says this one is set in the Studio tab.

RobloxScriptSecurity read and write, so a plugin cannot read them:

- `Camera Pan Speed`
- `CameraShiftFactor`, the multiplier while Shift is held
- `CameraNavigationModel`
- `Camera Speed Adjust Binding`
- `CameraTweenFocus`, smooth focus on a selected object

Those five descriptions say to change them in the Studio tab. `Camera Speed`, `Camera Shift Speed`, and `Camera Mouse Wheel Speed` do not repeat that sentence.

## Links
[[Studio and Tooling]] · [[Studio Settings and Beta Features]] · [[Studio Keyboard Shortcuts]] · [[ScriptEditorService]]
