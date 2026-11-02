from pathlib import Path
from urllib.parse import quote, unquote, urlsplit
from datetime import datetime, timezone
import hashlib, json, re

L = Path(r'C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/01 Cutscenes/Studio Mastery/Cinematics and R6 Combat')
R = L / 'Records'
START = '2026-10-25T09:55:42Z'
sources = [
dict(id='S15', title='Walt Disney Animation Studios — Layout and Final Layout', url='https://www.disneyanimation.com/process/layout/', state='primary studio process page body read', scope='layout decisions and finaling paragraphs', anchor='Disney describes a layout stage for camera and staging decisions, followed by finaling after animation.', derived_word_budget=200),
dict(id='S16', title='Jay Jackson — Some Tips for Animating Dialogue', url='https://www.animationmentor.com/blog/some-tips-for-animating-dialogue/', state='primary animator article body read; no embedded footage reviewed', scope='body/head/hands before facial detail and dialogue preparation', anchor='Jackson prioritizes body, head and hand attitude before facial articulation.', derived_word_budget=200),
dict(id='S17', title='Jay Holben interviewing Sharon Calahan and Adam Habib — Onward: Quest for Magic', url='https://theasc.com/article/onward-quest-for-magic/', state='primary cinematographer interview read; two article stills downloaded and visually inspected', scope='camera and lens discussion, layout/final stills; no movie playback', anchor='The cinematographers describe deliberate lens-character choices and camera/lighting collaboration.', derived_word_budget=200),
dict(id='S18', title='Derek Lieu — How Trailer Editors Edit Dialogue to Music', url='https://www.derek-lieu.com/blog/2022/3/14/how-trailer-editors-edit-dialogue-to-music', state='primary trailer editor article body read; linked examples not played', scope='dialogue/music integration, musical accents and emphasis handoffs', anchor='Lieu describes fitting dialogue and musical accents together while giving different sound layers distinct moments of emphasis.', derived_word_budget=200),
dict(id='S19', title='Nathaniel Seymour via Animation Mentor — Character Staging to Guide Viewer Focus', url='https://www.animationmentor.com/blog/tutorial-use-character-staging-to-guide-viewer-focus/', state='creator tutorial accompanying article body read; video not watched', scope='Rock/Twig staging, attention changes, stepped blocking and camera pose review', anchor='Seymour uses contrasting activity between two characters to guide attention.', derived_word_budget=200),
dict(id='S20', title='Epic Games — Setting Up Pre-Roll', url='https://dev.epicgames.com/documentation/en-us/unreal-engine/setting-up-pre-roll', state='primary engine documentation body read; demonstration not played', scope='system-only versus whole-engine preroll and render-dependent state', anchor='Epic distinguishes warming an isolated effect from advancing the surrounding engine and rendered state.', derived_word_budget=200),
dict(id='S21', title='Tollec, Jenkins, Summers and Cunningham-Scott — Deconstructing Destruction', url='https://media.disneyanimation.com/technology/publications/2020/siggraphDestruction_2020_talk.pdf', state='primary Disney SIGGRAPH 2020 paper text read, pages 1–2; film footage not reviewed', scope='effects/layout choreography, shared fracture data and character contact with moving supports', anchor='The Frozen 2 dam workflow planned destruction with layout and established moving surfaces before final character animation.', derived_word_budget=200),
dict(id='S22', title='Nicholas De Lotto via Animation Mentor — Choosing Dialogue Audio for an Acting Test', url='https://www.animationmentor.com/blog/tutorial-choosing-dialogue-audio-for-acting-tests/', state='creator tutorial accompanying article body read; video/audio not played', scope='emotional changes, interruptions, separate reference passes and preparation', anchor='De Lotto discusses emotional changes, small interruptions and short reference attempts as acting-planning material.', derived_word_budget=200),
]
S = {s['id']: s for s in sources}
notes=[]
def add(name, ids, peers, body):
    notes.append(dict(name=name, ids=ids, peers=peers, body=body.strip()))

