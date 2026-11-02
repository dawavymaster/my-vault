---
title: Water explosion distinguishes surface movement from bright impact
tags: [research, vfx, visual-study, water, contact]
date: 2026-10-16
---

# Water explosion distinguishes surface movement from bright impact

Source: [ThorpCooks — Genshin Water Explosion](https://www.youtube.com/watch?v=bB1aZ0YXYIU). [Existing vault video](../../../References/vfx-reference-hunt-20261014/videos/bB1aZ0YXYIU.mp4), [new sampled study](../References/Frames/bB1aZ0YXYIU/overview.jpg). This is reference analysis of a commercial showcase; no advertised asset pack was acquired.

## Evidence receipt

Sixteen requested times from 0 to 15 seconds were inspected. The video is reused from the existing vault and contributes no new downloaded bytes. No continuous or audio review occurred, and renderer composition remains unverified.

The opening compares a low circular blue form with a taller branching splash. Later samples place a small character near a bright ground-relative ring while a separate effect appears farther away. At 6–8 seconds fine droplets and residual marks become prominent; 10 seconds shows a bright star-like accent at the distant location. At 11–12, several pale isolated motifs are displayed in a row. Some late samples include sales text. The sampled views support distinctions between broad surface spread, upward splash and brief bright emphasis, not a proof of physical fluid simulation.

## Original water design proposal

Define water through coordinated shape and motion rather than only blue color. The low layer should suggest a surface footprint. The rising layer should suggest momentum leaving that footprint. Fine droplets should inherit a plausible direction and lose visual importance during the aftermath. A compact high-value accent can punctuate contact, but it should not remain the dominant shape throughout the water's life. This hierarchy differs from fire, where rising tongues and buoyant residue may dominate.

Use the [water/frost recipe](../Design%20Recipes/01%20Water%20momentum%20and%20frost%20deposition.md) to propose an original layered effect. A surface graphic or shallow oriented particle can describe the contact plane, an authored flipbook can suggest a changing splash contour, and smaller particles can carry droplets away from the center. These are candidate representations, not statements that the source uses them. A convincing future result must survive the camera angles required by the game.

A water footprint should follow the actual surface contract. On a sloped support, a horizontal ring floating in world space can look detached. On stairs, a single planar graphic can cut through risers. The [contact-frame study](../Engine%20and%20Lifecycle/02%20Surface%20effects%20need%20contact%20frames%20and%20missing-hit%20policies.md) should determine when a prepared plane is sufficient and when the effect needs a simpler fallback. No collision or status effect is implied by an artistic puddle unless gameplay explicitly supplies it.

## Pair the visual phases with gameplay meaning

Decide whether the low ring is a warning, an active contact effect or decorative residue. Do not use the same high-contrast ring for all three without a readable change. Players need to distinguish a dangerous area from a harmless afterimage. The [quality-tier contract](../../Engine%20and%20Lifecycle/06%20Measure%20non-mesh%20cost%20without%20erasing%20the%20attack.md) helps retain that distinction on reduced settings.

For a projectile contact, keep travel and impact separate. A projectile wake belongs to its path; the splash belongs to a confirmed contact point. If the projectile disappears before contact, the system should not create an impressive explosion at a guessed location. Use the [projectile-wake recipe](../Design%20Recipes/03%20Projectile%20wakes%20and%20air-pressure%20intervals.md) and the earlier [directed-beam recipe](../../Design%20Recipes/03%20A%20directed%20beam%20with%20source%20travel%20and%20contact.md) for the shared source/travel/contact distinction.

## Comparison captures that matter

Review the same effect on pale concrete, dark stone and a visually busy material. Blue-on-blue presentation can be attractive but may disguise weak edges or missing transparency. Keep the camera and scene lighting constant across the alternatives. Inspect the target from inside the splash as well as from outside it. If an interior view becomes an opaque wall of sprites, reducing every layer equally may erase useful contact while leaving the obstruction; isolate the offending layer first.

Compare the final effect with the star-like accent disabled. The water should still read as water, while the impact should become less emphatic. If water identity disappears without the flash, the contour and motion design need work. Compare with tiny droplets disabled next. Their removal should simplify the aftermath, not destroy the footprint. These comparisons provide actionable feedback instead of a vague request for more detail.

## Claude assignment

Build a reference receipt from the observed samples and propose a new water contact effect for a specific authorized action. Supply layer ownership, surface orientation, birth distribution, peak timing and cleanup rules. Use the [particle birth/carrier contract](../../Engine%20and%20Lifecycle/01%20Specify%20particle%20birth%20and%20carrier%20motion%20separately.md) to prevent old droplets from following the character unintentionally. Capture reduced-tier and cancellation outcomes. Preserve G-only control denial and do not create unrequested slowing, pushing or knockdown from the visual theme.

Related: [Expansion index](../INDEX.md) · [Visual index](INDEX.md) · [Particle-shape study](../../Visual%20Studies/05%20Particle%20shape%20tests%20as%20controlled%20comparisons.md)
