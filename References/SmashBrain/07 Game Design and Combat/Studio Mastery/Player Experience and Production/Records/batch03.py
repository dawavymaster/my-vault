from author import add

add(9,'Build a UI grammar around decisions rather than borders',['S07'],r'''
## Evidence boundary

Housemarque UX director Johannes Koski describes Returnal's interface as a gameplay-first system: important information belongs near attention, less urgent information can sit farther out, and hierarchy was iterated alongside the game's visual identity. The article also describes accessibility settings with previews. This is a primary text study, not a visual inspection of the game or a Roblox performance result. [Primary interview](https://blog.playstation.com/2021/05/11/unpacking-returnals-ux-design-gameplay-first-ui-retro-futuristic-tech-and-accessibility/).

## Original production problem

A screen can look consistent because every object sits inside the same rounded outlined box, yet leave the player unsure what matters. The current owner explicitly rejects generic thin-outline rounded cards, pills and corner glints. Theme089/Inked Steel remains the approved direction. The practical task is therefore to establish a hierarchy from information and behavior while respecting that art direction, not to decorate every rectangle with more effects.

Start with a decision map rather than a screenshot mood board. For each state, record what the player must decide, what evidence supports the decision, and what can wait. In active combat, actionable readiness, immediate danger and current targeting may matter more than account progression. In a character selection screen, identity, availability and selection confirmation may matter more than momentary combat statistics. These are proposed categories; inspect the existing screen before deciding which signals actually belong there.

Separate persistent state from change notification. A cooldown readout may continuously describe a state; a restrained ready cue may announce the transition. Rendering both at maximum emphasis for the entire match destroys that distinction. Similarly, an unavailable action needs a reason when the player requests it, but it does not necessarily need a permanent explanatory paragraph in the center of combat.

## A controlled composition experiment

Prepare three layouts containing exactly the same information and the approved typography sizes. Vary placement, grouping, negative space, value contrast and emphasis timing. Do not add a fashionable border system as a substitute for these decisions. Keep the existing ability-card X/C/V/G/Q text sizes protected. Record what differs, so a reviewer can connect a comprehension result to a real design change.

Give a participant one concrete question at a time: identify the usable ability; identify whether a selection succeeded; explain why an action cannot be used; recover from opening the wrong panel. Use the real interaction context when available. An isolated still can test discoverability but cannot establish whether the information competes with motion during combat. Record the viewing condition, device, coaching and wrong answers instead of collapsing them into a vague beauty score.

Then test a high-demand state with several simultaneous changes. Inspect whether the same critical information remains discoverable. Add one transition at a time to find the first source of confusion. If the player can find an ability only while nothing else is happening, the quiet-screen result is insufficient.

The approved voice-line subtitle treatment is plain white text with no background. Do not quietly replace that with a panel because an external game uses one. If readability is weak, document the scene and investigate permitted placement, timing or other approved presentation choices; an unresolved conflict must remain visible rather than becoming an unauthorized redesign.

## Failure signatures and acceptance

- **Uniform emphasis:** every label is bright, animated or outlined; no clear first read emerges. Remove competing emphasis before adding another highlight.
- **State ambiguity:** selected, hovered, focused and unavailable items appear interchangeable. Define each state's meaning and inspect transitions using mouse, controller and touch where supported.
- **Decoration-driven approval:** reviewers praise polish but cannot answer the screen's decision questions. Return to the decision map.
- **Screenshot-only confidence:** a static comparison passes while moving gameplay hides readiness cues. Require a contextual review before accepting the combat interface.

Pass the composition stage when reviewers can explain the hierarchy, identify the active state without coaching, and trace each prominent element to a player decision. Fail if the proposed design violates the owner's UI constraints, silently changes protected text sizes, or claims accessibility or playability from a still alone. No user study or implementation has been performed for this note.

## Compact Claude review prompt

“Read the current UI constraints and inspect the actual screen. List its three most important decisions, map each visible element to a decision, and identify competing emphasis. Propose the smallest revision inside Theme089/Inked Steel. Preserve protected text sizes and plain white subtitles without a background. Supply state-transition checks and a contextual comprehension experiment; distinguish a proposed result from an observed one.”
''',[1,7,10,11,12])