add('17 Three actor eyelines and attention ownership', ['S19'], [6,16,20,22], r'''
## The problem to solve

Three heroes can occupy a plausible triangle and still appear to talk past each other. The camera shows heads pointing in different directions, a foreground shoulder hides the intended listener, and every actor performs a busy idle. The audience sees activity without knowing who received the information. This study adds an attention and gaze plan to spatial continuity; it does not replace the established action-axis plan.

Source anchor: the written account of Nathaniel Seymour's staging tutorial describes reducing one character's activity so the other becomes easier to notice. The embedded performance was not watched. The following three-actor method is an original SMASH exercise, not the creator's prescribed system.

## Build a gaze ledger before moving the camera

For each meaningful beat, record the speaker, addressed person, actual observer, and expected audience focus. These can differ. A villain may address Hulk while watching Iron Man's gauntlet; Spider-Man may notice that distraction first. Record the object or head point each actor is attending to, rather than writing only “looks right.” World-space targets survive camera changes; screen-right instructions do not.

Use a neutral overhead blocking image to place the three root positions and a simple arrow for each gaze. Then inspect the actual camera. Head-forward direction is an imperfect substitute for eyes on a rigid R6 character, so check the impression from the render, not only an orientation gizmo. A gaze aimed mathematically at a forehead can read past the person if a mask or face design obscures the directional cues. Correct the shot's readable relationship without claiming to have added an eye rig.

Separate a deliberate glance from an accidental tracking system. Do not make every head continuously chase every moving target. Define a held target, a reason to leave it, a transition, and a new held target. If a threat crosses behind the speaker, the witness should detect the event before the group follows. This gives the audience a causal attention route instead of a synchronized swivel.

## Worked exercise: the warning arrives at the wrong person

Stage a short exchange with three unmodified R6 actors. Actor A stands near a damaged doorway, B faces A, and C is slightly deeper in the shot. A demands an answer from B. C notices a loose overhead sign. B sees C's change of attention and then checks the sign. A remains committed to the argument briefly before understanding the warning. The story is carried by differentiated awareness, not additional dialogue.

Block only the root, torso, head and rigid arm rotations needed to identify these changes. Keep feet supported; do not drift the whole character toward each gaze target. First show all three in one clear wide view. Next try one tighter view on B and C. If the tighter view removes the warning's cause, retain the sign in a readable region or provide a motivated insert before the reaction. Never assume a viewer remembers a tiny background object from an earlier establishing shot.

Run the exercise once with face art visible and once with simplified neutral faces. The second pass asks whether body orientation and staging still communicate the information. It is a diagnostic, not a requirement to remove approved character faces from delivery. Female heroes use the same blocky R6 constraints; expressive clarity cannot depend on changing their rig.

## Failure diagnosis and acceptance

A group that turns at exactly the same moment often feels remotely controlled. Check who actually perceived the event first and whether later reactions have a readable cause. A listener who constantly nods may steal focus from the warning. Reduce the listener's gesture count before adding camera cuts. If both interlocutors appear to look toward the same offscreen point, examine their camera-relative head directions and the position of the missing third actor.

Ask a reviewer to name who was being addressed, who noticed the danger, and who learned about it second. Accept the shot when the answers match the intended beat ledger at normal playback and in the delivery crop. Do not demand a particular reaction delay as a universal rule; tune it to comprehension and character. Preserve a clean comparison showing the revision that fixed the misunderstanding. No performance or implementation test has been run for this exercise.
''')

add('18 Shot scale lens distance and character continuity', ['S17'], [3,12,16,22], r'''
## A cut can change character even when the pose matches

A close view made by moving the camera toward an R6 head can make the near arm and face dominate. A close view made by narrowing field of view from farther away can keep the same head size while changing the background relationship. Matching a face's height in pixels therefore does not prove the two shots have matching perspective. This distinction matters when a hero suddenly appears toy-like, oversized, or disconnected from a partner after a cut.

Source anchor: in the ASC Onward interview, Adam Habib describes deliberately different lens character for ordinary life and adventure, with separate distortion choices for different focal lengths. That is a production decision, not a prescription to simulate those exact lenses in Roblox. The camera exercise below uses supported framing controls; it does not claim Roblox reproduces a physical anamorphic lens.

## Make the lens decision explicit

For each shot record its purpose, subject size in frame, camera position relative to the subject, viewing angle, field of view, and major background landmarks. If using a Blender camera, also record the sensor-fit and focal-length setup needed to interpret its field of view. A bare millimeter value is insufficient for matching an unfamiliar setup. When transferring through Eclipse, verify the rendered result and the actual available camera properties; do not assume export metadata guarantees identical framing.

Choose a small family of framing behaviors for a scene. A confrontational approach may permit stronger perspective expansion. A quiet reaction may need a less intrusive camera. A deliberate change should coincide with a story change. Random field-of-view pulses on every emphasis can make the viewer feel a discontinuity even if the animation keys are clean.

## Controlled matched-size exercise

Place a rigid R6 subject, a partner two steps behind, and three simple set landmarks at different depths. Make camera A a closer, wider view and camera B a farther, narrower view. Adjust until the subject's head occupies approximately the same vertical frame fraction. Keep the character pose and lighting unchanged. Compare near-hand size, distance between subject and partner on screen, visibility of the far cheek, and the apparent spacing between background landmarks.

This is a proposed experiment, not a measured result. Save both framing settings and label them by camera distance and field of view rather than “cinematic” versus “bad.” Neither arrangement is inherently correct. The useful question is which spatial impression serves this moment and whether it conflicts with the surrounding coverage.

Now cut from a two-person medium shot to the chosen close view and back. Watch whether the subject seems to jump toward the partner or rotate around them. If the impression changes unintentionally, first compare camera position and axis. Do not compensate immediately by changing the character's model scale or translating the partner. Those fixes can create a worse mismatch in later angles and alter contact distances.

## Authoring constraints and repair order

For SMASH, maintain the approved blocky R6 proportions and catalog hair. Camera polish cannot become an excuse for stretching heads, remodeling hair, or changing the female rig. Keep gameplay locomotion unchanged; cinematic staging should use an explicit isolated take and a documented return state. A large physical prop may require a wider shot, but that does not authorize changing an ability's actual reach.

When a cut feels wrong, compare pose timing first, then camera side, height, distance, field of view, and finally focus or effects. This order separates performance mismatch from projection mismatch. An expanding energy flash can obscure a faulty cut during work but should not be the only reason the two shots connect.

Acceptance requires the viewer to identify the same actor relationship before and after the cut, with any change in power or intimacy intentionally specified. Review the actual crop at normal speed and with effects disabled. Record whether the close view changes perceived scale by design. No exact focal length, universal “AAA lens,” or automatic FOV conversion is asserted here.
''')

