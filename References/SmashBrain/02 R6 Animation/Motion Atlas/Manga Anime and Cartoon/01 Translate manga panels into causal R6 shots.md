---
title: "01 Translate manga panels into causal R6 shots"
date: 2026-10-17
tags: [research, manga, anime, cartoon, r6, claude-workflow]
evidence: primary-text-and-inspected-stills-or-samples
continuous_review: false
audio_review: false
implementation_tested: false
---

# 01 Translate manga panels into causal R6 shots

## The production problem

A page can present several moments at once; a cutscene reveals them over time. Copying a striking panel into a camera pose does not establish why the character arrives there, where the opponent stands, or what the viewer must remember across the next cut. This study proposes a continuity contract that converts reference composition into a playable sequence. Its purpose is to make Claude account for omitted motion and audience attention before polishing a camera curve.

This is original production guidance, informed by a publisher interview and an inspected published spread. It is not a reconstruction of the manga, a tested Roblox sequence, or proof of exact reading duration. A static page cannot establish how quickly an individual reader advances. The adaptation exercise changes characters and events rather than reproducing the source's scene.

## Bounded source evidence

In VIZ Media's June 4, 2025 interview, **Naf**, creator of *Cinematic Certitude*, explains that transitions should keep attention on the story and that the opening establishes its situation with limited exposition. The inspected spread combines device information, narrower conversational panels, and a large image of two equipped figures. Those are visible differences in information scale, not measured reading times. [Primary interview](https://www.viz.com/blog/posts/viz-originals-creator-newsletter-issue-1).

