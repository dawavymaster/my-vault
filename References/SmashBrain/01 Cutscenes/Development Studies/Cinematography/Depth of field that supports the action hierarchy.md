---
title: "Depth of field that supports the action hierarchy"
tags: [development, art, cinematography]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Depth of field that supports the action hierarchy

Roblox depth-of-field effects blur out-of-focus regions and may be placed under the camera. [Official post-processing guide](https://create.roblox.com/docs/environment/post-processing-effects).

For SMASH, depth blur should direct attention to a readable subject rather than rescue weak staging. Identify the intended focus subject for each beat: eyes during intent, hands during power construction, or the contact region during impact. A large hero and a nearby receiver can occupy different depths, so focusing on one face may unintentionally obscure the actual exchange.

Begin with a sharp image. Make the important silhouette readable through framing, value separation and depth placement, then add restrained blur if it improves the shot. Keep the focus transition motivated by a new point of attention. A continuously hunting focus can look like a technical problem rather than a deliberate cinematic choice.

The failure case is a close-up with a sharp shoulder accessory and a blurred face, or a contact moment where both the fist and receiver are outside the useful focus range. Another is a blur layer persisting into gameplay after the cinematic ends. For future validation, compare the sharp baseline and intended effect at several supported viewport sizes and graphics settings. Inspect the full depth range of the moving subject, not only the opening pose. Review whether the shot still communicates when the effect is unavailable. Store focus cues with the shot timing sheet and include restoration in the camera ownership cleanup contract.

Related: [Discipline index](INDEX.md) · [Eyeline targets and headroom during moving close-ups](Eyeline%20targets%20and%20headroom%20during%20moving%20close-ups.md) · [Shot timing driven by information rather than duration](Shot%20timing%20driven%20by%20information%20rather%20than%20duration.md) · [Local post-processing without leaking into gameplay](Local%20post-processing%20without%20leaking%20into%20gameplay.md)

## Sources and evidence scope

- [Roblox - Post-processing effects](https://create.roblox.com/docs/environment/post-processing-effects)