add(10,'Give important sounds a job and a concurrency budget',['S10'],r'''
## Evidence boundary

In a PlayStation interview, Housemarque's audio team discusses helping the player track threats outside the view and reducing background detail during combat. Capcom discusses how unseen sounds contribute to horror. Their examples concern specific shipped games and PS5 audio technology. This note reads their account; it does not evaluate those mixes by listening and does not establish an equivalent Roblox feature. [Primary developer interview](https://blog.playstation.com/2021/05/10/ps5s-3d-audio-returnal-resident-evil-village-creators-detail-tempest-implementation/).

## Original production problem

Adding more individually impressive sounds can make a fight less understandable. A cue needs a job: confirm an input, communicate an outcome, warn of a threat, describe location, express a character, or sustain atmosphere. Several cues can share a sound, but the intended job must be explicit. Otherwise loudness becomes a general-purpose substitute for design.

Build a cue inventory for one hypothetical combat exchange before making a global audio pass. Record the trigger, intended listener, information conveyed, duration, priority, positional relevance and competing cues. An attack windup, impact, hit confirmation, voice line and reward notification may all occur within a short interval. Their priority cannot be decided independently. An offscreen threat may deserve attention while a cosmetic reward can wait, but the actual rule needs a designed scenario and review.

The owner's rejection of the obnoxious Battle Beast hit sound is a concrete constraint. It should not be rationalized away as character intensity. The response is to identify the objection in context—repetition, harshness, duration, relative level or mismatch—then compare alternatives. Do not claim the reason is known without listening or asking the owner through the parent workflow. This study has not inspected that asset.

## Proposed concurrency fixture

Create a reproducible event timeline in a test environment, not the live game. Begin with a single attacker and one listener. Add an offscreen attacker, ambient sound, ability effect and voice line in separate steps. Keep the timeline constant between revisions. Capture the event log and listening condition so an apparent improvement is not merely a different encounter.

Ask the listener which event occurred, which direction mattered, and which action they would take. Also ask what they could not distinguish. Compare these answers with the intended information, not with whether the sound felt expensive. If the impact is recognizable but the threatening windup vanishes, the mix communicates the outcome after the opportunity to respond has passed.

Repeat at a comfortable lower listening level and with the relevant output devices available to the project. This is a proposal, not evidence that every device will work. A cue that depends on a subtle frequency detail may fail under ordinary listening conditions. Conversely, aggressively making every cue cut through can be tiring. Inspect repeated exchanges over a meaningful session rather than approving a single isolated playback.

Treat visual and textual alternatives as a separate design responsibility. A player should not need to infer a critical competitive event from a voice line they cannot hear. Specify which information must also appear through approved visual feedback. Do not add unapproved subtitle panels: voice-line subtitles remain plain white text with no background. Information equivalence does not require identical presentation.

## Failure signatures and diagnosis

- **Everything is urgent:** overlapping cues compete at the same intensity. Revisit priority and concurrency rules before replacing all assets.
- **Identity overwhelms function:** a recognizable character phrase masks the actual threat. Review timing and the cue's information job.
- **Too much aftermath:** long impact tails obscure the next windup. Test successive exchanges, not isolated attacks.
- **Direction without meaning:** a sound localizes clearly but players cannot identify the event. Separate recognition from spatial interpretation.
- **Quiet success only:** comprehension collapses once another ability begins. The single-event review is not acceptance evidence.

Accept a candidate only when its intended information survives the defined concurrency cases, the owner-specific objection is addressed, and the report identifies what was actually heard. Fail any report that claims audio quality from a waveform, a filename or this article alone. Spatial implementation, mix behavior and performance require their own measured checks.

## Compact Claude review prompt

“For this encounter, assign each sound an information job and priority. Propose a repeatable concurrency timeline, identify likely masking pairs, and describe how a player receives essential information without hearing the cue. Preserve current subtitle and owner audio preferences. Do not claim listening, positional accuracy or Roblox runtime support without evidence. Return the smallest mix experiment and its pass/fail questions.”
''',[1,4,9,11,12])