Disney's story department describes boards as a place to develop expression, timing, staging, and framing with the director. That supports preparing the sequence before final animation; it does not prescribe this exercise's shot count. [Primary process page](https://www.disneyanimation.com/process/story/).

## Write the missing event between pictures

For every proposed cut, write three short statements: what the audience already knows, what becomes newly visible, and what action happens between the outgoing and incoming images. If the third statement contains the decisive contact or a support change, decide whether hiding it is purposeful. Do not let an attractive close-up accidentally erase the only evidence that a fighter moved into range. The storyboard is a communication plan, so a missing fact matters even when both isolated images look impressive.

Record world positions separately from screen positions. A fighter can appear on the left in consecutive shots while crossing the opponent's actual flank. Conversely, a deliberate reverse view can move the fighter across the screen without any world translation. Claude should sketch a simple overhead arrangement for these cases. The drawing is an authoring aid, not a replacement for checking the eventual camera in the scene.

## An original six-beat exercise

Use a neutral R6 fighter approaching a stationary practice marker. Begin with a view that establishes the fighter, marker, and usable ground. Next show the fighter noticing a weakness through head facing and a restrained body orientation change. Show preparation with a visible support relationship. Show committed travel with enough of the destination to understand its direction. Give contact a composition in which the striking limb and marker remain distinguishable. End with a recovery pose that reconnects to the established ground and direction.

These six beats do not require six cuts. One shot might carry preparation, travel, and contact more clearly than three. Ask Claude to propose both a continuous version and an edited version, explaining what each cut adds. Reject a cut that only makes a weak transition harder to inspect. A stronger edit often removes redundant information while preserving causality, rather than maximizing the number of camera changes.

The marker has no gameplay authority. Contact in this exercise is visual correspondence, not an instruction to add damage, anchoring, stun, launch, or knockdown. Only an independently authorized implementation may connect the animation to existing gameplay. The G-only control-denial rule remains in force.

## Design a handoff between shots

Choose one persistent cue at each edit: travel direction, a recognizable silhouette, an environmental edge, or the relationship between two characters. Keep that cue clear as other information changes. A cut from a wide view into an arm close-up could preserve the direction of extension. A cut to a reaction could preserve the opponent's facing and the location of the contact side. If all cues change together, add a neutral geographic view or simplify the edit.

Do not freeze every channel at the boundary merely to match pictures. Match the important action state and account for continuing movement. The departing shot may leave a cloth accent unfinished; the incoming shot should not restart it without reason. This continuity check applies equally to non-mesh trails and particles: a new camera does not mean that an effect's world history should begin again.

## Preserve the game outside the chosen view

An authored camera sees only one projection. Review the same poses from the normal gameplay camera and a side witness view. A dramatic foreshortened arm can look strong in the hero shot and disconnected from the target elsewhere. Correct the underlying relationship before relying on the cinematic angle. For a camera-exclusive visual exaggeration, document its scope and keep it separate from combat geometry and root authority.

When the exercise includes a lowered stance, follow the current owner standard: lower the body, pitch rigid legs into the torso as an intentional bent-knee illusion, and avoid sideways splits. The overlap is allowed. It does not create a knee joint or authorize a new root-control script. For kicks, include whole-body preparation and a planned return instead of a leg-only rise. Loco190 and Theme089/Inked Steel remain protected.

## Failure and revision matrix

| Failure | Concrete revision | Evidence to request |
| --- | --- | --- |
| The strike seems to teleport | Restore a range-establishing view or reveal the omitted travel | Overhead positions and unchanged-camera preview |
| A cut reverses apparent attack direction | Preserve a directional cue or establish the new side | Outgoing/incoming still pair with arrows |
| The aftermath is geographically unclear | Show the landing ground and final facing | Recovery frame plus original establishing frame |
| More edits make the sequence harder to follow | Merge two shots carrying the same information | Continuous and edited versions using identical motion |
| An effect resets at every camera cut | Keep its event identity and world history continuous | Effect-only timeline and camera-cut markers |

## Claude construction and critique prompt

“Read the owner rules and this reference receipt. Inspect the saved spread, but do not copy its characters or infer its reading speed. Produce a six-beat information ledger for my move: known fact, new fact, omitted motion, world relationship, screen direction, and support state. Propose the minimum useful cuts. Show a continuous alternative. Explain every concealed contact or support transfer. Then critique the result from the gameplay camera, not only the cinematic view. Keep physical movement and control denial unchanged unless separately authorized.”

The delivery should include the beat ledger, an overhead staging sketch, shot-boundary pairs, and a list of unresolved temporal judgments. Acceptance means that the viewer can reconstruct approach, commitment, contact, and recovery without reading the author's explanation. It does not mean that one reviewer can certify universal clarity. Record who reviewed which preview, and revise the first actual misunderstanding rather than adding decorative transitions.

## Local evidence

- [viz-naf-panels: inspected still or sampled sheet](Media/viz-naf-panels/reference.png) · [acquisition receipt](Media/viz-naf-panels/receipt.json)

[Evidence boundaries and inspection receipts](Records/evidence-receipts.json) record which media were inspected. Downloaded footage was not continuously watched or audio-reviewed, and no native implementation was tested. Reference imagery remains source material, not a production texture license.

## Sources

- [VIZ Media — Naf interview, June 4 2025](https://www.viz.com/blog/posts/viz-originals-creator-newsletter-issue-1)
- [Walt Disney Animation Studios — Story](https://www.disneyanimation.com/process/story/)

## Related

- [02 Separate body action lines from speed-line decoration](02%20Separate%20body%20action%20lines%20from%20speed-line%20decoration.md)
- [04 Turn exposure planning into an editable R6 performance ledger](04%20Turn%20exposure%20planning%20into%20an%20editable%20R6%20performance%20ledger.md)
- [Reference-first acceptance supplies the evidence gate](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md)
- [Comparison rules separate staging evidence from timing claims](../../Development%20Encyclopedia/Combat%20Animation%20Studies/Animation%20Direction/04%20Compare%20combat%20references%20without%20false%20quality%20scores.md)
- [Fight rhythm supplies the action before editing](../../Development%20Encyclopedia/Combat%20Animation%20Studies/Production%20Lab/03%20Compose%20anime%20fight%20rhythm%20without%20jitter.md)
- [Contact ledger preserves support through cuts](../../Development%20Studies/Animation%20and%20rigging/A%20contact%20ledger%20for%20changing%20support.md)
- [Track index](INDEX.md)
