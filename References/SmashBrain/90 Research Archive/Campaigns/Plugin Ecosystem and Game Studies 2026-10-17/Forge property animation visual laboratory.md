---
title: "Forge property animation visual laboratory"
tags: [research, eclipse, vfx-forge, animation]
date: 2026-10-17
status: source-and-sampled-review
implementation: false
---

# Forge property animation visual laboratory

Related: [Research collection](INDEX.md) · [Plugin training](../../../13%20Tools%20and%20Plugins/Plugin%20Training/INDEX.md)

## Creator source and review scope

Four short embedded demonstrations from zilibobi's [Forge announcement](https://devforum.roblox.com/t/plugin-vfx-forge-an-advanced-custom-vfx-system/3867553) were downloaded and inspected at six timestamps each. The original post groups them under property tweening, including PointLight, NumberSequence and ColorSequence examples. This is 24 sampled frames, not a tested Forge project.

![Point-light samples](Media/forge-demo-2-sheet.jpg)
![Curve samples](Media/forge-demo-3-sheet.jpg)
![Sequence samples](Media/forge-demo-4-sheet.jpg)
![Color samples](Media/forge-demo-5-sheet.jpg)

## Observed distinctions

The first demonstration shows a bright pool on a checker floor, a later purple pool and intervening darker frames. The wire outline and selected light context make this a property-animation example rather than a finished combat effect. The second shows a rising graph with a pink band at some times and a single white curve at others. The third alternates a smooth rising curve with a two-peaked sequence representation; the separate lower property window remains visible. The fourth shows two color-gradient editors and a rendered gradient strip changing its color distribution across the sampled times. These views show that curves and sequences can be authoring objects in their own right. They do not prove how an installed SMASH runtime reproduces the demonstration.

## Original non-mesh application

Treat the effect's outer timeline and the particle's own lifetime as separate dimensions. A source can change its emitted color over the duration of a charge, while each emitted particle can also change color during its lifetime. Confusing the two produces effects that seem to respond late or produce a muddy mixture of phases. Record which property belongs to the source, which belongs to each particle, and which is evaluated by Forge's runtime.

For an energy charge, keep the main silhouette simple: a compact origin, a controlled increase in brightness and a narrow directional release. Animate a few properties deliberately instead of ramping size, count, speed, saturation and light range together. The latter can look like uncontrolled growth even when every curve is mathematically smooth.

A useful proposed exercise is a three-stage pulse: gather, release and residue. Use a ParticleEmitter for a compact core and a Beam for a direction cue. Evaluate the core alone first. Add a small local light only if it helps the surface relationship; the light must not become the only readable indicator at low graphics quality. Then add secondary particles with a lower visual priority and a shorter area of overlap around the actors.

The two-peaked curve display suggests a useful authoring experiment, not a preset to copy: compare one clean peak with two separated pulses using the same total visual budget. Ask whether players interpret the second pulse as a second hit. If the gameplay has one hit, misleading pulse structure is a defect even if the effect looks impressive.

Related: [Non-mesh spatial design](Non-mesh%20depth%20and%20readability%20lab.md) · [Runtime troubleshooting](Forge%20community%20integration%20troubleshooting.md).