add(11,'Preserve essential information across access needs and game modes',['S09'],r'''
## Evidence boundary

Naughty Dog's accessibility feature account describes configurable presets, control options, motion adjustments, alternative cues and an audio cue glossary for The Last of Us Part II. The game also offers single-player assistance settings. That is evidence of a deliberate configuration and explanation workflow, not evidence that each feature transfers unchanged to a competitive Roblox arena. No embedded footage or audio was reviewed. [Primary feature account](https://www.naughtydog.com/blog/the_last_of_us_part_ii_accessibility_features_detailed).

## Original design task

Accessibility work starts with the information or action a player needs, not a list of impressive settings. Identify the task, the barrier, the proposed alternative and any interaction with competition. A player may need to recognize readiness, locate a threat, understand dialogue, hold an input or tolerate camera motion. These are different problems and should not be grouped into a single “accessible mode” without explanation.

For every essential signal, write its meaning in plain language. “Danger approaching from the left” is meaning; “red edge flash” is one implementation. This distinction makes it possible to evaluate another presentation without accidentally removing the information. Check whether the alternative arrives at a useful time and carries enough specificity. A generic alert that says something happened is not equivalent to a cue that enables a timely response.

Separate access changes from difficulty changes and competitive advantages. A solo game's optional assistance is not an automatic model for a shared arena. If an alternative changes target acquisition, reveals otherwise hidden information or automates a tactical decision, flag the competitive consequence for a separate design review. Do not reject accessibility on that basis; investigate a representation that preserves the relevant information contract.

## A concrete review exercise

Take one hypothetical ability-ready cue and one incoming-threat cue. Write the exact information each provides under ordinary play. Review the existing visual, audible and textual channels, then propose alternatives only where a barrier is identified. The experiment is to compare task completion and comprehension under the selected conditions, not to simulate every disability or claim universal coverage.

Include a short learnable explanation of unfamiliar cues. A glossary or safe preview can help a player connect a signal to its meaning before high-pressure play. Test whether the explanation transfers to the actual encounter. Reading the label correctly in settings does not prove the player can distinguish the signal among effects during a match.

Test settings as a flow: find the option, understand its effect, preview or try it, return to play, and recover if it was not helpful. Preserve a route back to a usable state. Record input method, display and audio conditions, the participant's volunteered needs, and any researcher help. Do not turn a small convenience sample into a claim that the entire game is accessible.

The current Batman glide contract is hold Space, release to end, with no grapple-release flip. A general article about hold/toggle options does not authorize changing that behavior. Likewise, the owner's voice-line subtitles remain plain white text with no background; a source's background options do not override that request. Record a potential conflict as a design question with evidence, rather than silently changing an approved contract.

## Failure signatures and review gates

- **Checkbox completion:** a feature exists but the player cannot find or understand it. Review the configuration journey.
- **Late equivalence:** an alternative cue appears after the useful response window. Inspect timing, not merely presence.
- **Information asymmetry:** an option exposes more tactical information than intended. Review the shared information contract before release.
- **One-size preset:** a preset bundles helpful and harmful changes with no understandable adjustment path. Test the actual combinations.
- **Proxy certainty:** a developer briefly tries a setting and claims it proves another group's experience. Seek appropriate participant evidence and report limitations.

Pass a proposal when the task and barrier are explicit, the alternative preserves necessary meaning, conflicts are identified, and the test plan can reveal failure. Release acceptance requires actual implementation and relevant player evaluation; neither occurred here. A useful report should be comfortable saying “not evaluated” rather than substituting a broad compliance label.

## Compact Claude review prompt

“Identify essential information and actions in this flow. For each observed barrier, propose an alternative, explain information and timing equivalence, and flag competitive consequences separately. Preserve approved controls and presentation unless explicitly changed. Write a settings-discovery and transfer test with honest participant limitations. Distinguish source precedent, proposed adaptation and measured evidence.”
''',[2,7,9,10,12])

