---
title: "Thermal decline and device baselines"
tags: [development, performance]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Thermal decline and device baselines

Related: [Discipline index](INDEX.md) · [Memory plateaus after repeated sessions](Memory%20plateaus%20after%20repeated%20sessions.md) · [Graceful visual quality tiers](Graceful%20visual%20quality%20tiers.md) · [Performance budgets from repeatable scenes](../../../14%20Studio%20Production/Knowledge/Concepts/Performance%20budgets%20from%20repeatable%20scenes.md)

A phone that performs well for one minute may slow during a longer session. Define a baseline device from the intended audience and measure a representative play loop over time. Keep graphics settings, charging state and environment noted, since changing conditions can make two recordings incomparable.

Roblox's hardware guidance discusses sustained mobile performance and the limits of emulation. [Test on hardware](https://create.roblox.com/docs/performance-optimization/test-on-hardware) The proposed SMASH test includes repeated fights, menu use and arena transitions, rather than an idle scene with an FPS counter. Record early and late frame behavior, memory and any player-visible input delay. A simulator screenshot cannot replace this evidence.

If quality degrades, distinguish accumulating game resources from device thermal behavior by comparing repeat cycles and settled memory trends. Avoid declaring the device unsupported after one uncontrolled run. Evaluate a presentation fallback that reduces optional cost while preserving threat shapes, character identity and readable UI. Test whether changing quality itself creates a distracting transition or a momentary stall. Report the exact tested device and conditions, plus gaps for untested hardware. A broad claim such as “optimized for mobile” should not be used until the selected device matrix demonstrates sustained usable behavior, not merely successful launch.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*
