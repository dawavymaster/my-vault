---
title: "Cinematic effect budgets - preserve the event at lower quality"
date: 2026-10-26
tags: [cutscenes, vfx, optimization, testing]
evidence: sampled-review-and-original-production-guidance
session: 035
---

# Cinematic effect budgets - preserve the event at lower quality

## A verified technical starting point

Roblox's [performance improvement documentation](https://create.roblox.com/docs/performance-optimization/improve) explains that rendering work is client-side, highlights draw-call inspection, notes that particles and decals do not batch well, and warns about transparency overdraw and changing emitter properties. These facts do not provide a universal particle budget. The following experiment design is an original proposal for the Goalbound-style and pillar-style studies in this session; no benchmark or live-game optimization was performed.

## Define what must survive

Before making quality tiers, list the information the effect carries: the caster, preparation, release direction, affected area, peak and end. An effect is not successfully optimized if a low-quality version removes the warning but retains the damaging spectacle. Keep gameplay communication separate from decorative density. The selected character and move determine the essential cue; the same priorities should not be copied indiscriminately to every ability.

Create a low-cost baseline containing only the actor, one directional shape and a small impact cue. Capture the same deterministic rehearsal at the same camera and timing for each experiment. Then add ground accents, core glow, secondary arcs, fragments, residue and optional cinematic overlays one family at a time. Record both the appearance change and the measured rendering change. A family that consumes noticeable time but adds no distinct information is a candidate for removal or simplification.

## Measure the expensive view

The effect's largest screen coverage may be more important than its world size. A small translucent effect near the camera can cover much of the image. Include a close camera, the normal combat camera and a spectator angle. Test several concurrent instances rather than only one isolated burst. Preserve the actual target device and graphics settings in the result. A desktop screenshot at maximum settings is not a mobile performance result.

Track frame-time distribution, peak concurrent emitters, relevant object counts, cleanup completion and the interval around the maximum visual peak. Compare a baseline, the full effect and each reduced tier. Avoid claiming that a lower average alone solves visible hitching. Capture cold-start behavior separately when relevant, and keep loading costs distinct from sustained rendering costs. The exact profiler fields depend on the installed Studio version and must be inspected rather than invented in advance.

## Quality tiers by visual function

The highest tier may include secondary curls, small accents and fuller residue. A middle tier can reduce those details while retaining the main direction and release. The lowest supported tier should still show where the event starts, where it travels and when it ends. Keep timing aligned so players do not perceive a different windup simply because their graphics setting differs. If the cinematic has an optional full-screen flourish, test whether it can be replaced by a smaller focal accent without hiding the actor.

Do not repeatedly rewrite many emitter properties merely to maintain an identical appearance if a simpler authored sequence can express the event. Conversely, do not introduce a complicated pooling framework solely because the word optimization sounds impressive. Measure creation and cleanup before deciding whether pooling is warranted. A pool must reset visibility, attachments, lifetimes and event connections correctly; a stale effect is a correctness failure even if allocation drops.

## Acceptance and reporting

Run the same test with overlapping abilities, skipped cinematics, interrupted actors and a repeated start/stop cycle. Verify that the camera and approved UI recover, residual effects terminate and the following action remains readable. Keep the actor's animation timing independent of how many decorative particles survive the tier reduction. Tests must use current combat exceptions and movement rules, not historical blanket restrictions.

Report the device, resolution, graphics level, number of simultaneous effects, measured frame times and any visible quality loss. Label untested tiers as planned. Claude should attach a before/after evidence pair and explain which visual function each removed layer served. A claim of optimized nonmesh VFX is acceptable only after the actual result has been measured; representation alone is not a performance guarantee.

## Related production work

[155 Follow the Flamenco - dance staging and visual cause and effect](155%20Follow%20the%20Flamenco%20-%20dance%20staging%20and%20visual%20cause%20and%20effect.md) · [157 Claude direction brief - one intention per shot and one proof per claim](157%20Claude%20direction%20brief%20-%20one%20intention%20per%20shot%20and%20one%20proof%20per%20claim.md) · [150 Tower Fall - R6 impact holds and a readable lift](150%20Tower%20Fall%20-%20R6%20impact%20holds%20and%20a%20readable%20lift.md) · [151 Yippy effect families - spatial energy without hiding the action](151%20Yippy%20effect%20families%20-%20spatial%20energy%20without%20hiding%20the%20action.md)

[Session035 register](../Reference%20review%20register%20035.md) · [Current owner preferences](../../99%20Vault%20Administration/Rules/Owner%20preferences.md).
