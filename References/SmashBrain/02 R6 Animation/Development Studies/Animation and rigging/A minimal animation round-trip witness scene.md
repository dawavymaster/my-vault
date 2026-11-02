---
title: "A minimal animation round-trip witness scene"
tags: [development, art, animation-and-rigging]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# A minimal animation round-trip witness scene

Blender's FBX exporter can bake animation, but action association and bone orientation have exchange caveats. [Official exporter notes](https://docs.blender.org/manual/en/5.3/files/import_export/fbx_legacy.html).

A production animation needs a small witness scene that can reveal pipeline changes without the noise of a complete cinematic. For SMASH, include a neutral pose, one foot-supported step, a shoulder rotation, a prop attachment and a brief fast extremity motion. These tests target scale, orientation, hierarchy, contact and sampling. They are diagnostic assets, not replacement moves.

Keep source dimensions and expected landmarks in a human-readable record beside the scene. The vault already notes importer rescaling and rotation problems; a witness should make those differences measurable rather than relying on memory. Record the source application version, export settings, imported dimensions and the observed orientation of a clearly asymmetric marker.

A failure is a pipeline update that appears successful because the character stands upright, while an attachment bone is reversed or the fast hand motion loses its peak. Another is validating an export by reopening it in the same rich authoring scene, where surviving constraints conceal missing data. Reimport into a clean scene and later verify the intended Studio route only when implementation is authorized. Compare the witness before reviewing large hero sequences. If it fails, isolate the conversion stage first; changing dozens of finished clips to compensate for one pipeline error would spread the defect and make future corrections expensive.

Related: [Discipline index](INDEX.md) · [Constraint baking without changing the pose](Constraint%20baking%20without%20changing%20the%20pose.md) · [Secondary motion with an explicit settling deadline](Secondary%20motion%20with%20an%20explicit%20settling%20deadline.md) · [Scale variants without stretching contact logic](Scale%20variants%20without%20stretching%20contact%20logic.md)

## Sources and evidence scope

- [Blender Manual - FBX Legacy](https://docs.blender.org/manual/en/5.3/files/import_export/fbx_legacy.html)

<!-- development:bridge -->
## Cross-discipline consequence

[Pivots and true dimensions through the importer](../../../05%20Models%20and%20Materials/Development%20Studies/Modeling%20and%20materials/Pivots%20and%20true%20dimensions%20through%20the%20importer.md) — A witness action exposes scale, pivot and orientation differences across the import boundary.
<!-- /development:bridge -->
