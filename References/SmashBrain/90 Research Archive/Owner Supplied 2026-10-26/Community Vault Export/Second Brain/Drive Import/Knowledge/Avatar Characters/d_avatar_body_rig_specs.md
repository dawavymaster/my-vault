> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-avatar-characters
source: "Google Drive folder 'aihivemind' (brain/avatar_characters), imported 2026-10-23, scrubbed"
---
# Avatar Body Structure: R6, R15, Attachments, Rigs
Skills: [[skill_avatar_characters]] (+ [[skill_animation]])
Source: `roblox-docs/avatar/character-customization/`, `avatar/specifications/`, `avatar/character-bodies/`, `avatar/adaptive-animation/`, `art/resources/`, `avatar-anatomy/`
- R6 = 6 parts (Head, Torso, Left/Right Arm, Left/Right Leg) + HumanoidRootPart; simple blocky, few joints.
- R15 = 15 parts: Head, Upper/LowerTorso, Upper/Lower arm+Hand, Upper/Lower leg+Foot, plus HumanoidRootPart. Each has named Attachments (HatAttachment, FaceFrontAttachment, NeckRigAttachment, WaistCenterAttachment...).
- Accessories snap by matching attachment names; head attachments must be placed on the head surface (wrong placement = floating hats).
- High-fidelity bodies add finger bones (Thumb1-3, Index1-3, Middle, Ring, Pinky) and toe/foot joints.
- Body scale types: Classic, Rthro Normal, Rthro Slender; accessories carry AvatarPartScaleType to rescale correctly.
- An avatar body = geometry + rigging (bones) + cages & attachments; all three needed.
- Character model: Humanoid + body parts + HumanoidDescription/BodyPartDescription objects for appearance.
- Adaptive animation for custom rigs: import with HumanoidRigDescription (+ DigitsRigDescription for fingers); use T-pose mode, Enforce T-pose, Symmetry tool to map bones.
- Sample bodies to start from: Blocky, Mannequin, Goblin, Robuta, Lola, Creature (non-humanoid).
Related: [[lesson_blender_blocky_character]] · [[d_avatar_setup_tool]] · [[d_classic_clothing_templates]]
Used in: hsp_ranger_maple_model (not imported) · [[lesson_hairline_coverage]]
Linked from: [[d_dynamic_heads_facs]] · [[m_ik_solvers_ikcontrol]]
