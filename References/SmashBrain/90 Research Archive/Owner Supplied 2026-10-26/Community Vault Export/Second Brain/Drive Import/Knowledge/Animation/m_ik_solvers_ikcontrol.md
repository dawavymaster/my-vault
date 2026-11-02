> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-animation
source: "Google Drive folder 'aihivemind' (brain/animation), imported 2026-10-23, scrubbed"
---
# IK Solvers and IKControl for R15
Skills: [[skill_animation]] (+ [[skill_avatar_characters]] · [[skill_modeling_blender]])
Source: `kaziislam11/roblox-motion-tools (studio/IKSolver.lua, IKContact.lua, Mirror.lua)`, `TK-DZ/Roblox-IK-R15`, `Roblox-Client-Tracker API-Dump`
- Runtime IK: use the built-in `IKControl` (child of Humanoid/AnimationController). Set `ChainRoot` (UpperArm), `EndEffector` (Hand), `Target` (Attachment/Part), optional `Pole`, `Type` = Transform / Position / Rotation / LookAt, `Weight` 0-1, `SmoothTime`, `Priority`.
- Good uses: feet on slopes/stairs, hand on door handle or flashlight aim, head `LookAt` toward a monster (HSP horror stare). Blend in with `Weight` tween, never pop it on.
- `IKControl:Solve()` is RobloxScript-only; the engine solves every frame after animations. Read results with `GetNodeWorldCFrame(i)` / `GetChainLength()`.
- Own solver core (CCD step): for each joint pivot, axis = cross(end-pivot, goal-pivot), angle = atan2(|cross|, dot); rotate joint by that, repeat a few sweeps until end is within tolerance.
- Guard degenerate cases: zero-length vectors return no rotation; exactly opposite vectors need a helper axis (pick X or Y not parallel) or the cross product is zero.
- Pole step: project the middle joint (elbow/knee) and the pole onto the plane perpendicular to root->end; rotate around root->end by the signed angle between them. Straight limb = skip.
- Contact baking: sample target path over time (Catmull-Rom between keyed points), solve IK per sample at a fixed Hz, write keys only on editable tracks. Classify residual error per sample to flag foot slide.
- Multiple limbs: sort constraints, solve alternately for N sweeps until all residuals under tolerance.
- Mirror pose L<->R: reflect position X, and for rotation flip matrix entries where exactly one of row/col is X (sign = rowSign*colSign).
- Blender path (R15 IK rig .blend + RbxAnimations addon): icosphere = arm/leg pole (position only), cube = hand/foot IK target, diamond = root/body, star = floor move; animate in Pose Mode, bake, export with addon.
```lua
local ik = Instance.new("IKControl")
ik.Type = Enum.IKControlType.Position
ik.ChainRoot, ik.EndEffector = char.RightUpperArm, char.RightHand
ik.Target = doorHandleAttachment; ik.Weight = 0
ik.Parent = char.Humanoid  -- then tween Weight to 1
```
Related: [[e_animation_editor_curves_ik]] · [[m_procedural_motion_authoring]] · [[d_avatar_body_rig_specs]]
Linked from: [[m_api_dump_client_tracker]]