add('19 Dialogue intention with a rigid R6 body', ['S16'], [7,14,17,20,25], r'''
## Do not animate a sentence as a row of nods

A blocky character can deliver a clear thought without a deforming face, knees, elbows or individually posed fingers. The constraint makes the intention of the whole body more important. Claude should decide what the speaker wants another character to do, how that attempt changes, and where the body commits to the change. Moving the head on every word usually produces a metronome rather than a performance.

Source anchor: Jay Jackson's dialogue article places the body, head and hands before detailed facial articulation and connects their movement to attitude and spoken accents. Its facial controls and mouth-shape instructions are not an authorization to add those controls to the approved R6 design. This study transfers the planning priority, not the rig.

## Translate an intention into the available channels

Write an actionable verb for each phrase: reassure, challenge, conceal, warn, dismiss, or invite. Then choose one dominant physical decision that makes that verb legible. Reassurance might open the torso toward the listener and reduce an aggressive lean. Concealment might keep the body unusually still while redirecting the head away from a held object. The same spoken words can support different choices; avoid treating emotion labels as automatic pose presets.

Separate the starting attitude from the phrase's accent. A speaker can already be committed before the first syllable. The important gesture may peak on one emphasized idea, while its recovery continues through the following words. Let the head, torso and arm have related but different jobs. An arm points to the threat, the torso stays available to the listener, and the head checks whether the message landed. This is an original staging proposal, not a fixed anatomical formula.

Keep rigid segment lengths and use allowed joint rotations and root placement. A “compressed” pose means a change in body arrangement and silhouette, not bending a single R6 arm into an elbow. Foot placement should support the intended lean. If the gesture requires another step, author that step deliberately rather than letting a generic idle carry the root while the upper body performs.

## Worked exercise: one line, three intentions

Use an original temporary line: “Put it down. We can still leave.” Plan one version as a calm offer, one as an urgent warning, and one as an attempt to hide fear. No celebrity voice imitation is needed. The line is a planning script; this research has not recorded or reviewed audio for it. Once an authorized performance exists, use its actual timing instead of inventing syllable frames.

For the calm offer, propose a stable support stance and a restrained arm invitation. For urgency, choose a decisive attention shift toward the dangerous object before the body turns back to the listener. For concealed fear, propose a small retreat that the speaker attempts to arrest. Avoid making all three versions differ only in speed. Their objectives should change where the character looks, what they protect, and how much space they yield.

First compare the takes without sound, then with the actual sound when available. The mute comparison asks whether attitudes differ; it does not prove dialogue synchronization. The sound comparison asks whether physical emphasis competes with or supports the spoken idea. Neither review should be claimed until performed.

## Repair and acceptance

If a performance looks twitchy, identify whether many small head keys are responding to syllables instead of thought changes. Remove redundant accents and preserve a few clear commitments. If it looks dead, inspect the beginning and end intentions before adding breathing noise everywhere. If the hands appear disconnected, inspect the torso's preparation and the shoulder's contribution, respecting rigid limbs.

Accept a take when a reviewer can describe the speaker's attempt and its change, the main accent reads at normal speed, feet stay intentionally supported, and the body remains recognizably R6. Subtitles remain white without a background under current owner preference. A polished spoken cinematic must still leave the approved gameplay animation and combat timing intact.
''')

add('20 Silent listeners with an evolving point of view', ['S22'], [17,19,25], r'''
## Listening is a state change, not a second speaking performance

A silent actor can make a scene believable by understanding something at the right time. Repeated nods, alternating foot taps and random head tilts can instead imply impatience or agreement the script never intended. The listener's task is not to fill every gap. It is to show what information has changed their expectation, decision, or relationship to the speaker.

Source anchor: Nicholas De Lotto's accompanying tutorial article values changes in emotion and deliberate reference planning over constant complexity. The embedded examples were not watched. The listener ledger below is an original application to rigid R6 dialogue, not an observation of those examples.

## Track what the listener knows

Before posing, write the listener's belief at the start, the information they are waiting for, the phrase or visible event that changes that belief, and the decision they make afterward. A listener who expected a boast but hears an admission should not use the same response as one who already knew the truth. This small written distinction gives Claude a concrete alternative to generic “react naturally” prompting.

Map each belief transition onto a restrained physical change. A torso can stop advancing. A head can shift from the speaker to an injured ally. A raised arm can remain suspended briefly before lowering. Choose a visible consequence, not a universal facial recipe. Different characters may express the same realization through stillness, retreat, or a direct step forward.

Do not mechanically delay every response until the final word. A person may understand the implication halfway through a phrase. Conversely, comprehension can take longer than hearing. Mark the information arrival point separately from the bodily response point, then judge the gap against the intended thought. There is no prescribed frame count here. In a stylized scene a hold can be long, but it must preserve a question the audience still cares about.

## Exercise: belief changes twice

Use a three-beat original scenario. The speaker admits losing an important object. The listener initially assumes carelessness. The speaker then reveals that they gave it away to save an ally. The listener changes from accusation to a difficult acceptance. Keep the listener silent throughout and keep the same basic R6 rig for every hero.

Create a six-pose board: listening baseline, first interpretation, poised challenge, new information received, reconsideration, and chosen response. These are thinking landmarks, not a command to add six evenly spaced keys. Some can share a pose with only a meaningful orientation change. Put the board beside the dialogue script and state the line or event that justifies each change.

In Eclipse blocking, preserve the speaker's approved take while changing only the listener. Compare an overactive listener version with a deliberately restrained version. The goal is not to make the quieter version always win; it is to locate which movement actually communicates the thought. If a reaction is hidden behind the speaker's shoulder, improve staging or coverage before increasing its amplitude into a caricature.

## Diagnose invisible and excessive reactions

An invisible realization may be a camera problem: the relevant torso or head change occupies too few pixels. It may also be a story problem: the viewer never knew the listener's starting belief. Add a clear baseline before adding motion. An excessive reaction may have too many simultaneous channels. Reduce the gesture to a head target change plus one whole-body consequence, then test whether another channel is necessary.

A listener who resets to idle after every sentence loses continuity of thought. Carry the changed posture into the next line unless a new event reverses it. Do not borrow gameplay idle motion if it causes apparent mood swings or foot sliding. The cinematic take should restore the proper gameplay state through the established handoff rather than redefining locomotion.

Acceptance asks a reviewer to describe the listener's belief before and after the reveal and identify the moment it changed. The reviewer should not need the note's labels to understand the broad shift. Record ambiguous readings as evidence for revision. This exercise remains proposed; no audio, continuous performance, or live implementation was tested in this research pass.
''')