add(12,'Accept art and animation through comparable evidence',['S05','S03'],r'''
## Evidence boundary

Team Asobi's interview connects art and animation to gameplay that has already been explored through prototypes and iteration. Riot's Sett development account also shows character design being revised around how the kit works and reads. These are production precedents for coordinated iteration, not a formula that certifies another project's quality. [Team Asobi interview](https://blog.playstation.com/2024/09/09/astro-bot-how-team-asobi-created-a-unified-vision-for-fun/) and [Sett development account](https://www.leagueoflegends.com/en-sg/news/dev/champion-insights-sett/).

## Original acceptance method

“Make it professional” is too weak to guide a revision because it does not say which evidence would change the decision. A useful acceptance brief identifies the intended player experience, the reference features that matter, the current constraints, and the viewing conditions. It also names the artifact being reviewed: a pose, motion take, material pass, playable move or delivered export. Approval of one is not approval of all the others.

Use independent gates for reference fidelity, motion, gameplay readability, behavior and delivery cost. Do not average them into one attractive score. Strong materials cannot compensate for the wrong movement; a smooth render cannot compensate for a broken in-game transition. A gate can be explicitly out of scope at an early stage, but it cannot disappear from final acceptance.

## A worked revision brief

The owner's Spider-Man X correction is specific: a high jump and spin into a super haymaker, not a low lunge. The desired motion includes whole-body coil and unwind, overlap, elasticity, apex hang and a settle. The effect direction is air/force and dust, not fire. This is an existing acceptance constraint, not a newly implemented change or a claim that a current clip was inspected here.

For a review, first inspect the actual reference and candidate from comparable viewpoints. Mark the action's start, rise, apex, strike and recovery. Ask whether the candidate preserves the required action structure before debating secondary detail. If it is still a low lunge, adjusting fingerless R6 hands or adding sparks cannot solve the primary failure. Record the mismatch with a timestamp or frame range only after viewing the relevant material.

Next inspect motion continuity using real playback. Look for abrupt ownership changes, planted feet sliding, unexplained root velocity, direction reversals and missing recovery. A still can reveal pose or silhouette problems but cannot prove smooth timing. R6 uses rigid limbs; do not invent knees or elbows to make a review pass. Preserve the approved locomotion baseline and the current scoped combat exceptions when proposing entry and exit tests.

Finally examine delivered behavior and presentation in the intended environment. Authoring software playback, export inspection and Roblox playback are separate evidence modes. A successful Blender render is not proof of an Eclipse handoff, and an imported clip is not proof of correct combat integration. State which boundary was actually checked.

## Art-detail review without endless polishing

For skins and models, begin with silhouette, proportions, recognizable costume structure and intended viewing distance. Add shading, seams and material distinctions that support those features; do not hide inaccurate anatomy inside a bulky block shell. Female heroes retain the approved blocky R6 body. Hair must use actual high-quality catalog or UGC hair, never modeled hair. Skin-specific props must follow their own scope, such as the OG Captain America heater shield requirement rather than applying one shield rule to every skin.

Freeze an accepted stage before revising the next one. If the silhouette is approved, a material iteration should preserve it unless evidence justifies reopening that decision. Keep a short revision record: problem, evidence, change, preserved features and result. This prevents an assistant from “improving” the entire asset every time and losing previously approved work.

## Failure signatures and pass/fail review

- **Moving target:** the reviewer changes the desired action after each pass. Reconcile the brief before more production.
- **Detail camouflage:** texture or effects increase while the main motion remains wrong. Return to the failed gate.
- **Uncomparable evidence:** different framing, speed or lighting conceals the mismatch. Capture controlled comparisons.
- **Stage confusion:** a pose render is presented as tested animation. Correct the evidence label.
- **Revision regression:** a fix removes an accepted feature. Include preservation checks in the revision brief.

Pass a stage when its named criteria are supported by comparable evidence and unresolved gates remain explicit. Fail a claim of perfection or studio-level mastery without observable work. No asset, animation or implementation was tested for this note.

## Compact Claude review prompt

“Read current preferences and inspect the reference plus candidate. Identify the first failed gate: fidelity, motion, readability, behavior or delivery. Cite visible evidence only where actually observed. Propose one bounded revision, list accepted features to preserve, and define a comparable review capture. Do not compensate for wrong action structure with more effects or details.”
''',[1,3,5,9,10,11])
