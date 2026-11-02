---
title: "Eclipse Blender bridge with explicit direction and outputs"
tags: [tool-research, art-pipeline, candidate]
date: 2026-10-24
evidence: source-reviewed-proposed-workflow
implementation_tested: false
---

# Eclipse Blender bridge with explicit direction and outputs

Related: [Art animation and media index](INDEX.md) · [Action baking as a constrained animation handoff](04%20Action%20baking%20as%20a%20constrained%20animation%20handoff.md) · [Rigify only where a control rig earns its complexity](08%20Rigify%20only%20where%20a%20control%20rig%20earns%20its%20complexity.md) · [Eclipse Video for synchronized reference review](13%20Eclipse%20Video%20for%20synchronized%20reference%20review.md)

| Decision field | Evidence |
| --- | --- |
| Tool type | Blender addon with local companion transport |
| Version | Release v1.5.16 Oct 20; README/bl_info still 1.5.15 |
| Blender 4.4.3 | Source declares minimum Blender 4.2; installed 4.4.3 within range, end-to-end untested |
| License | No project license found in inspected root |
| Cost | Public release; exact usage terms not established |
| Maintenance | Latest release calls camera FOV export experimental |
| Recommendation | Preserve existing bridge; validate before upgrade |

The creator source exposes rig import, camera-rig creation and sending sampled paired animation to Eclipse. The latest release metadata is 1.5.16, but the inspected README and registration metadata still say 1.5.15. Preserve that mismatch in the installation record. Experimental FOV export is a feature to test, not a guarantee of camera parity.

Separate three exchanges: importing an Eclipse-exported rig into Blender, exporting an armature description, and transferring sampled motion or camera data. Success in one does not certify the others. Establish which application owns the editable master for the current shot. If Eclipse owns the performance and Blender only supplies a physical prop, do not introduce a second animation master unnecessarily.

Adoption plan: keep the existing bridge toolkit identified in project context. First inspect its version and current connection state; the parent inventory says Blender MCP is presently unreachable, which is not proof that the Eclipse bridge itself is absent. Do not reinstall to solve an unrelated connection error. A later update should be isolated and compared with the preserved working version.

Acceptance experiment: transfer a one-second witness with a torso turn, one rigid arm lift, a planted foot, a translated root and a camera-FOV change. Record mapping, direction, frame rate and pivot conventions. Compare source and destination at start, middle, end and the contact interval. Use a second camera to expose alignment errors hidden by the hero view. Fail on ambiguous bone names, unexpected rest-pose offsets, drifting contacts or FOV mismatch.

Claude should diagnose the first failing exchange stage and retain the original data. Avoid compensating for an unknown conversion by applying arbitrary scale or ninety-degree rotations to the entire character. Preserve R6 structure and Eclipse as primary. Source reading here did not start a server, read credentials, transfer animation or validate local connectivity.

## Primary evidence

- [Eclipse Blender creator source](https://github.com/riftkuro/eclipse-blender)
- [Eclipse Blender1.5.16](https://github.com/riftkuro/eclipse-blender/releases/tag/v1.5.16)