add('21 Destruction continuity as an actor support map', ['S21'], [5,8,15,16,24], r'''
## Broken scenery must remain part of the performance

A wall burst can look impressive in isolation and fail the scene because the next shot restores the wall, moves its opening, or leaves a character standing on a vanished support. Destruction is therefore a continuity and contact problem as well as an effects problem. A scene needs a stable account of what existed, what moved, what became traversable, and what the actors believe happened.

Source anchor: Disney's Frozen 2 dam paper describes effects planning with layout, shared fracture data across shots, and destruction established before final animation so feet and reactions could fit moving surfaces. The paper text was read; the film sequence was not played. The following smaller-scale plan is original and does not recommend importing a film simulation into Roblox.

## Separate four kinds of change

Record structural change, contact change, atmospheric change, and narrative change. Structural change identifies a wall opening, fallen slab, or damaged prop. Contact change identifies where a foot, hand, or object is actually supported. Atmospheric change covers dust, smoke and small debris that may dissipate. Narrative change identifies what the viewer now knows: an escape route exists, a barrier is gone, or an ally is separated.

Keep one sequence-level map for these changes, with shot-local visibility notes. A slab hidden in shot B should not be deleted merely because that camera cannot see it; it may still support an actor or cast a relevant shadow. Conversely, decorative distant fragments do not all need physical collision. Separate visual fragments from gameplay collision explicitly, and validate the intended collision outcome in a future isolated implementation test.

Physical set pieces may use meshes under current project rules. Dust, force, energy and atmospheric embellishment should use the approved nonmesh approach. The Green Lantern construct exception does not generalize to every energy fracture. Do not use a solid mesh shockwave to disguise a missing spatial plan.

## Worked exercise: a three-shot breached doorway

Shot A establishes an intact doorway, an actor on the near side, and a second actor behind a low barrier. Shot B shows a force breaking the door frame and knocking a physical panel inward. Shot C reveals the opening and the second actor's changed route. Use a small proxy set first. Name the frame, panel, floor support and low barrier so their identity persists across shots.

Before animating reactions, sketch the panel's allowed path and its settled position. Decide whether it is a threatening moving support, a harmless background object, or a traversal obstacle. If the first actor steps onto it, that contact must be planned against its motion. If nobody interacts with it, choose a simpler controlled motion that communicates the damage. Complexity should serve the scene's contact requirements.

Make an event table with intact, initial break, widest opening, panel settle and dust-clear milestones. Assign each camera shot an interval in that shared event history. Cutting to shot C must not restart the burst at local time zero. Likewise, late dust should still emerge from the established break region, not from the center of the new camera frame.

## Failure tests and approval

If the opening changes shape between angles, compare shared geometry and state before adding more debris. If an actor slides, inspect the support's transform relative to the planted foot. If the impact feels weightless, check whether the affected set and the receiver acknowledge the same event time. If the scene becomes unreadable, temporarily remove small debris and dust to examine the structural change alone.

Approve a proxy version when the same opening, panel and actor positions can be tracked through every cut, required contacts have a coherent support, and the post-event route is understood without the effects layer. Then add atmosphere and verify it reveals rather than permanently conceals the consequence. Record any deliberate continuity cheat by shot and reason. This is not a test of Roblox physics, network ownership, or destruction performance; those remain separate implementation gates.
''')

