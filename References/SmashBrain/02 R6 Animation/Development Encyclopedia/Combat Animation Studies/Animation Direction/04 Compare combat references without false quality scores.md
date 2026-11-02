---
title: "04 Compare combat references without false quality scores"
date: 2026-10-17
tags: [research, r6, combat-animation, animation-direction, claude-workflow]
evidence: primary-text-and-sampled-image-inspection
continuous_review: false
audio_review: false
implementation_tested: false
---

# 04 Compare combat references without false quality scores

## Compare a claim, not an entire franchise

“This anime looks better than this Roblox animation” combines too many variables to guide a repair. Replace it with a bounded question: which image makes the attack direction clearer; which return preserves a recognizable guard; which sequence reveals enough of the supporting leg to judge it? A useful comparison identifies one quality, the evidence available for that quality, and the constraints under which the result will be used. It does not rank whole games from selected promotional footage.

This protocol is original production guidance. It draws on six anime/fighting-game sheet sets inspected during the preceding review and three Roblox detail sheets inspected for this direction pass. These are sampled image reviews. There was no continuous playback, audio review, native Studio test, frame-time measurement, or examination of the source animation rigs. Existing source-study pages contain the fuller provenance. A screenshot's professional appearance does not reveal how its underlying system was built.

## Establish the reference's job

Assign each source a primary job before comparing it. Anime can be a reference for pose emphasis, composition, and editorial contrast. A fighting-game side view can help study how silhouettes relate across a shared ground plane. A Roblox showcase can reveal how block proportions and the chosen camera affect visible overlap. These are opportunities, not guaranteed properties. A source belongs to a category because of its provenance; its useful evidence still has to be inspected.

The saved Ryu study includes a relatively stable grid-stage view, but text covers part of the lower image. Steve's sample range opens with close-ups before returning to a side view. Janxt's sequence is an authored animation showcase, not proof of playable networked combat. Tze's clip describes an early unreleased Jujutsu Shenanigans version, so it must not be presented as the current game's animation standard. Record these limitations beside each use.

## Write a comparison card

Each card needs the source URL and title, source date where available, local evidence path, requested sample interval, camera character, visible body regions, effect interference, and review mode. Add a single transfer question and an explicit exclusion. For example: “Transfer question: does the leaning torso clarify the extended leg? Exclusion: this crop cannot establish sole contact.” This forces the reviewer to decide what the evidence can actually support before producing a verdict.

Where timestamps come from decoder seeks, call them requested positions, not certified engine frames. Repeated-looking samples may reflect an authored hold, repeated video frames, decoding behavior, or small changes that are hard to see at sheet scale. Without further evidence, describe the repeated-looking composition and stop. Do not convert a sample interval into a claim about original keyframe spacing or frame data.

## Use criteria with observable anchors

| Criterion | Observable anchor | Frequent reason to mark it unresolved |
| --- | --- | --- |
| Intent | Preparation and destination suggest a recognizable action | Only one isolated pose is visible |
| Silhouette | Main striking limb separates enough to read its direction | Foreshortening, overlap, or dark values hide it |
| Support | Declared witness relationship can be followed | Feet cropped, blurred, or obscured |
| Continuity | Facing and body relationships connect across a visible interval | Cuts or sparse samples omit the transition |
| Recovery | Action resolves into a purposeful next state | Source ends at impact or changes shot |
| Presentation | Effects and camera reinforce the chosen focal event | Base action is hidden, preventing separation of causes |

Use states such as clear in this evidence, questionable with a stated reason, not observable, and not applicable to this design. A numerical score can organize a team's opinion only if its anchors are declared; it is not a measured percentage of animation quality. Do not average an unobservable support criterion into a flattering total. Retain the specific disagreements and the next view that would resolve them.

## Compare like with like, then examine the difference

Start with similar functions: a compact punch against a compact punch, a planted kick against a planted kick, or a recovery against a recovery. A screen-filling ultimate is a poor direct comparator for an ordinary neutral attack. Match viewing distance as closely as practical when evaluating readability, and explicitly note when the source uses a composition unavailable to gameplay. Never silently crop away the weak part of the candidate while giving the reference its best angle.

After the constrained comparison, examine the presentation difference on purpose. A close-up may make a face or fist more emotionally dominant. A wide view may reveal spatial relationships that the close-up hides. Neither is automatically superior. Decide whether the intended SMASH use is a controlled cinematic or ordinary interactive combat, then preserve the constraints of that use. A cinematic trick should not become an unannounced forced gameplay camera.

## Worked comparison: a kick and a rotating rush

The newly inspected Janxt detail sheet makes the gray performer's lean and extended limb easy to notice near its labeled kick samples. That is useful silhouette evidence, but the view does not prove an exact planted contact. The Heroes Battlegrounds turbine detail sheet reveals an approach, a low rotated body, bright rings, and a later separation from the target. The rings hide important body detail around the accent. These are different actions with different evidence gaps.

