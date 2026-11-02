---
title: "Analytic pulse construction with straight alpha"
date: 2026-10-16
tags: [vfx, non-mesh, offline-experiment, evidence]
status: offline-tested-runtime-untested
---

# Analytic pulse construction with straight alpha

The first result of this experiment is a reproducible texture sequence, not an imported game effect. A short Python renderer constructs a circular pressure rim, a weaker inner echo, a soft halo and fourteen radial sparks directly in a 240 by 240 pixel field. No mesh, downloaded texture or generative image is involved. This makes the shape inspectable: changing a radius has a precise meaning, and any pixel can be regenerated from the same specification. The visible result is clean and orderly. That order also limits its expressive value; the perfect circular symmetry currently suggests a scanner or interface pulse more strongly than a violent physical impact.

The main radius grows from eight toward eighty-six authored pixels using a quadratic ease-out. Its nominal half-width is 1.25 pixels. A smooth coverage ramp surrounds the rim, while a Gaussian halo with width 5.5 pixels supplies a separate low-opacity layer. A second ring at 84 percent of the main radius creates the inner echo. These are original construction decisions, not measurements from a reference. Their separation gives the small image a recognizable contour, but neither the halo nor the echo represents simulated light scattering. Calling the result physically realistic would exceed what the renderer does.

Layer composition is explicit. Colors are converted from the specified sRGB values into linear RGB, accumulated internally with premultiplied source-over arithmetic, then divided by accumulated alpha before PNG encoding. The exported file therefore contains straight RGBA. The current [PNG specification](https://www.w3.org/TR/png-3/) defines unassociated color storage and linear alpha. That storage rule is distinct from the renderer's internal arithmetic. Mixing those two conventions would make later compositing harder to diagnose, especially around the faint halo. The source script records both rather than relying on the file extension to explain the pipeline.

The dark and light diagnostic sheet uses normal source-over compositing in linear light. It does not emulate Roblox's rendering path, exposure, post-processing or LightEmission behavior. On the dark field the broad green halo is prominent; on the light field it nearly disappears, leaving a pale rim and weak sparks. This observation is useful because it exposes a background dependency before any upload. It is not evidence that a particular emitter setting will solve that dependency. The controlled color experiment keeps those uncertainties separate.

Several checks constrain the artifact. Every exported border has zero alpha, every active frame contains partial coverage, and pixels whose quantized alpha is zero have zero stored RGB. Fresh-process reconstruction matches all thirty-two decoded frames across both color variants on this machine. These checks establish a bounded, repeatable authored sequence. They do not establish that the texture filters cleanly at every mip level, that its screen size is appropriate in combat, or that the ring communicates a character-specific attack. The next design decision should address those observed limits with another isolated variable, rather than enlarging the image and assuming that more pixels create better VFX.

Evidence: [Renderer](Artifacts/pulse_lab.py) · [First diagnostic](Artifacts/dark-light-contact-v1.png)

Related: [Sparks follow birth and age instead of frame counters](Sparks%20follow%20birth%20and%20age%20instead%20of%20frame%20counters.md) · [Changing only ring color reveals a background tradeoff](Changing%20only%20ring%20color%20reveals%20a%20background%20tradeoff.md) · [Existing production context](../VFX%20and%20AI/Texture%20pass%20baking%20without%20accidental%20lighting.md)
