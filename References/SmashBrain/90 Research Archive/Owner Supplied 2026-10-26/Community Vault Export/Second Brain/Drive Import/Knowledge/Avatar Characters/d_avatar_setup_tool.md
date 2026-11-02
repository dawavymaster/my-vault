> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-avatar-characters
source: "Google Drive folder 'aihivemind' (brain/avatar_characters), imported 2026-10-23, scrubbed"
---
# Avatar Setup Tool (Custom Body to Roblox Avatar)
Skills: [[skill_avatar_characters]] (+ [[skill_studio_workflow]])
Source: `roblox-docs/avatar/avatar-setup/`, `avatar/avatar-iec/`
- Avatar tab > Avatar Setup: select model, set Type (Body, Layered, Eye Layered, Rigid) and press Set Up.
- Accepts partial inputs: unrigged mesh, body-only rig, head-only rig, or fully rigged; tool auto-rigs, cages and adds face controls for missing parts.
- Preset: Platform Avatar (standard rules) vs Development Avatar (game-only, looser).
- Editing tools: Attachment Tool (move attachment points) and Cage Brush (push/pull cage).
- Test panels: Check Body (animations, emotes), Check Face (expressions), Skin Tone Selector, Test in Experience. Then Save/Upload.
- Input body rules: A-pose/T-pose, contiguous mesh per part, a neck present, roughly proportional limbs, symmetric. Mouthparts (teeth/tongue) and eyes as separate mesh for faces.
- Folder workflow: one model with all accessories (NatureArcherGirl_Hat, _Hair, _Pants...) as children.
- Add from catalog by AssetID; in-experience creation can sell bodies via Avatar Creation Tokens (token ID used by AvatarCreationService).
Related: [[d_avatar_body_rig_specs]] · [[d_ugc_validation_checks]] · [[d_dynamic_heads_facs]]
Used in: blender_setup (not imported) · roblox_studio_setup (not imported)
Linked from: [[d_avatar_editor_context_menu]]
