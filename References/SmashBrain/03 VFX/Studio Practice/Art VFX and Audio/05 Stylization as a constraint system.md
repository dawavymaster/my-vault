---
title: "Stylization as a constraint system"
date: 2026-10-24
type: production-study
created: 2026-10-24
tags: [smash, studio-practice, art-direction, modeling]
status: research-and-original-guidance
implementation_tested: false
---

# Stylization as a constraint system

## Evidence and inspected images

I rendered and inspected pages 23–25 of Studio Gobo's [GDC 2025 presentation](https://media.gdcvault.com/gdc2025/Slides/Francis_Chris_SticktoIt.pdf). The boards place Horizon imagery beside toy, crafted-pattern and brick references. They explicitly separate visual-language categories rather than presenting one undifferentiated realism target. These three static slides are evidence of the published boards, not evidence that I watched the talk or know its full production process. Local frames: [23](Sources/Gobo-23.png), [24](Sources/Gobo-24.png), [25](Sources/Gobo-25.png).

## Original SMASH interpretation

“Make it less AI” often means the work has inconsistent rules: realistic metal alongside plastic skin, arbitrary tiny detail beside crude main masses, or glowing accents unrelated to function. More texture is not the automatic remedy. Define the visual language as a small set of constraints that apply across model, material, effects and camera treatment.

A constraint must be observable. “Premium” cannot be checked. “Primary costume shapes remain clear in the gameplay camera, surface wear is restrained to contact-prone regions, and decorative glow does not erase material boundaries” can be checked. Constraints should permit variety without allowing every asset to become a different game.

## Create a style translation sheet

For each reference, identify its function. One may supply broad silhouette, another surface finish, another color relationship and another construction logic. Do not blend all of their details indiscriminately. Record what is binding, what is adapted for R6, and what is excluded because it conflicts with the game. This is a design decision, not evidence that a reference was inaccurate.

Build a simple four-column sheet: source characteristic, intended player impression, SMASH translation, and failure test. A heavy hammer's broad head may translate directly; microscopic metal pitting may simplify into quiet roughness variation; a flowing sleeve may become an appropriate rigid accessory silhouette. The fourth column prevents plausible prose from replacing visual review.

Construct a small representative sample before a full asset set. For a costume, select head, shoulder and glove. For an arena kit, select wall, corner and door. For an effect family, select anticipation, travel and contact cues. Put the sample beside approved work. Fix consistency while changes remain local, then expand the set using the approved relationships.

## Worked SMASH example

Consider a Batman accessory pass inspired by both comics and film. The comic may guide a strong cowl outline and cape silhouette; the film may guide believable material separation. A poor synthesis copies every armor seam and also exaggerates every comic fold. The result is noisy at gameplay distance and visually heavy around the neck.

A better proposal states that the cowl's broad planes, ear spacing and jaw opening carry identity, while secondary seams are restricted to close views. The cape's silhouette must preserve arm direction in the selected action pose. Physical cape and armor geometry remain separate from any smoke effect. The smoke uses the approved non-mesh system and must leave enough contrast to show the character.

Review that proposal in neutral light before adding a dramatic skyline. Then review the skyline shot separately. If the intended impression depends entirely on a heroic low camera, the underlying model may still need proportion work. If the neutral asset is correct but the cinematic looks weak, improve framing and staging rather than remodeling successful geometry.

## Failures and acceptance

Reject realism as a one-dimensional slider. Reject borrowing a recognizable shape while ignoring the reference's proportion relationships. Reject uncontrolled detail frequency: tiny seams everywhere beside oversized symbols and crude contact surfaces. Avoid forcing every character into the same material treatment simply for consistency; shared rendering rules can coexist with distinct identities.

Accept a style sheet when another artist or agent can apply it to a new asset and predict what will pass review. Verify that each rule has an example and a counterexample. Test the representative sample in at least two lighting contexts and its intended action pose. Preserve Theme089/Inked Steel and approved locomotion; this is not authorization for a visual overhaul.

## Claude prompt

“Translate the supplied references into observable style constraints. Identify which image governs silhouette, materials and detail scale. Build a representative sample, compare it with approved work, and revise inconsistent rules before multiplying assets. Show evidence for both faithful features and deliberate R6 adaptations.”

Related: [Silhouette review](02%20Silhouette%20and%20interior%20shape%20reviews.md), [Material classes](03%20Material%20proximity%20classes.md), [Shared attention](07%20Shared%20attention%20budget.md), [Index](INDEX.md).
