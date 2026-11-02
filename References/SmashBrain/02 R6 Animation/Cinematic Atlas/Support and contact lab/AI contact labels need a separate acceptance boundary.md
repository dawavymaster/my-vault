---
title: "AI contact labels need a separate acceptance boundary"
tags: [research, animation, cinematography, contact, ai]
date: 2026-10-16
implementation_tested: false
offline_experiment: true
---

# AI contact labels need a separate acceptance boundary

The UnderPressure paper studies learned foot-contact detection and cleanup. Its authors use synchronized motion and pressure-insole data, estimate vertical ground-reaction components from motion, derive contact labels, and use those estimates in an IK cleanup workflow. The paper reports an overall contact F1 score of 0.947 for its method versus 0.909 for its optimized threshold baseline on its stated test split. These are the authors' results, not locally reproduced measurements. The HTML study covered the method, dataset and evaluation sections; the repository README was also inspected. No dataset, checkpoint or dependency was downloaded or executed.

This source motivates an important separation in the original lab. Our contact intervals are authored, not inferred by a model. The planted feet are fixed because the script explicitly declares them fixed for the whole short sequence. The experiment can measure whether the resulting points stay put, but it cannot claim to have discovered the correct support labels from motion. Nor can it infer how much weight each foot bears merely from the small endpoint residual.

For a future AI-assisted pipeline, keep the model's predicted support intervals alongside the original motion and an independently reviewable reference. A cleanup process should not overwrite the only copy of its input. If a model mistakenly labels a swinging foot as planted, an otherwise competent IK solver could faithfully enforce the wrong constraint. A clean-looking static foot is therefore insufficient evidence that the classification was correct.

The proposed acceptance plan separates label quality, geometric cleanup and performance quality. Label review asks whether the chosen intervals match the intended action. Geometric review measures slip and penetration during those intervals in a consistent coordinate space. Performance review examines whether the pelvis, knees, torso and timing still express the action after cleanup. A pass in one category should not erase a failure in another. This three-part protocol is original project guidance rather than a reproduced method from the paper.

Test examples should reflect the destination characters and actions. A stylized fighter may have large feet, unusual limb proportions, a hovering stance or intentionally exaggerated timing. Treat those differences as reasons to validate assumptions, not automatic evidence that a human-motion model will fail or succeed. Select a small, documented set of representative clips before considering broader use. Include deliberate non-contact periods and transitions so the evaluation is not dominated by easy stationary poses.

Keep frame rate, root conventions and scale explicit. A label at one sample rate must be mapped carefully when motion is retimed. A support interval can change meaning if the action is sped up, a step is removed or the root is edited after inference. The acceptance record should identify whether labels were predicted before or after each transformation. Otherwise a later assistant may trust a once-valid label that no longer corresponds to the edited clip.

This research does not authorize a new model installation or a replacement for approved locomotion. It supplies a version-scoped source and a practical review boundary for future work. In SMASH Universe, cinematic contact remains separate from gameplay control authority: ordinary actions do not gain stun, anchoring, dragging or input denial through an animation cleanup step. The G-only rule remains unchanged.

## Evidence and related work

- [Final experiment](Artifacts/experiment.json) · [Fresh-process checks](Artifacts/verification.json) · [Preview scope](Artifacts/package.json)
- [Planted rig](Artifacts/planted.blend) · [Following control](Artifacts/following.blend) · [Original preview](Artifacts/planted-preview.mp4)
- [Comparison one](Artifacts/comparison-1.jpg) · [Comparison two](Artifacts/comparison-2.jpg)
- [UnderPressure paper, HTML v1](https://arxiv.org/html/2208.04598v1) — Primary method, dataset and evaluation text read, including Table 2. Numeric results are attributed to the authors and not independently reproduced.
- [Official UnderPressure implementation](https://github.com/InterDigitalInc/UnderPressure) — README inspected for implementation and data workflow. No local model or dependency execution.
- [A contact ledger for changing support](../../Development%20Studies/Animation%20and%20rigging/A%20contact%20ledger%20for%20changing%20support.md)
- [Retiming an action without moving its meaning](../../Development%20Studies/Animation%20and%20rigging/Retiming%20an%20action%20without%20moving%20its%20meaning.md)
- [Fixed-length reach makes impossible targets visible](Fixed-length%20reach%20makes%20impossible%20targets%20visible.md)
- [Support and contact index](INDEX.md)
