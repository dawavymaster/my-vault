---
title: "ARDY motion demos and a Roblox retargeting acceptance plan"
tags: [research, cinematography, animation, ai, evidence]
date: 2026-10-16
implementation_tested: false
offline_experiment: true
---

# ARDY motion demos and a Roblox retargeting acceptance plan

ARDY is a current primary research reference for interactive motion generation. Its project describes autoregressive motion diffusion with root and body control, including text and spatial constraints. This session downloaded two official demonstration clips and visually inspected twelve sampled positions from each. The model, checkpoints and dependencies were not installed or executed. The evidence therefore consists of the researchers' published capability descriptions and sampled demonstration imagery, not an independent reproduction.

The limp example shows a blue-gray human figure against a white ground grid. Early selected poses have a forward lean and asymmetric limbs; later samples show changed facing and travel away from the initial view. The source filename identifies the limp demonstration. The approximately one-second sampling interval is too coarse to evaluate continuous foot contacts, gait smoothness or transient joint problems. Small interface text was not reliably legible and is not transcribed as evidence.

The trajectory example shows a red point path on the same kind of ground grid. Samples around 1.782 to 3.563 seconds show the figure near a curved portion; selected poses around 4.454 to 6.236 seconds show changing orientation. Later samples continue across the image after much of the red path leaves view. These images support a description of visible path context and turning poses. They do not provide measured path-following error, inference latency or reliable foot-sliding estimates.

The repository README was pinned to commit e706e27acc88070918308a10922b8f7174d0825e. It documents an Ubuntu/RTX development setup, a gated text encoder, multiple skeleton/frame-rate configurations, and NPZ motion exports with joint/root data. Optional postprocessing addresses foot skating. These outputs are not native Roblox animation assets. Upstream setup and benchmark instructions were read; no local model benchmark or Roblox import test was performed. Version pinning makes the reading reproducible without implying that the tool has been integrated.

The original production proposal is to use such motion as a candidate source for constrained blocking. First choose a short action with a simple intended path and a clearly named support pattern. Store the prompt, seed if available, model/checkpoint identity, skeleton definition and exported frame rate. Keep the raw output before any retargeting or cleanup. This separates a generation defect from a later conversion defect and allows a useful comparison if the cleaned result improves visually but drifts from the original path.

Next build an explicit skeleton correspondence. Match rest-pose axes, root conventions, joint hierarchy and scale before evaluating style. A character with different proportions may need altered reach, shoulder placement and foot offsets even if joint names match. Compare the source and target at a small set of meaningful poses, then inspect the full interval for discontinuities. No automated name-based mapping should be treated as proof of a correct retarget. The current campaign did not create or test this mapping.

Contact and trajectory deserve separate acceptance criteria. Measure foot drift only during declared support intervals; moving feet in a swing phase are expected. Measure root-path deviation against the intended path in consistent units, not pixels from a moving camera. For a hand interaction, use a partner-relative contact witness and inspect the surfaces. A pleasing locomotion sample does not establish reliable paired combat animation. The project-specific contact ledger remains necessary after any generative step.

Finally, evaluate the proposed motion in the actual camera and silhouette of the destination character. A realistic narrow arm gesture may disappear on a stylized Roblox rig, while exaggerated elbow separation may improve readability. Such adaptation is an artistic decision that must preserve the move's timing and gameplay meaning. Keep generated motion away from approved locomotion until a separately authorized implementation review. The present deliverable is a research and acceptance plan with saved evidence, not a replacement locomotion system or a promise of one-click AI VFX creation.

## Evidence and related work

- [ARDY text limp video](Media/ardy-text_limp.mp4) · [12 sampled positions](Evidence/ardy-text_limp-contact.jpg)
- [ARDY constraint traj1 video](Media/ardy-constraint_traj1.mp4) · [12 sampled positions](Evidence/ardy-constraint_traj1-contact.jpg)
- [Source and sample manifest](Artifacts/session04-ardy-manifest.json) · [Pinned repository identity](Artifacts/session04-ardy-version.json)
- [ARDY project and official demonstrations](https://research.nvidia.com/labs/sil/projects/ardy/) — Primary project page read; two demonstration clips sampled locally, twelve positions each.
- [Pinned ARDY repository README](https://github.com/nv-tlabs/ardy/blob/e706e27acc88070918308a10922b8f7174d0825e/README.md) — Setup, export and benchmark documentation read. No installation, model execution or runtime integration.
- [Rest-pose axes as a rig compatibility contract](../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/Rest-pose%20axes%20as%20a%20rig%20compatibility%20contract.md)
- [Reducing animation keys by contact error](../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/Reducing%20animation%20keys%20by%20contact%20error.md)
- [Retiming an action without moving its meaning](../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/Retiming%20an%20action%20without%20moving%20its%20meaning.md)
- [A contact coordinate does not certify a convincing performance](A%20contact%20coordinate%20does%20not%20certify%20a%20convincing%20performance.md)
- [Camera and motion lab index](INDEX.md)
