---
title: "Judge bake error in both scene space and the shot camera"
tags: [research, cinematography, animation, ai, verification]
date: 2026-10-16
---

# Judge bake error in both scene space and the shot camera

A distance error needs a viewing context. This lab records endpoints in scene units and also projects those endpoints through the saved camera into a 640 by 360 image. The projection answers how far apart the two geometric points land on that image plane. It does not measure a viewer's ability to notice the defect, and it does not compare rendered pixel colors. Occlusion, lighting, silhouette and shading still affect what can be seen.

The compatible planted bake's maximum projected displacement is approximately 0.582 pixel at one-frame spacing and 0.0524 pixel at eighth-frame spacing across the tested schedule. The raw eighth-frame conversion reaches about 40.67 pixels somewhere in that same set of probes. The largest world-space error and largest projected error can occur at different endpoints or times, so the report retains both rather than pretending they identify one universal worst frame.

The two baseline-time contact sheets compare one-frame, eighth-frame and directly evaluated rods at frame 21.5625. At native size the differences are subtle; the body posture, orange target and floor grid read almost identically. A separate sheet at frame 21.3125 reveals the raw angular failure clearly. These two comparisons serve different purposes. The first illustrates why a small numeric improvement can be hard to see in a shot; the second demonstrates a visible structural defect.

For a production camera, begin with the actual delivery framing. A hand that occupies only a few pixels may tolerate a different residual from a close shot of a fingertip touching a button. Establish the interaction's geometric requirements separately from its visibility. A small projected error may still break a contact contract, and a larger world error hidden behind the torso can remain unacceptable for another camera. A screen-space measurement must not become permission to conceal a broken pose.

Keep projection and rendering controls stable during the comparison. Changing the lens, resolution or crop while changing the bake makes the improvement ambiguous. If a magnified diagnostic is useful, label its scale and retain the original view. The saved images here are native 640 by 360 renders arranged in contact sheets; they are not enhanced reference footage, and no upscaling is counted as added evidence. The camera and source trajectories remain identical within each measured comparison.

An assistant can use the two error domains to propose a focused next step. If the geometric error fails the contact requirement, repair the representation or constraint first. If geometry passes but a silhouette still flickers, inspect surface deformation, shading normals, temporal rendering or the surrounding animation. None of those additional causes were tested here. Listing them as possible investigations is different from diagnosing them in the current scene.

For SMASH Universe, retain this as an offline cinematic acceptance tool. It supplies no new hitbox, movement lock or camera takeover rule. The measured bounds are in unmapped scene units, not Roblox studs. No device performance, network interpolation or runtime camera behavior has been measured. That separation keeps a useful precision study from being mistaken for a complete game-animation approval.

## Evidence and scope

[Lab evidence](Artifacts/README.md) · [Measurements](Artifacts/experiment.json) · [Compatible comparison](Artifacts/compatible-euler/experiment.json) · [Independent probes](Artifacts/verification.json) · [Targeted verification](Artifacts/targeted-verification.json)

## Connections

[Compose the impact in screen space before adding shock](../../../01%20Cutscenes/Cinematic%20Atlas/Cutscene%20direction/Compose%20the%20impact%20in%20screen%20space%20before%20adding%20shock.md) · [Contact witnesses belong on surfaces rather than object centers](../Support%20and%20contact%20lab/Contact%20witnesses%20belong%20on%20surfaces%20rather%20than%20object%20centers.md) · [Dense motion index](INDEX.md)
