---
title: Reference-matching protocol for props
tags: [research, claude-campaign, track-o, reference, protocol, modeling, deliverable]
date: 2026-10-25
---
# Reference-matching protocol for props

## Purpose
A step-by-step protocol for matching a stylised prop, weapon or costume piece to its reference, specific to SMASH's blocky R6 style. It complements the general reference packet ([06 A reference-accuracy packet Claude can actually use](../../Studio%20Mastery/Modeling%20and%20Reference%20Accuracy/06%20A%20reference-accuracy%20packet%20Claude%20can%20actually%20use.md)), the toolkit's [reference workflow](../../../../Blender/SmashProductionToolkit/docs/REFERENCE-WORKFLOW.md) and the mandatory [Reference-first creation and visual acceptance](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md). Use those for evidence rules; use this for the concrete measuring steps.

## Mechanism
Accuracy fails for three reasons: the wrong version of the design, wrong proportions (usually depth, which a front view hides), and wrong scale against the body. Orthographic views remove perspective so proportions can be measured; ratios remove absolute size so a comic panel and a film still can be compared; an R6 proxy fixes body scale. Valve's guide adds a check most reference work forgets: evaluate in the game context and camera, not only against the reference.

## Application to Smash Universe
**Step 0. Rules and version.** Read owner preferences for the hero; choose the design version and write which source wins conflicts ([Choosing which version of a design to match](61%20Choosing%20which%20version%20of%20a%20design%20to%20match.md)).

**Step 1. Gather views.** Front, side, top and one 3/4 if available. Note which are true orthographic (turnarounds, model sheets, product shots) and which are perspective (panels, stills). Save images into `SmashBrain/91 Shared References/Reference Collections/` if new (owner rule) and record paths.

**Step 2. Measure ratios.** Pick a base dimension (usually the longest, such as total length). Measure 5 to 10 landmarks in pixels on each ortho view and convert to ratios. Fill a table:
| Landmark | Front px | Side px | Ratio to base | Source |
|---|---|---|---|---|
Use the same image for a ratio's numerator and denominator. Mark perspective-view ratios as low confidence.

**Step 3. Set scale.** Decide the base dimension in studs from [Prop scale on a blocky R6 body](21%20Prop%20scale%20on%20a%20blocky%20R6%20body.md) and existing shipped props; derive all other sizes from ratios.

**Step 4. Ortho boards.** Place front and side images as image empties aligned to the axes at the derived scale ([Orthographic reference boards in Blender](59%20Orthographic%20reference%20boards%20in%20Blender.md)).

**Step 5. Blockout and measure back.** Block out; then measure the model's ratios by script and compare with the table; tolerance about 5% on primary ratios, 10% on secondary ([Proportion ratio checks](60%20Proportion%20ratio%20checks.md)).

**Step 6. Camera-matched overlay.** Render through cameras matching the reference views; use the toolkit's mask overlap and landmark error. Never fix geometry by moving the camera.

**Step 7. Depth and hidden sides.** Check side and top views explicitly. Record invented areas as decisions.

**Step 8. Stylisation pass.** Deliberately exaggerate the identifying feature (bigger head on a hammer, thicker blade) where the game camera needs it; record each exaggeration with a reason. Accuracy is to the design's identity, not its real-world dimensions.

**Step 9. Context check.** Render on the R6 proxy in idle and attack poses, at the gameplay camera, in greyscale and colour, and next to the reference image. Then a Studio capture.

**Step 10. Receipt.** Write the observation table, decisions, exaggerations, and remaining differences into the asset's REPORT.md and hero note.

## Failure checklist
- [ ] No version chosen; a hybrid of two designs.
- [ ] Ratios mixed across different images.
- [ ] Only the front view matched.
- [ ] Camera moved to make a wrong shape fit.
- [ ] Exaggerations undocumented ("it just looked better").
- [ ] Never checked on the R6 body at the gameplay camera.

## Sources
- [vault] Studio Mastery 06 reference packet; SmashProductionToolkit REFERENCE-WORKFLOW.md; 14 Studio Production/Workflows/Reference-first creation and visual acceptance.md (index-level). Read 06 and the toolkit doc.
- [official] Valve, Dota 2 Character Art Guide (evaluate in context, game view priority), https://help.steampowered.com/en/faqs/view/0688-7692-4D5A-1935. Read.
- [official] Blender manual, Empties (image references), https://docs.blender.org/manual/en/latest/modeling/empties.html (bundled copy). Read.

## Evidence limits
The tolerances (5% and 10%) are proposals. The protocol has not yet been run end to end on a SMASH prop.

## Next exercise
Run steps 0 to 6 for the round shield using the owner's reference images, and save the ratio table in the shield's job folder.

Related: [Track O index](INDEX.md) · [Orthographic reference boards in Blender](59%20Orthographic%20reference%20boards%20in%20Blender.md) · [Proportion ratio checks](60%20Proportion%20ratio%20checks.md) · [Reference study protocol](../../../14%20Studio%20Production/Claude%20Research/Prompting%20Review%20Studio%20Production/31%20Reference%20study%20protocol.md)
