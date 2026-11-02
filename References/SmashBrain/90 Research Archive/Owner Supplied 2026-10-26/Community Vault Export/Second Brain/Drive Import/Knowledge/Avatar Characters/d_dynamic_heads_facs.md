> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-avatar-characters
source: "Google Drive folder 'aihivemind' (brain/avatar_characters), imported 2026-10-23, scrubbed"
---
# Dynamic Heads, FACS Face Controls and Emotes
Skills: [[skill_avatar_characters]] (+ [[skill_animation]])
Source: `roblox-docs/avatar/dynamic-heads/`, `avatar/avatar-emotes/`
- Dynamic head = head mesh with face bones + FaceControls instance; poses are FACS names (EyesLookLeft, LeftEyeClosed, JawDrop, Funneler...).
- Bone hierarchy: Root > HumanoidRootNode > LowerTorso > UpperTorso > Head > DynamicHead > eye and eyelid bones (LeftUpperInnerEyelid, RightLowerOuterEyelid...). Names must match exactly.
- In Blender add custom property `RootFaceJoint = DynamicHead` and map each FACS pose to an animation frame (Mapping New button); frame 0 = neutral.
- Export FBX with Animation on; import into Studio with animation Offset set so frames line up.
- In Studio: Animation Editor > Face button opens FACS sliders; keyframe values on the timeline (e.g. LeftEyeClosed 0-1).
- Face accessories (eyebrows/lashes) use vertex groups: Leader (follows head) / Follower groups, plus head cage, so they move with expressions.
- Moods: replace `mood` Animation under Animate LocalScript with your AnimationId for idle face.
- Emotes: build in Animation Editor, convert to CurveAnimation if needed, Publish to Roblox, get Asset ID, set it in Animation.AnimationId.
- HSP: blocky heads skip FACS; use simple decal faces unless doing scared-face cutscenes.
Related: [[d_avatar_body_rig_specs]] · [[d_makeup_face_decals]] · [[d_avatar_setup_tool]]
Used in: [[lesson_hair_shape_matches_head]] · [[lesson_hairline_coverage]]
