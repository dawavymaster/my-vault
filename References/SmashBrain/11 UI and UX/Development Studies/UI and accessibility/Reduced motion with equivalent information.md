---
title: "Reduced motion with equivalent information"
tags: [development, product, ui-and-accessibility ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Reduced motion with equivalent information

Reducing motion should preserve the information an animation conveys. A selected card can remain visibly selected without bouncing; a reward can show its result without a long shake. Roblox exposes a reduced-motion preference for UI behavior, but a complete SMASH accommodation still requires deliberate design decisions for each motion category.

Inventory motions by purpose: orientation, feedback, celebration and decoration. Propose an alternative state transition for each while keeping approved Theme089/Inked Steel assets. Essential gameplay timing should remain consistent; suppressing a decorative UI sweep is different from changing a move's threat window or cinematic rules.

Failure cases include an animation callback being responsible for granting a reward, so skipping motion also skips the result, or a panel snapping onscreen without transferring focus. Another is removing the only visible indication that a card changed state. Reduced movement must not mean reduced comprehension.

Validate every alternative from initial state through interruption and completion. Compare the final ownership, selection, focus and available actions with the normal-motion path. Include repeated reward reveals and switching the preference while an animation is running. Ask reviewers whether they can identify what changed. Record remaining camera or VFX questions separately; this UI research does not claim to have implemented a complete motion-sensitivity mode for the game.

Research basis: [Roblox — Accessibility guidelines](https://create.roblox.com/docs/production/publishing/accessibility) — non-color cues and player accessibility preferences matter; [Figma — Create and use variants](https://help.figma.com/hc/en-us/articles/360056440594-Create-and-use-variants) — variants organize different component states. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Related: [UI and accessibility index](INDEX.md), [Notification priority during combat](Notification%20priority%20during%20combat.md), [Owned equipped and purchase states](Owned%20equipped%20and%20purchase%20states.md), [Handoff records for exact visual values](Handoff%20records%20for%20exact%20visual%20values.md)
