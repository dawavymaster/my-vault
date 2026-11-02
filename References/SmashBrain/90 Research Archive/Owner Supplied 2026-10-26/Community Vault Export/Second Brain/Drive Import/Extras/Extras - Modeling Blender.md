> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - extras
  - topic-modeling-blender
---
# Extras - Modeling Blender

Added on top of the Drive notes in [[skill_modeling_blender]]: fixes I checked against create.roblox.com/docs, gaps I filled, and an original example.

## Fixes, checks and gaps
- **Checked:** "1 Blender unit came in as 1 stud" depends on the export scale. Roblox's FBX importer has a scale option. Check the size in the importer preview before you accept.
- **Gap filled:** apply transforms (Ctrl+A > All Transforms) and recalculate normals before export. Most "inside-out" or wrongly sized imports come from these two.
- **Gap filled:** MeshPart limits: up to 20,000 triangles per mesh on import (check the current number in the importer). Keep props far lower for mobile.

## Links
Drive hub: [[skill_modeling_blender]] · Second Brain: Skill - Blender and Model Making · Second Brain Home · Index: [[Drive Import Home]]
