---
title: 02 Optimization campaign contract
date: '2026-10-24'
tags:
- studio-training
- optimization
- production
type: original-production-guidance
evidence_status: proposed workflow; not demonstrated game mastery
---

# Optimization campaign contract

Related: [Training index](INDEX.md) Â· [Library index](../../../90%20Research%20Archive/Campaigns/Professional%20Knowledge%20Library%202026-10-24/INDEX.md) Â· [Current owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) Â· [01 Competence is an evidence loop](01%20Competence%20is%20an%20evidence%20loop.md)

Treat optimization as preserving an experience under a measured resource constraint. First declare the game, build, target device tier, player population, graphics setting, resolution, capture duration, warmup and scenario. A desktop editor capture and a phone client capture are different experiments. State what the player must still be able to see, hear, do and understand after the change. A lower resource number is not a win if aiming, attack readability, horror tension or progression correctness regresses.

Primary-source anchor: Roblox's MicroProfiler exposes per-frame work and emphasizes consistent frame times, not just average frame rate. Its Scene Analysis views help identify the instances and categories contributing to scene resources. These tools answer different questions; neither alone proves an experience is optimized. See [MicroProfiler](https://create.roblox.com/docs/performance-optimization/microprofiler) and [Scene Analysis](https://create.roblox.com/docs/performance-optimization/scene-analysis). The following experiment design is original production guidance, not an official universal budget.

Write a hypothesis before editing. It should identify a suspected mechanism, a measurable signal, a controlled intervention and a quality constraint. For example: overlapping translucent impact layers may drive the worst combat frames; reduce their screen coverage while keeping the directional cue and contact flash; compare the same battle route and inspect whether defenders still identify the attack. The hypothesis does not assert the bottleneck in advance. If the trace points to script work instead, revise the hypothesis rather than forcing a visual downgrade.

Capture a baseline that includes steady play, a stress moment and a cleanup period. Save enough context to replay the scene: camera route, active entities, effect event schedule and input sequence where possible. Use several runs and report variability. A one-off fastest run invites selection bias. Do not add CPU and GPU frame times as if they necessarily occur serially; inspect the actual timeline and the critical path. Do not confuse network latency with local frame time or server simulation delay.

Make one bounded intervention, then collect the same evidence again. Summarize median, tail frame times, longest spikes, memory over a lifecycle, relevant network traffic and time to interactive where applicable. The local performance review utility computes nearest-rank frame percentiles and flags changed context; it does not parse every profiler format, identify causality, estimate statistical confidence or certify acceptance. Its synthetic tests verify arithmetic and rejection behavior only.

Create a quality guardrail for the subsystem being changed. Animation optimization must preserve important contacts, silhouettes and transition intent. VFX scaling must preserve gameplay-significant origins, direction and threat timing. World streaming must preserve traversal safety and restore references when content returns. Audio reductions must preserve warning cues and speech intelligibility. UI throttling must preserve timely confirmation of actions. The guardrail is judged from the resulting experience, not assumed from a code diff.

Stop an experiment when a real dependency is unavailable rather than inventing data. A device not tested stays untested. A server under synthetic load is not a production population. If quality improves but cost remains high, keep the candidate separate and continue measuring. If cost improves while quality fails, revert or revise the intervention. Store before/after artifacts, the exact environment and the decision so the next assistant does not repeat a disproven optimization.

Useful initial frame budgets can be derived from a chosen target: 1000 divided by target FPS gives milliseconds per frame. That arithmetic does not allocate a universal budget to every subsystem or promise that every device can meet it. Let the product's actual audience, competitive requirements and measured hardware determine the final targets.
