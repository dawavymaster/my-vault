---
title: "Layer-isolated comparisons reveal what a timing revision changed"
date: 2026-10-16
tags: [vfx, directional, contact, offline-experiment]
status: offline-tested-runtime-untested
---

# Layer-isolated comparisons reveal what a timing revision changed

A convincing comparison needs more than two filenames marked before and after. If an AI author changes the contact time while also brightening sparks, moving the panel or shortening the cyan trail, an apparent improvement cannot be assigned to one cause. This experiment therefore treats the declared parameter difference as something to verify. The aligned and delayed specifications are compared by key. Only contactAccentOnset differs. The shared sample-time list is also identical. This is the first boundary check; it is useful but would not catch an accidental hidden dependency inside the renderer.

The second check renders layers independently. The renderer accepts primary, accent or aftermath as a layer selection, as well as the complete composite. At the six diagnostic timestamps, the primary RGBA arrays match exactly between variants, and the aftermath arrays also match exactly. The accent envelope is separately compared after compensating for the 0.150-second shift. Its values agree within the declared numerical tolerance. Together these observations establish that the executed code moved the intended cue without silently retiming the incoming streak or the orange fragments.

This does not mean that the complete images have identical alpha. They should not: a contact mark visible in one version and absent in the other changes the composite coverage. The useful invariant is the identity of unaffected layers. Confusing full-image equality with experimental control would reject the very revision being tested. Conversely, checking only the color channels could miss a changed fade. The stored evidence names which arrays are expected to match and which temporal relationship is deliberately different, so the test result can be interpreted rather than merely counted.

Stable fragment identities supply another control. Nine named fragments receive their variation through a digest of seed, identity and parameter channel. An insertion test adds an unrelated identity and reverses the list, then confirms that existing named trajectories remain unchanged. A changed seed produces different aftermath pixels. A fresh Python process reconstructs all thirty-two exported frames and matches their decoded RGBA values without rewriting the original files. These checks establish same-machine reproducibility for this small renderer. They do not promise identical floating-point output on every platform or deterministic behavior from Roblox's native particle system.

The practical AI workflow is to require a change report alongside the preview. It should identify the permitted parameter, list observed differences, compare unaffected layers and preserve both versions. If the model cannot expose a layer independently, that limitation should be recorded before making a single-variable claim. In this experiment the geometry and rendering rules remain editable in one short script, so the controls are inspectable. That is useful authoring evidence, but it still does not certify the eventual runtime. A correct offline comparison can coexist with weak artistic choices, and the icon-like shape and low light-background contrast remain visible despite every invariant passing.

Evidence: [Executed invariants](Artifacts/validation.json) · [Fresh-process evidence](Artifacts/independent-audit.json) · [Renderer layer switch](Artifacts/directional_lab.py)

Related: [A 150 millisecond accent delay can split one action into two events](A%20150%20millisecond%20accent%20delay%20can%20split%20one%20action%20into%20two%20events.md) · [Aftermath uses a separate clock from the main streak](Aftermath%20uses%20a%20separate%20clock%20from%20the%20main%20streak.md) · [Existing production context](../Non-mesh%20VFX%20lab/Sparks%20follow%20birth%20and%20age%20instead%20of%20frame%20counters.md)
