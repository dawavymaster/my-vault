---
title: "Random animation probes can miss a known brief failure"
tags: [research, cinematography, animation, ai, verification]
date: 2026-10-16
---

# Random animation probes can miss a known brief failure

The first verifier samples 634 times, combining a regular offset grid with a second asymmetric schedule. Independent review found that frame 48.5 coincides with a key for the half-, quarter- and eighth-frame schedules; those schedules therefore have 633 off-grid probes. The one-frame schedule has 634. A separate Blender process then evaluates 401 reproducible random times using seed 6016. Those schedules test the same saved artifacts, but they do not produce the same maximum errors. The difference is informative: finite sampling does not guarantee that every short interpolation failure will be visited.

The random run finds the raw quarter-frame bake's large error, reaching approximately 0.37347 scene unit near frame 21.39669. It misses the narrow raw eighth-frame failure. For that finest raw bake, the random planted maximum is only about 0.000538. A careless summary could call the finest version excellent and erase the known 0.38844 failure. The saved verifier instead retains two failed expectations that random sampling would rediscover the dense regression in both support variants.

A targeted fresh-process check revisits frame 21.3125 for the eighth-frame artifact and frame 21.406 for the quarter-frame artifact. Both raw failures reproduce above 0.3 scene unit. Their compatible counterparts remain below the declared 0.002 diagnostic bound. These checks do not manufacture a new failure or replace the random results; they demonstrate why a known adversarial case belongs in the permanent test set.

The source IK evaluation is also checked in reverse order at all 401 random times. In this run, its recorded endpoint positions match the forward-order evaluation with zero measured difference. That narrows one possible explanation: the large raw discrepancy is not explained by a different source pose caused by the tested evaluation order. It does not prove order independence for every solver setting, animation or frame schedule.

For production, combine broad sampling with event-driven probes. Sample just before and after contact, at changes of parent or constraint, around abrupt orientation changes and around known export defects. Keep a small regression set with the exact saved source and baked artifact hashes. Random tests add coverage in regions that humans may overlook, while targeted tests preserve what the team has already learned. Neither should be described as a continuous mathematical proof.

An AI reviewer should report what each schedule actually found. Ask it to state the number and generation method of probe times, identify reused positions, and preserve failed expectations. If a new run produces a lower maximum, first ask whether its samples visited the previous worst time. Do not interpret a smaller sampled maximum as a better artifact when the artifact has not changed.

The practical lesson extends to VFX peaks and camera clipping. A short defect can fall between evenly spaced screenshots or random checks. Increase sampling around the transition that matters and retain enough context to explain it. The current case concerns rod-transform interpolation only; it does not establish a universal sampling rate for visual effects, gameplay or all cinematic animation.

## Evidence and scope

[Lab evidence](Artifacts/README.md) · [Measurements](Artifacts/experiment.json) · [Compatible comparison](Artifacts/compatible-euler/experiment.json) · [Independent probes](Artifacts/verification.json) · [Targeted verification](Artifacts/targeted-verification.json)

## Connections

[A useful animation control must fail for the intended reason](../Support%20and%20contact%20lab/A%20useful%20animation%20control%20must%20fail%20for%20the%20intended%20reason.md) · [An AI sampler must report timing failures separately from image gains](../../../03%20VFX/Cinematic%20Atlas/Phase-preserving%20VFX%20lab/An%20AI%20sampler%20must%20report%20timing%20failures%20separately%20from%20image%20gains.md) · [Dense motion index](INDEX.md)