add('22 Foreground occlusion and the finaling pass', ['S15','S17'], [3,17,18,21], r'''
## A good layout can become unreadable after polish

The final pose can move a hand into a face. A new shoulder accessory can close the gap between two silhouettes. Dust that was temporary in layout can become a bright foreground curtain. A shot approved with proxy assets therefore needs a later composition check using the actual animation, approved catalog hair and final visible set. This is a distinct review from deciding where the actors stand in the first place.

Source anchor: Disney's layout page describes returning after animation for camera framing, focus, set composition and continuity work. The original procedure here treats finaling as a targeted recheck rather than permission to redesign a scene after every polish pass.

## Two inspected stills, with a narrow claim

The ASC Onward article supplies a layout image and a finished image. Both show the staff-holding figure near the center and the larger partner on the right, with a bed and cabinet on the left. The finished still uses strong blue illumination and has different arm positions and floating objects. These are not proven frame-matched images. They support comparison of visible composition only, not motion, edit timing, or a measured before/after improvement.

## Make an occlusion budget

For every shot, identify the information that cannot be hidden: an eye/head direction, a gripping hand, the contact point, a target, or an escape opening. Then identify elements allowed to occlude temporarily and the maximum portion of the story beat they may obscure. This is not a universal screen-coverage percentage. A quick foreground wipe can be intentional; a small stationary object can be disastrous if it hides the one important finger or prop connection.

Separate depth layers into foreground framing, performance, and context. The foreground should add scale or guide attention without continuously competing with the actor. The performance layer must preserve the pose's critical gaps. The context layer should retain enough landmarks to keep the space understandable. Assign moving VFX to these same roles. A dust sheet crossing the lens is a foreground event, not automatically a good impact effect.

## Exercise: preserve the useful negative space

Take a two-actor proxy shot with an important object passed between them. Mark the screen-space gap between the receiving hand, torso, and object at the offer, grip and release poses. These three poses test different relationships. A gap that is clear at the beginning can disappear during the transfer even if the animation is mechanically correct.

Replace proxy accessories with the approved catalog assets and repeat the check. Then add the planned nonmesh atmosphere. Review at the final aspect ratio and at a small delivery size. If the object vanishes into a similarly colored torso, try adjusting the camera height or actor turn before making the object emit light. The intended material and character design should not be sacrificed to fix staging carelessly.

For a three-actor variation, keep the third actor's silhouette recognizable but subordinate. Test whether their arm or head overlaps the active pair's contact. Repositioning that actor slightly may be cleaner than cutting away. Do not move the whole set or invent a lens distortion merely to preserve a single attractive still; inspect the entire shot interval.

## Review order and acceptance

First inspect a neutral-light, effects-off version. Next inspect final materials and approved accessories. Finally inspect VFX, grading and subtitles. Record the earliest layer at which meaning becomes unclear. This makes the repair actionable: a pose issue belongs to animation, a clutter issue to staging, and a bright fog issue to effects. Claude should not fix all three with a larger camera shake.

Accept when required contacts and attention targets remain readable through their intended beats, the foreground has a stated purpose, and actual delivery framing preserves the scene's meaning. If a controlled occlusion is part of a reveal, verify the reveal occurs clearly afterward. These checks are proposed; only the two source stills were visually inspected here. No continuous Onward footage or SMASH scene has been reviewed in this pass.
''')

add('23 Trailer dialogue music and accent priority', ['S18'], [9,11,12,19], r'''
## Three loud layers do not create three strong moments

A trailer can have intelligible dialogue in isolation and still make its important line disappear when a music hit and an impact sound arrive at the same instant. The repair is often editorial, not simply a volume increase. Decide which element carries meaning at each moment, then arrange the others to support that moment. A trailer's pace should emerge from purposeful changes in emphasis rather than a permanent wall of intensity.

Source anchor: Derek Lieu describes marking musical accents, fitting dialogue around them, and sometimes reshaping music to accommodate essential lines. His examples were not played during this research. The proposed SMASH cue-planning exercise below does not claim an audio mix has been heard or validated.

## Build a priority map before detailed mixing

For each short section, assign a lead element: spoken meaning, gameplay action, music, or a deliberate quiet beat. Secondary elements can remain present, but they should not require the same attention at the same instant. Give every spoken line a purpose: introduce the conflict, reveal character, establish an action, or set up a payoff. A recognizable hero saying a generic boast is not automatically useful if the line delays the game's premise.

Keep semantic integrity when shortening a line. Removing a pause can change confidence into panic. Removing a word can reverse a claim. Choose an alternate authorized take or rewrite a temporary original line before forcing a fit through unnatural speed changes. Dialogue used for actual publication needs its own rights and voice approval; this research does not supply celebrity audio.

Use an editorial map with columns for intended meaning, line interval, visual event, musical accent, and effect emphasis. Do not fill in exact timings until the actual media exists. A blank interval marked “needs recorded line duration” is more useful than fake precision. Once clips are available, update the map against their real durations and preserve enough handles for revisions.

## Worked exercise: promise, evidence, consequence

Draft a short original trailer section that promises a team rivalry, demonstrates two distinct playable abilities, and ends with a consequence visible in the arena. Put the premise line over a readable setup shot. Reserve the first major accent for the first ability's defining shape. Let a quieter interval show the second character recognizing the threat. Use the next accent for their response, then give the result enough space to be understood.

This structure is a proposal, not a requirement to cut on every beat. If the most important action is a high jump and spin, the shot must retain enough of the rise and rotation to prove it. Compressing that action to a flash because the music has a short gap would repeat the kind of reference misreading the owner rejected. Change the edit or music arrangement before erasing the ability's identity.

Create two versions when actual audio is available: one with the line overlapping the action accent and one with separated emphasis. Compare intelligibility, impact, and whether the audience understands the sequence of actions. Do not claim the separated version is always better; an overlap may be intentional if it produces the desired reading. Record that reason.

## Failure diagnosis

If the trailer feels slow, ask whether the viewer is waiting for information already understood or waiting for a meaningful answer. The first is usually expendable; the second may create anticipation. If it feels exhausting, inspect repeated maximum-intensity sections and repeated identical transition sounds. If voices sound strained after mixing, check whether the editorial plan forced them to compete with dense effects in the same range.

The current owner has rejected obnoxious repeated hit sounds. A trailer should not reintroduce that problem by stacking loud impacts solely for excitement. Preserve character-specific sound identity and enough quiet contrast to make major events matter.

Acceptance requires a fresh viewer to explain the premise, identify the showcased playable distinction, and recall the intended payoff after one normal-speed viewing. Audio review must be separately documented with the actual export, listening setup and unresolved issues. Metadata, waveform inspection and this written cue map alone do not establish mix quality.
''')

