---
title: "Captain America — shield ownership and grounded initiative"
tags: [character-combat, captain-america, r6, shield, research]
date: 2026-10-17
status: primary-text-and-sampled-visual-research
implementation: false
---

# Captain America — shield ownership and grounded initiative

Related: [Profiles](INDEX.md) · [Hero record](../../SMASH%20Roster/Captain%20America.md) · [Earlier dossier](../../Quality%20Expansion/Characters/Captain%20America.md) · [Contact and support laboratory](../../../02%20R6%20Animation/Development%20Encyclopedia/Combat%20Animation%20Studies/Production%20Lab/01%20Build%20an%20R6%20punch%20from%20support%20through%20recovery.md) · [Wonder Woman's weapon transitions](Wonder%20Woman%20-%20defensive%20purpose%20and%20weapon%20transitions.md)

## Steve Rogers and adaptation boundaries

Specify Steve Rogers; the mantle also belongs to other characters. Marvel's indexed publisher reading guide identifies Steve as a World War II super-soldier and Avengers leader. The full page was inaccessible in this pass, so this is bounded publisher-excerpt evidence. The comics source does not authenticate every stunt performed by a film actor or every defensive property assigned by a licensed game. [Marvel's Captain Americas guide](https://www.marvel.com/comics/guides/2376/captain-americas-of-the-multiverse).

The visual sample comes from Marvel Entertainment's **Marvel Rivals launch-date trailer**, published in August 2024. Its shield-forward superhero presentation is useful, but trailer effects cannot establish current hitboxes or invulnerability. The readable official Rivals hero page describes a shield-based Vanguard. A separate March 2026 developer explanation describes that game's attack-chain mechanics, demonstrating why old footage and later rules must remain distinct. No Rivals damage, cooldown or combo length is adopted here. [Official hero page](https://www.marvelrivals.com/20241123/41360_1195652.html) · [Dated combat-mechanic explanation](https://www.marvelrivals.com/balancepost/20260319/41667_1292065.html).

## What was inspected

Sixteen overview samples and twelve targeted samples were inspected, with two repeated timestamps between the sheets. In the [targeted sheet](Media/Frames/a49DJ2bj9Gs/targeted.jpg), 64 seconds is a graphic character introduction rather than ordinary gameplay. At 66 seconds the circular shield sits ahead of the body in a purple-lit space; 68–69 show a forward-facing approach toward distant figures. At 71–72 the shield and blue accents occupy a broad horizontal region; 73 shows a substantially airborne body. These are distinct visual states, not proof of uninterrupted physics or an exact catch frame. [Official trailer](https://www.youtube.com/watch?v=a49DJ2bj9Gs).

The current SMASH record reports shield clipping and some remaining body/contact issues after a v269 repair. Those reports identify future review priorities. This research neither inspected live Studio nor confirmed that the numbers still describe the current export.

## Original guard and punch design

Let the shield set the proposed action's direction. The audience should know what it covers, what Steve can see around it and where the other hand is available. A shield parked flat against the torso in every pose makes defense look passive and encourages intersections when the arm turns. Design three useful states: guarded carriage, deliberate presentation toward a threat, and a clear release/catch arrangement. Their transitions should be readable even with the star texture hidden.

For unarmed punches, preserve the difference between the shield arm and the striking arm. The torso can rotate into a short direct strike while the shield remains a counterbalancing mass. R6 has no elbow to compress into a close boxing pose, so test the whole arm block against shield radius before choosing the contact point. If the disc blocks the only available route, change the stance or action; do not push the fist through the rim and mask it with sparks.

A shield-led strike also needs a physical chain of ownership. The grip remains attached through the carrying arm, while the torso and planned support change explain the disc's travel. A shield that moves independently in front of an otherwise stationary arm looks like an invisible motorized object. In an offline diagnostic, display the grip point and the shield's center alongside the root. The relationship should be stable when attached and explicitly change when released.

## Kicks, locomotion and the returning object

Use kicks as punctuation, not proof that every grounded fighter must spin. A proposed forward kick follows a small transfer onto the support leg, whole-body preparation, extension and controlled replant. The shield can balance the open body shape, but its edge must clear the kicking leg. A turning kick needs the owner's torso/root participation and support pivot. R6 has no knee or ankle; make the chamber read through hip pitch and intentional torso overlap under the [owner standard](../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md).

For a running shield approach, mark the steps rather than translating a permanently braced pose. During a brief deliberate slide, label it as a slide with an entry and exit, not a planted foot. A leap needs an actual departure and an absorbing return to ground. These are offline authoring requirements and do not authorize changes to the approved movement system.

Throwing is the main identity test. Plan release, outbound travel, any visible contact, return and recapture as separate ownership phases. The shield cannot simultaneously remain strapped to the arm and exist as a projectile unless an explicitly chosen adaptation supports duplicate equipment. A return arc should approach a receiving pose instead of snapping onto whatever limb orientation exists at the last frame. The torso can yield slightly into the catch, followed by a renewed guard. That makes the shield feel handled rather than spawned.

Miss recovery deserves equal attention. If no target is struck, the return still needs a coherent route and the actor still needs to re-enter a usable pose. Avoid making success the only animation branch that finishes cleanly. A canceled or interrupted authored demonstration must clear any temporary projectile representation without deleting the persistent equipped prop.

## Proposed moveset identity matrix

| Existing role | Original visual identity | Guardrail |
|---|---|---|
| M1 pressure | Grounded body turns with alternating fist and shield-side silhouettes | No forced victim turn, flinch lock or displacement |
| X Ricochet Shield | Deliberate release, readable route, receiving pose | Verify attachment ownership; invent no extra ricochets or damage |
| C Freedom Rush | Shield leads while feet execute actual steps | Enemy remains free outside G |
| V Vibranium Counter | Defensive shape followed by Steve's own counter motion | Historical launch text conflicts with G-only denial; do not adopt it |
| G Liberty Breaker | Strong vertical shield commitment and explicit landing | Paired target motion only under the approved G contract |

The proposed contrast with Wonder Woman is deliberate: Steve's choreography repeatedly returns to a single carried object and tactical forward initiative. Diana's profile changes among shield, bracelets and lasso. Batman instead changes gadget purpose, while Wolverine's weapon groups remain attached to both arms. This identity difference should survive grayscale and effects-off review.

## Effects, rejection criteria and Claude prompt

The shield is a solid prop. Its travel accent, contact spark, pressure line and temporary energy flourish follow the latest spatial non-mesh rule. Keep a narrow accent that preserves the disc's edge. A large blue ring must not suggest omnidirectional protection when the actual approved action only protects a direction. Never copy an old trailer's effect saturation as a substitute for the project's established material language.

Reject any candidate with shield/body intersections at the central action, an unreadable throwing hand, duplicated shields, a catch without recovery, or kicks that only raise a rigid leg. Review short and tall target proxies for reach without secretly moving them into place. Inspect the fully exported candidate at normal speed before calling it fluid. This note supplies design checks, not a performance certification.

**Claude production prompt:** Use the current Steve Rogers record and this evidence packet. Inspect the official Rivals samples while keeping their version and date explicit. Create an offline R6 shield exercise with guarded carriage, a torso-led punch, a whole-body kick and one release/return/catch phrase. Provide a support ledger and a shield ownership state diagram. Keep the existing locomotion, UI, bindings and balance intact. No non-G launch, forced rotation, drag or input denial is allowed, even if an old hero table describes one. Use non-mesh motion accents around a solid shield. Validate effects-off silhouette, grip continuity, leg/shield clearance and miss/cancel recovery. Return observed defects and actual review modes; do not call a still sequence smooth.

[Local trailer](Media/a49DJ2bj9Gs.mp4) · [Evidence record](Records/evidence.json). No continuous viewing, audio review or implementation was performed.
