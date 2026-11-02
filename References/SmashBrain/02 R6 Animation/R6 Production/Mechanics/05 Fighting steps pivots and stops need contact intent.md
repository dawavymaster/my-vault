---
title: "Fighting steps pivots and stops need contact intent"
date: 2026-10-17
tags: [animation, r6, footwork, combat, choreography, claude]
status: researched-guidance
implementation: false
---

# Fighting steps pivots and stops need contact intent

## Design the lower body as an action

Bad combat footwork often comes from treating legs as decorative followers of a punch. Start with the purpose of the movement: close range, change angle, brace, escape, recover balance, or launch. Choose the support change that makes that purpose visible. A character who covers distance without a visible reason reads as sliding even when the upper-body animation is attractive.

Classic R6's rigid legs cannot reproduce detailed ankle roll or knee compression. Translate the action through whole-leg placement, hip/torso motion, allowed root travel, and timing. Verify the actual rig before applying any technique. [Roblox Humanoid R6 definition](https://create.roblox.com/docs/reference/engine/classes/Humanoid/HipHeight). The examples below are original choreography proposals, not observations from newly watched footage or validated live moves.

## Four useful movement patterns

**Step and strike:** Let one leg become the clear support while the other advances. Establish the new contact before asking it to appear responsible for a forceful strike. The torso can continue arriving after touchdown, giving the action a sense of mass. If the strike intentionally occurs while airborne or before the step lands, show that decision clearly instead of accidentally blending both interpretations. The rear leg should release when the travel exceeds its plausible reach.

**Angle change:** A sidestep should create a readable change in the line between attacker and target. Use the new foot placement to lead that change, followed by torso orientation and the next strike. Avoid crossing the blocky legs unless the crossing has a specific choreographic reason and the recovery is readable. From a front camera, even physically separated feet can overlap into one confusing shape; check a three-quarter view and the gameplay camera.

**Pivot:** Identify a contact region and rotate the body around it only as far as the stance permits. The other leg may swing or step to reestablish support. A rigid R6 leg's entire bottom face cannot remain flat and stationary while its orientation changes arbitrarily. Declare whether the stylization uses a corner pivot or a deliberate slide. Do not lock both feet while rotating the root through a large turn and then call the resulting scrape grounded motion.

**Stop and recover:** Separate the visible deceleration from the final ready pose. A final placement can catch the body while the torso continues slightly, then returns into guard. The amount depends on incoming speed and the character's identity. Do not insert a slow generic settle after every fast beat. A quick fighter can recover sharply while still showing which contact arrests the travel. A massive character may need a broader support change, not merely a longer version of the same tiny foot shuffle.

## Chaining without resetting the body

After each attack, write the resulting stance, lead side, torso direction, and support state. The next attack begins from that state. A combo that resets to the identical preparation pose between blows produces visible snapping or repetitive dancing. Conversely, constant unmotivated alternating steps make the fighter look unstable. Choose which strikes share a base and which justify a new step.

An anime barrage does not need a full step for every represented contact. Establish a stable base for the burst, give the torso a coherent dominant action, and choose a few visible accents. Effects and pose echoes can communicate the imagined repetition without vibrating every limb. The lower body should explain how the burst begins and ends. Evaluate the clean body pass to ensure that removing streaks does not reveal random oscillation.

Airborne actions require a separate contract: launch direction, flight path, body orientation, intended landing, and recovery. Do not reuse a grounded foot-lock controller while airborne. Likewise, do not use a cinematic animation as authority to drag or anchor an opponent. SMASH's G-only control-denial rule still applies; purely visual staging must not invent gameplay stun.

## Prompt and acceptance

**Prompt:** "Choreograph the feet as purposeful actions. For every move, state whether it closes distance, changes angle, braces, escapes, launches, or recovers. Mark support changes and carry the ending stance into the next beat. Show side and gameplay-camera captures with the effects removed. Explain each intentional pivot or skid."

**Negative prompt:** "No decorative leg pedaling, unexplained double-foot sliding, neutral-pose resets between every strike, imaginary knees, arbitrary body bobbing, or footwork hidden behind camera shake. Do not replace approved locomotion to make this isolated combo easier."

Acceptance is a readable sequence of support changes, no unexplained sole movement during claimed plants, and transitions that preserve the preceding action's state. Review at normal speed first, then investigate suspicious contacts in slow motion. A technically stable motion can still feel timid, indecisive, or repetitive; those are directing problems to record separately from contact errors.

Related: [Mechanics index](INDEX.md) · [Support ledger](02%20Plan%20support%20before%20moving%20the%20root.md) · [Rigid silhouette design](01%20Classic%20R6%20is%20a%20rigid%20silhouette%20system.md) · [Rhythm and frame-rate tests](06%20Use%20time-based%20rhythm%20without%20smoothing%20away%20impact.md)