add('24 First frame readiness and editorial seeking', ['S20'], [8,10,12,15,21], r'''
## Starting a shot is not always starting its world

A cut can begin in the middle of a smoke plume, a flying trail, or a settled aftermath. If previewing that shot from its local start recreates the effect as newborn, the first frame will differ from playing the sequence from the beginning. This makes review unreliable: one person sees a mature effect and another sees nothing. The issue is temporal state, distinct from the runtime interruption and restoration outcomes covered earlier.

Source anchor: Epic's pre-roll documentation distinguishes advancing only a Niagara system from advancing the surrounding engine and, when needed, rendering warm-up frames. This is comparative engine evidence. Niagara and Movie Render Queue settings are not Roblox APIs, and the study does not claim Forge provides equivalent behavior.

## Define the shot's initial-state contract

List everything the first visible frame depends on. Include particle age, attachment movement history, trail history, actor pose, prop position, camera state, audio continuation, and the settled result of earlier destruction. Mark each dependency as directly settable, safely reproducible from a known earlier time, or currently unsupported. A single “start time” field cannot describe all of these dependencies.

Separate sequence time from shot-local time. An effect created at sequence time eight seconds may need to be two seconds old at the start of a shot whose local time is zero. Restarting the effect at local zero changes the event. Conversely, a burst that genuinely begins on the cut should not be warmed until it looks mature. The desired first-frame state comes from the story, not from a blanket rule to add pre-roll everywhere.

For Forge, inspect the actual project's export and runtime contract before proposing a seek operation. Existing creator docs or a locally present plugin do not prove the active runtime supports deterministic scrubbing. Do not duplicate or replace the live runtime during research. If arbitrary seeking is unsupported, document a bounded preview method that starts earlier and plays forward, then compare its cost with the benefit of a more elaborate authoring tool.

## Proposed three-way comparison

Use an isolated future test with one moving attachment, one Trail, and one short-lived particle burst. Capture the same target frame after full sequence playback, after starting at the shot boundary, and after starting a specified amount earlier. Keep camera settings and quality conditions identical. Compare attachment location, trail extent, particle spread and opacity, not just whether something is visible.

For a moving emitter, test both stationary and moving pre-roll cases. Advancing an effect at its final position may produce the wrong spatial history. This is the transferable lesson from distinguishing effect-only preparation from world preparation; it is not a claim that a particular Roblox object has a built-in warm-up method. Record the actual API or authoring mechanism used when implementation is eventually authorized.

Include a backward seek followed by forward playback. Some tools retain stale particles or duplicate emitters after repeated previews. Check object counts and visible overlap after several repetitions. A scene that looks correct on the first preview may become brighter on the fifth because old instances were never cleaned up. Such a defect should be reported as lifecycle behavior rather than corrected by reducing artistic intensity.

## Acceptance and handoff

Decide which comparisons need exact equality and which need a visual tolerance. Randomized particles may not occupy identical pixels; the required equivalence could be the plume's envelope, age, density and relation to the actor. Do not claim deterministic equality without a measured test and a controlled random setup. A trail attached to a contact gesture may need stricter positional consistency than ambient haze.

Accept the authoring workflow when reviewers can reproduce the intended first frame from documented starting conditions, repeated previews do not accumulate effects, and unsupported seek behavior is clearly labeled. Exported captures must be checked independently of the timeline preview. All comparisons in this note are proposed; no Forge, Eclipse or Roblox runtime behavior was executed in this research pass.
''')

add('25 Acting interruptions that change the unfinished gesture', ['S22'], [15,19,20,23], r'''
## An interruption should alter an intention

A speaker interrupted by a sound or another character often keeps completing the original gesture in weak animation. The voice stops, but the hand continues pointing, the torso finishes its planned turn, and then every part snaps into a new pose. This looks like two clips pasted together. A stronger interruption changes what the actor was trying to do while preserving the momentum and support already visible.

Source anchor: Nicholas De Lotto's article identifies small human imperfections, including mid-sentence interruptions, as useful acting material. The detailed gesture-interruption procedure below is original. It concerns performance and staging; runtime cancellation and cleanup remain the separate state-contract topic in study 15.

## Specify three moments

Identify the unfinished intention, the interruption's arrival, and the new priority. The actor may be reaching to reassure someone when a threat becomes visible, boasting when an ally contradicts them, or preparing an accusation when they notice an injury. Each case changes the body differently. “Interrupted” alone is too vague to direct a believable shot.

At the arrival moment, list what is already moving and what is supporting weight. A raised rigid arm cannot teleport to a guard without a visible path. A root moving forward cannot reverse without an appropriate support change or an intentionally stylized airborne redirection. Preserve the approved R6 segment structure and use the available torso, head, shoulder, hip and root channels. Do not introduce flexible elbows to solve a timing problem.

Choose what stops first. Attention may redirect before the torso commits. The torso may arrest while the arm finishes a small amount of motion. In another character, the entire silhouette may lock into a graphic hold. These are alternative performance choices, not a universal sequence. Their success depends on whether the audience recognizes both the interrupted action and the new cause.

## Exercise: the warning cuts across the boast

Write an original temporary exchange. A confident character begins “You should have seen the—” while demonstrating a large gesture. A second character says “Behind you.” The first character's unfinished gesture becomes a defensive arrangement instead of returning to neutral and restarting. Use a plainly visible background threat in an establishing shot, then decide whether the audience should notice it before or after the speaker.

Plan two takes. In one, the speaker notices the listener's changed gaze before hearing the warning; in the other, the warning triggers the search. The resulting eye/head target and reaction timing should differ. Keep the speaker's first few poses identical so the comparison isolates the interruption choice rather than changing the entire scene.

Review the half-second around the interruption with the sound muted to inspect physical continuity, then review with actual authorized audio when available. The mute pass cannot validate spoken timing. The audio pass should check whether the listener's warning is intelligible and whether the speaker reacts to information that has actually arrived. Do not use a bright impact flash to conceal the transition before the acting works.

## Failure diagnosis and acceptance

If the performance feels preprogrammed, the speaker may react before the interruption is available to them. If it feels sluggish, the original gesture may finish completely despite an urgent new priority. If it twitches, inspect discontinuous head targets, ownership of overlapping animation tracks, and the support of the redirected pose. A physical deceleration problem and a track-blending problem require different repairs.

Avoid giving every interruption a huge recoil. A quiet admission can stop an argument with a small arrested gesture, while an immediate threat may justify a stronger whole-body response. The scale should communicate the character's revised stakes. The listener must also continue thinking; they should not freeze into a disconnected idle immediately after delivering the warning.

Accept the shot when a reviewer can explain what the actor was doing, what interrupted it, and why the changed pose follows. Require continuity of supporting feet and visible limb paths, plus a clean transition into the next story beat. Preserve the actual gameplay rules if the scene hands back to combat. This written exercise supplies no tested animation, voice recording, or continuous-view evidence.
''')