Therefore do not award one a higher overall animation score. Ask two narrower questions of a SMASH candidate: does its base pose communicate its chosen direction as clearly as the unobscured pose reference, and does its effect envelope restore body readability after the accent? Inspect the candidate with and without effects. This produces actionable changes without pretending that either reference proves the desired runtime behavior.

## Worked comparison: an impact that overwhelms the body

In the inspected Tze close-exchange sheet, cyan light grows near the arm region and the labeled 28.60 second sample contains a bright square-like burst that obscures much of the interaction. Later images expose fragmented ground. This supports a discussion of focal brightness and environmental aftermath. It does not prove accurate hand contact, exact impact timing, or the quality of the concealed recovery.

For an original candidate, separate those questions. First judge contact and recovery in an effect-free view. Then restore the burst and ask whether its dominant interval is justified by the move's role and whether the relevant actors become readable afterward. Keep a strong visual accent if it serves the intention, but do not use it as evidence that hidden animation is correct. The same distinction applies to anime cuts and fighting-game hit sparks.

## Turn criticism into a small revision experiment

Record the weakest supported criterion, one proposed change, the protected properties, and the comparison setup. Change one major variable at a time. [Riot's account](https://www.riotgames.com/en/news/dev-illaoi-in-project-l) of testing movement studies from the game perspective reinforces why the viewing setup belongs in this record. [Burgess's discussion](https://www.animationmentor.com/blog/timing-the-12-basic-principles-of-animation/) of timing alternatives supports retaining multiple versions rather than treating the first retime as objectively correct. These source principles inform the protocol; they do not validate a specific candidate.

Protect Loco190, Theme089/Inked Steel, and G-only opponent control denial. Do not import a reference's launch, stun, or forced camera simply because it looks effective. Keep unknown rig structure, physics, replication, and audio outside the verdict. A strong visual study should make its remaining implementation questions easier to identify, not conceal them beneath a confident quality label.

## Direct instruction to Claude

“Read the relevant vault studies and inspect their linked images before authoring. Select three references for three different learning questions. Provide comparison cards and mark every quality criterion with an evidence-backed state. Identify one transferable principle per source and one feature that must not be copied into this R6/gameplay context. Revise the candidate's weakest observable quality, retain the original for comparison, and report exactly what was reviewed. Do not call sampled inspection continuous viewing, infer source rigs from appearance, or claim that reading the vault trained model weights.”

The deliverable is a better candidate plus a reviewable reason for preferring it. If evidence is insufficient, request or create the necessary view during authorized implementation. Honest uncertainty is part of useful direction; unsupported certainty cannot improve the next animation.

## Sources and evidence

- [Dev: Illaoi in Project L](https://www.riotgames.com/en/news/dev-illaoi-in-project-l) — Primary developer text read; embedded media not reviewed for this source.
- [Timing: The 12 Basic Principles of Animation](https://www.animationmentor.com/blog/timing-the-12-basic-principles-of-animation/) — Original animator writing read.
- [Inspection and source receipts](Records/source-receipts.json) — distinguishes reused sheet inspections from the three newly inspected Roblox sheets.

## Related

- [Intentional timing](01%20Direct%20intentional%20anime%20timing%20without%20excusing%20twitch.md)
- [Compact punch direction](02%20Give%20compact%20R6%20punch%20combinations%20a%20clear%20vocabulary.md)
- [Kick support direction](03%20Critique%20rigid-leg%20kicks%20through%20support%20and%20return.md)
- [Reproducible audit lab](../Production%20Lab/04%20Audit%20R6%20combat%20animation%20with%20reproducible%20evidence.md)
- [Ryu fixed-view study](../Anime%20and%20Fighting%20Games/03%20Ryu%20-%20clean%20staging%20and%20a%20legible%20attack%20chain.md)
- [Janxt showcase study](../Roblox%20Combat/01%20Janxt%20-%20staged%20counters%20and%20a%20rigid-limb%20kick.md)
- [Tze early-version study](../Roblox%20Combat/02%20Tze%20-%20early%20Jujutsu%20Shenanigans%20impact%20readability.md)
- [Heroes Battlegrounds study](../Roblox%20Combat/03%20Heroes%20Battlegrounds%20-%20approach%20rotation%20and%20recovery.md)
- [Reference-first workflow](../../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md)
- [Animation Direction index](INDEX.md)

<!-- current-owner-precedence -->
Current owner precedence (2026-10-17): all visual effects use spatial non-mesh carriers except Green Lantern constructs. Solid physical props, weapons, costume pieces and sets remain meshes. The owner R6 standard intentionally permits upper-leg overlap into the torso for a tucked crouch and requires whole-body kicks; rigid legs still have no anatomical knee. Its numbers are project requirements, not universal biomechanics. Always record authoring FPS when converting frame counts. Research does not authorize changes to movement authority or live controls. [Owner standard](../../../Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md)
<!-- /current-owner-precedence -->
