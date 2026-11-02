---
title: "Screen occupancy and combat readability"
tags: [knowledge, concept, vfx]
date: 2026-10-15
status: production-synthesis
implementation: false
---

# Screen occupancy and combat readability

Related: [VFX and readable spectacle](../Topics/VFX%20and%20readable%20spectacle.md) · [Knowledge home](../INDEX.md)

## How much spectacle can fit before opponents disappear?

Screen occupancy is the portion of the player's view covered by an effect at a particular moment. A modest world-space burst can occupy most of a close camera, while a large distant effect may leave combat readable. Judge occupancy at the actual gameplay distance and at the release peak, not only through an attractive distant preview.

Protect the information that lets the player act: opponent position, attack direction, dangerous area and escape route. Brightness, opacity and duration all affect how much an effect conceals. Large dark smoke can hide more than a sparse bright arc. Multiple transparent layers may also create a rendering cost even when individual particles look light.

Build overlap deliberately into the comparison. Two individually clear attacks can combine into a wall of color. Compare bright and dark arenas, a wall behind the target, and the nearest permitted camera. Lower-detail presentation should preserve essential boundaries while reducing decorative motes and fine sparks; the apparent gameplay radius must remain consistent.

**Review experiment:** freeze comparable peaks for a spatial comparison, then watch normal-speed playback for recovery of visibility. Annotate which body landmarks and exits remain visible. If counting coverage, state the image size and method rather than inventing a percentage by eye. Runtime cost and visual readability require separate measurements; neither can be certified by a beautiful still.

## Read together

- [Effect phases and primary shapes](Effect%20phases%20and%20primary%20shapes.md)
- [Performance budgets from repeatable scenes](Performance%20budgets%20from%20repeatable%20scenes.md)
- [Arena landmarks routes and visual noise](Arena%20landmarks%20routes%20and%20visual%20noise.md)
- [Interface state before motion polish](Interface%20state%20before%20motion%20polish.md)

## Basis and scope

Original production synthesis of existing vault research; no new footage viewing or runtime testing is claimed in this note. Use the linked study for its exact evidence scope.

- [VE10 Arena runtime budgets collision destruction and VFX readability](../../../90%20Research%20Archive/Campaigns/Deep%20Archive/Studies/VE10%20Arena%20runtime%20budgets%20collision%20destruction%20and%20VFX%20readability.md)
- [Showcase contrast and combat readability](../../../90%20Research%20Archive/Campaigns/Intensive%20Research%202026-10-15/Studies/Showcase%20contrast%20and%20combat%20readability.md)

<!-- knowledge:reference-evidence -->
## Reference connections

Existing reference studies addressing this specific question. Read each card for its source and review scope.

- [R005 Bad Business — spatial variety and restrained first-person effects](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R005%20Bad%20Business%20%20spatial%20variety%20and%20restrained%20first-person%20effects.md)
- [R008 Tower Defense X — ensemble silhouettes and battlefield hierarchy](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R008%20Tower%20Defense%20X%20ensemble%20silhouettes%20and%20battlefield%20hierarchy.md)
- [R016 Dungeon Quest Yokai Peak — combat scale and equipment readability](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R016%20Dungeon%20Quest%20Yokai%20Peak%20%20combat%20scale%20and%20equipment%20readability.md)
- [R027 Sukuna showcase and graphic staging](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R027%20Sukuna%20showcase%20and%20graphic%20staging.md)
- [R051 Smoke with internal structure](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R051%20Smoke%20with%20internal%20structure.md)
- [R054 Explosion timing and scale](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R054%20Explosion%20timing%20and%20scale.md)
- [R059 Purple thunder composition](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R059%20Purple%20thunder%20composition.md)
- [R061 Black and red orbital slashes](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R061%20Black%20and%20red%20orbital%20slashes.md)
- [R064 Enuma Elish spectacle and scale](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R064%20Enuma%20Elish%20spectacle%20and%20scale.md)
- [R066 Black hole portal layering](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R066%20Black%20hole%20portal%20layering.md)
- [R070 Galaxy burst bounded complexity](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R070%20Galaxy%20burst%20bounded%20complexity.md)
- [R071 Transformation aura and character framing](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R071%20Transformation%20aura%20and%20character%20framing.md)

Comparative production analysis:

- [Smoke mass versus smoke breakup](../Comparisons/Smoke%20mass%20versus%20smoke%20breakup.md) — When should a cloud feel solid and when should it become perforated?
- [Portal openings versus decorative rings](../Comparisons/Portal%20openings%20versus%20decorative%20rings.md) — Which cues make a dark center read as an opening rather than a painted disk?
- [Scale changes with a readable character anchor](../Comparisons/Scale%20changes%20with%20a%20readable%20character%20anchor.md) — What keeps an enormous spectacle connected to the character and action?
<!-- /knowledge:reference-evidence -->