def h(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def count(t): return len(re.findall(r"\b[\w]+(?:['’-][\w]+)*\b", t))
def link(name,label=None): return '['+(label or name.removesuffix('.md'))+']('+quote(name,safe='/')+')'
def file_for(n):
    matches=[p.name for p in L.glob(f'{n:02d} *.md')]
    planned=[x['name']+'.md' for x in notes if x['name'].startswith(f'{n:02d} ')]
    return (planned or matches)[0]

oldmanifest=json.loads((L/'manifest.json').read_text(encoding='utf-8'))
prior={p.name:h(p) for p in L.glob('*.md')}
snapshot=R/'session001-manifest-snapshot.json'
if not snapshot.exists(): snapshot.write_text(json.dumps(oldmanifest,indent=2,ensure_ascii=False),encoding='utf-8')
for n in notes:
    p=L/(n['name']+'.md')
    text='---\ntitle: '+json.dumps(n['name'][3:],ensure_ascii=False)+'\ndate: 2026-10-25\ntype: production-study\ntags:\n  - smash-universe\n  - cinematics\n  - r6-animation\n  - studio-mastery\n  - session002\n---\n\n# '+n['name'][3:]+'\n\n'+n['body']+'\n\n## Sources\n\n'
    text+='\n'.join('- ['+S[s]['title']+']('+S[s]['url']+') — '+S[s]['state']+'.' for s in n['ids'])
    text+='\n\nRelated:\n\n- '+link('INDEX.md','Cinematics and R6 Combat index')+'\n'
    text+='\n'.join('- '+link(file_for(i)) for i in n['peers'])
    text+='\n- '+link('Session 002 evidence.md','Session 002 source and visual evidence limits')+'\n'
    p.write_text(text,encoding='utf-8')

evidence='''---
title: "Session 002 — cinematics evidence and limits"
date: 2026-10-25
type: evidence-ledger
tags:
  - smash-universe
  - cinematics
  - source-audit
  - session002
---

# Session 002 — cinematics evidence and limits

This pass adds nine original production studies, numbered 17–25. Eight fresh primary sources were read as text. Two still images from the ASC Onward article were saved and visually inspected. No linked video was continuously watched, no audio was reviewed, and no proposed runtime or animation experiment was executed. The source receipts preserve exact URLs, review scope, and media hashes. Publication dates stated by sources are not independent verification of every biographical claim on those pages.

## Visual evidence

The two images are separately captioned stages in the article, not established frame-identical comparisons. See study 22 for the bounded visible observations. They cannot establish timing, camera motion, lens values, or the quality of a full performance. Image copyrights remain with their credited owners; these are reference stills, not production assets.

- [ASC article](https://theasc.com/article/onward-quest-for-magic/) — interview by Jay Holben; images credited to Disney/Pixar.
- [Layout still](Media/ASC-Onward-layout.jpg) — source file [Onward_10.jpg](https://theasc.com/wp-content/uploads/2026/04/Onward_10.jpg).
- [Finished still](Media/ASC-Onward-final.jpg) — source file [Onward_8.jpg](https://theasc.com/wp-content/uploads/2026/04/Onward_8.jpg).

## Source receipts

'''
for s in sources:
    evidence+='- **'+s['id']+'** ['+s['title']+']('+s['url']+'). Review: '+s['state']+'. Scope: '+s['scope']+'.\n'
evidence+='''
## Remaining evidence gaps

The multi-actor, dialogue and interruption exercises need actual authorized performances and normal-speed review. The trailer exercise needs real media and a documented listening setup. The destruction plan needs an isolated support/collision test. First-frame readiness needs actual Forge/Eclipse contract inspection and repeatable preview captures; Epic's APIs are comparative only. The lens exercise needs matched camera tests rather than inferred physical focal lengths. These are specific next actions, not completed tests.

Related:

- [Lane index](INDEX.md)
- [First-batch evidence limits](Sources%20and%20evidence%20limits.md)
- [Future gap queue](Future%20gap%20queue.md)
'''
(L/'Session 002 evidence.md').write_text(evidence,encoding='utf-8')

idx=L/'INDEX.md'
it=idx.read_text(encoding='utf-8')
marker='## Session 002 — staging, acting and editorial continuity'
if marker not in it:
    it+='\n\n'+marker+'\n\nNine additional original studies address three-actor attention, lens/distance continuity, rigid R6 dialogue and listening, destruction supports, finaling occlusion, trailer emphasis, shot-start readiness and acting interruptions. All experiments remain proposed.\n\n'
    it+='\n'.join('- '+link(n['name']+'.md',n['name'][3:]) for n in notes)
    it+='\n- '+link('Session 002 evidence.md','Session 002 evidence and remaining tests')+'\n'
    idx.write_text(it,encoding='utf-8')

ledger=json.loads((L/'source-ledger.json').read_text(encoding='utf-8'))
known={s['id'] for s in ledger['sources']}
ledger['sources'].extend(s for s in sources if s['id'] not in known)
ledger['session002_limits']='Eight fresh text sources; two source stills inspected; no continuous video, audio or implementation testing.'
(L/'source-ledger.json').write_text(json.dumps(ledger,indent=2,ensure_ascii=False),encoding='utf-8')

now=datetime.now(timezone.utc).isoformat()
entries=[]
oldby={e['path']:e for e in oldmanifest['entries']}
newby={n['name']+'.md':n for n in notes}
errors=[]
edges={}
for p in sorted(L.glob('*.md')):
    t=p.read_text(encoding='utf-8')
    body=t.split('---',2)[-1]
    if not all(re.search(r'^'+f+r':',t,re.M) for f in ['title','date','tags']):errors.append({'file':p.name,'error':'metadata'})
    if not re.search(r'^Related:',t,re.M):errors.append({'file':p.name,'error':'Related missing'})
    if '[[' in t:errors.append({'file':p.name,'error':'wikilink'})
    edges[p.name]=[]
    for raw in re.findall(r'\[[^\]]*\]\(([^)]+)\)',t):
        target=raw.strip('<>')
        if urlsplit(target).scheme or target.startswith('#'):continue
        if ' ' in target:errors.append({'file':p.name,'error':'unencoded space','target':target})
        dest=(p.parent/unquote(target.split('#')[0])).resolve()
        if not dest.exists():errors.append({'file':p.name,'error':'missing target','target':target})
        if dest.parent==L.resolve() and dest.suffix=='.md':edges[p.name].append(dest.name)
    entry=dict(oldby.get(p.name,{}))
    entry.update(path=p.name,sha256=h(p),body_words=count(body))
    if p.name in newby:
        n=newby[p.name]
        entry.update(original_study_words=count(n['body']),kind='study',source_ids=n['ids'],evidence='original proposed procedure; source-body reading; two stills only for study 22; no implementation test',session='002')
    elif not entry:
        entry.update(original_study_words=0,kind='support')
    if p.name=='Session 002 evidence.md':entry.update(original_study_words=0,kind='support',source_ids=list(S),session='002')
    entries.append(entry)
seen=set();pending=['INDEX.md']
while pending:
    n=pending.pop()
    if n in seen:continue
    seen.add(n);pending.extend(edges.get(n,[]))
for p in L.glob('*.md'):
    if p.name not in seen:errors.append({'file':p.name,'error':'not reachable from index'})
changed_prior=[n for n,sha in prior.items() if h(L/n)!=sha and n!='INDEX.md']
if changed_prior:errors.append({'error':'prior prose changed','files':changed_prior})
manifest=dict(oldmanifest)
manifest.update(generated_utc=now,studies=sum(e.get('kind')=='study' for e in entries),markdown_count=len(entries),body_words=sum(e['body_words'] for e in entries),study_body_words=sum(e['body_words'] for e in entries if e.get('kind')=='study'),original_study_words=sum(e.get('original_study_words',0) for e in entries),entries=entries)
manifest['session002']={'new_studies':len(notes),'new_original_study_words':sum(count(n['body']) for n in notes),'fresh_sources':8,'new_stills':2,'prior_markdown_preserved_except_index':not changed_prior}
(L/'manifest.json').write_text(json.dumps(manifest,indent=2,ensure_ascii=False),encoding='utf-8')
validation=dict(generated_utc=now,markdown_count=len(entries),studies=manifest['studies'],all_local_links_resolve=not any(e['error']=='missing target' for e in errors),metadata_and_related_valid=not any(e['error'] in ['metadata','Related missing'] for e in errors),index_reachability=len(seen),prior_prose_changed=changed_prior,errors=errors)
(L/'validation.json').write_text(json.dumps(validation,indent=2,ensure_ascii=False),encoding='utf-8')
(R/'session002-validation.json').write_text(json.dumps(validation,indent=2,ensure_ascii=False),encoding='utf-8')
media=[]
for f,url in [('ASC-Onward-layout.jpg','https://theasc.com/wp-content/uploads/2026/04/Onward_10.jpg'),('ASC-Onward-final.jpg','https://theasc.com/wp-content/uploads/2026/04/Onward_8.jpg')]:
    p=L/'Media'/f
    media.append(dict(path='Media/'+f,source_url=url,source_page=S['S17']['url'],sha256=h(p),bytes=p.stat().st_size,evidence='single still visually inspected; not confirmed frame-matched; no playback'))
receipt=dict(session='002',agent_start_utc=START,receipt_generated_utc=now,session_end_utc=None,sources=sources,media=media,new_studies=[dict(path=n['name']+'.md',words=count(n['body']),sha256=h(L/(n['name']+'.md')),source_ids=n['ids']) for n in notes],limits=['No continuous video viewing','No audio review','No live edits','No implemented experiments','No exact lens measurement from stills'],validation=validation)
(R/'session002-sources.json').write_text(json.dumps(receipt,indent=2,ensure_ascii=False),encoding='utf-8')
print(json.dumps({'new_studies':len(notes),'new_words':sum(count(n['body']) for n in notes),'total_studies':manifest['studies'],'total_original_words':manifest['original_study_words'],'markdown':len(entries),'errors':errors,'prior_prose_changed':changed_prior},indent=2))
