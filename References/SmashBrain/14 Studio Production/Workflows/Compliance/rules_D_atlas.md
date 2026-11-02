# Rules D: Cinematic VFX Atlas (2026-10-15 campaign, notes dated 2026-10-16)

Distilled from `SmashBrain/90 Research Archive/Campaigns/Cinematic VFX Atlas 2026-10-15/`. All source paths below are relative to that folder.
Scope: INDEX, VFX and AI (41 notes), Cutscene direction (41), Cutscene motion studies (17 notes, written only), Visual studies (11), Character motion evidence (4, written only).

Check types: **data** = cutscene data (keyframes, beat/marker tables, camera tracks); **code** = module code (Luau effect/camera/cleanup modules); **frame** = Studio frame captures or normal-speed playback.
Duplicates are merged; the merged sources are all listed. `Hero:` marks rules that name a specific hero.
Caveat from the atlas itself: these notes are researched proposals, not tested implementations. Source timings came from sampled stills and must not be copied as frame-exact values.

---

## Global / owner constraints

1. **D-001** · CLEANUP · No cinematic visual (decorative tail, reaction pose, camera effect, vortex, pressure front, binding wrap) may create stun, knockdown, anchoring, carrying, tethering or input suppression outside an approved G action, and approved locomotion, Theme089/Inked Steel UI and RMB camera behaviour stay unchanged.
   Check (code): grep the cutscene/VFX modules for Anchored, constraint, WalkSpeed/JumpPower, ContextActionService or input sinks set on non-G paths; (frame) the target can move during non-G effects.
   Source: INDEX.md; VFX and AI/INDEX.md; Cutscene direction/INDEX.md; Cutscene motion studies/INDEX.md; Character motion evidence/INDEX.md; repeated in nearly every note.

## Premise, structure and escalation

2. **D-002** · TIMING · Every ultimate has a one-sentence premise (actor + verb + obstacle + decisive change), and each beat maps to a visible verb, so shuffling the shots changes the meaning.
   Check (data): the beat table has a premise line and a verb on each beat. (frame) Watch it with no sound: a reviewer can state the hero's intent.
   Source: Cutscene direction/An ultimate premise expressed as a dramatic verb.md

3. **D-003** · TIMING · Each escalation beat advances at least one axis (reach, number of coordinated elements, specificity of the solution, consequence) and keeps at least one anchor from the previous beat. "Bigger and brighter" alone is not escalation.
   Check (data): there is a before/after state card per beat. (frame) Removing a beat loses meaning, not just duration.
   Source: Cutscene direction/Escalation through changed problems rather than larger explosions.md; Cutscene direction/A novelty budget for repeated casts.md

4. **D-004** · TIMING · A long (about 40 s) ultimate fills its duration with distinct chapters (commitment, developing strategy, change of scale or location, resolution). Padding with orbit cameras, slowed punches, long idle poses or longer target immobilisation is not allowed.
   Check (data): chapter boundaries exist in the timeline, and no idle hold is longer than needed to read the new fact. (frame) Two cuts compared for attention drop.
   Hero: Spider-Man, Superman, Batman (the owner asked for ~40 s reworks; no shared shot recipe).
   Source: Cutscene direction/Structuring a forty-second ultimate without forty seconds of waiting.md

5. **D-005** · TIMING · Action density is measured as meaningful events (commit, receiver response, redirect, new power relation), not cuts per second. There are no stretches with several cuts and no new event, and no single elaborate orbit that repeats one attack.
   Check (data): overlay the event track and cut track and flag gaps. (frame) After one viewing, a reviewer can recount the event order.
   Source: Cutscene direction/Action density is different from cutting faster.md

6. **D-006** · CAMERA · The ending image is designed first. It is the strongest composition in the sequence, shows the consequence (not just an emblem), and the hero is not hidden by their own largest effect. No stronger image may appear before the finale.
   Check (frame): put the unlabeled silhouette strip of major beats in front of a reviewer; they should pick the designated ending as the culmination.
   Source: Cutscene direction/Design the ending image before the middle spectacle.md; Cutscene direction/A color crescendo that leaves room for the final image.md

7. **D-007** · CAMERA · A large reveal uses a clue ladder: a directional clue, then a distinctive silhouette, then the function. Each step adds a new fact, and the brightest cue is always on screen when the silhouette appears.
   Check (data): there is a reveal ladder in the shot list. (frame) No bright cue happens offscreen at the reveal.
   Source: Cutscene direction/Reveal a power through consequences before full exposure.md

8. **D-008** · TIMING · A payoff element shares shape, placement, direction or gesture with a setup that was visibly on screen earlier, inside an active beat (not a tutorial pause).
   Check (data): the setup and payoff frames are paired in the shot list.
   Source: Cutscene direction/A visual setup that earns its later payoff.md

9. **D-009** · ANIM · The hero's status/control is told through posture, head turn, weight shift and timing, not facial microdetail that blocky Roblox avatars cannot show. Body orientation is the primary "recognition" cue.
   Check (frame): view at gameplay screen size with the face unreadable; the change of control must still be clear.
   Source: Cutscene direction/Status changes that make a powerful hero interesting.md; Cutscene direction/Reveal a power through consequences before full exposure.md; Cutscene direction/Reaction shots that change the meaning of the next action.md

10. **D-010** · ANIM · Power choices express a version-specific character intention: protect, collect, intercept and so on. Heroes must not share the same launch/orbit/beam/landing pattern, and identity must survive neutral materials with no emblem.
   Check (frame): watch a silhouette-only pass beside two neighbouring heroes; they must be distinguishable without colour.
   Source: Cutscene direction/Power choices that reveal character without inventing canon.md

11. **D-011** · TIMING · Humour, if used, sits before commitment or after the consequence, never at the contact. It must be removable without breaking the hit timing.
   Check (data): a protected contact interval is marked, and no comic hold falls inside it.
   Source: Cutscene direction/Humor and surprise without deflating the decisive hit.md

## Hero-specific direction

12. **D-012** · TIMING · The Flash final punch is never slowed. Culmination comes from a distinct path, body commitment or environmental consequence, not from the biggest particle count. Barrage strikes vary in function, and no slow floating wind-up follows the flurry.
   Check (data): the final-punch duration is no longer than the owner's fast reference, and no added hit-stop. (frame) A viewer can identify the last contact.
   Hero: Flash.
   Source: Cutscene direction/A fast final punch that still reads as the culmination.md; Cutscene direction/Action density is different from cutting faster.md

13. **D-013** · CAMERA · In the Earth-to-run transition, the planetary trail's tangent and screen direction match the incoming runner's direction. The runner is already mid-gait in the approved sprint (never stationary, then starting). The cut is not hidden by a flash alone.
   Check (frame): loop the last global frames and the first local frames with bloom off. (data) The gait phase at transition is recorded.
   Hero: Flash.
   Source: Cutscene direction/Earth-to-run transitions with a continuous Flash trail.md; Cutscene direction/Match cuts that preserve motion instead of only shape.md

14. **D-014** · ANIM · The Green Lantern giant construct dragon (not the superseded titan) performs the decisive final action: the head leads, and the dragon visibly causes the result. The hero stays visible as a scale anchor, and the dragon does not clip the Corps formation.
   Check (frame): the final camera path shows where the decisive action happens. (data) There is a clearance envelope against the Corps and camera paths.
   Hero: Green Lantern.
   Source: Cutscene direction/A giant construct dragon must perform the finale.md; Cutscene direction/Escalation through changed problems rather than larger explosions.md; INDEX.md

15. **D-015** · ANIM · Each Corps member travels: origin, approach direction, lean, deceleration, controlled turn, settle. Arrivals are staggered and overlap the main action. There are no instant snaps into formation and no identical mirrored curves.
   Check (data): per-actor position tracks have no per-frame jump beyond travel speed and include lean/settle keys. (frame) Top-down plus shot view.
   Hero: Green Lantern.
   Source: Cutscene direction/Believable Corps arrivals instead of instant formation snaps.md; Cutscene direction/Design the ending image before the middle spectacle.md; INDEX.md

16. **D-016** · TIMING · The battery charge has distinct phases (connection, accumulation, release decision, delivery), each with its own visual job. The dragon is not fully powered before the battery activates, and no release effect fires before the hero's commitment gesture. The layers do not all pulse together.
   Check (data): the phase markers are in order relative to the gesture key. (frame) With all glow off, the power route as a line still shows source, receiver and release.
   Hero: Green Lantern.
   Source: Cutscene direction/Battery charging as visible causality rather than a pause.md

17. **D-017** · VFX · Mogo actively attacks with a source-path-result structure: the origin is established before the hit, direction is kept across scale changes, and the consequence feeds the next beat. Mogo's beat is not the climax and reads differently from the dragon beat.
   Check (frame): the origin is visible before impact, and the endpoint is not lost in surrounding green glare.
   Hero: Green Lantern (Mogo).
   Source: Cutscene direction/Mogo must cause an observable change in the scene.md; INDEX.md

18. **D-018** · VFX · Construct sequences read as a sentence. Each construct has a verb and keeps a feature (handle, spine, edge) through the transformation. Forms do not dissolve into a bright ball between shapes, and successive constructs do not swing from the same direction at the same tempo.
   Check (frame): name each function from monochrome silhouettes. (data) There is a construct grammar sheet.
   Hero: Green Lantern.
   Source: Cutscene direction/Construct choreography as a sentence of useful transformations.md

19. **D-019** · ANIM · A Larfleeze cinematic (candidate only) is built on possession: inward collection and guarding, not a recoloured Green Lantern formation or beam. Its construct outline differs from Green Lantern's mechanical construct language. No inventory theft, tether or control denial is allowed. Larfleeze motion is still unreviewed, so no timing claims.
   Check (frame): a greyscale side-by-side with Green Lantern stays distinguishable.
   Hero: Larfleeze, Green Lantern.
   Source: Cutscene direction/A Larfleeze candidate cinematic organized around possession.md; Character motion evidence/Larfleeze reference gap and version-safe next study.md

20. **D-020** · ANIM · Web swings show line, anchor and body arc agreeing. The anchor is never silently moved and persists in closer shots, and release has visible body preparation. The approved gameplay grapple stays unchanged.
   Check (frame): run a diagnostic anchor-marker pass, then remove the marker and check the release direction against the next attack vector.
   Hero: Spider-Man.
   Source: Cutscene direction/Web-swing staging starts with an anchor the viewer can infer.md

21. **D-021** · ANIM · For a dominant-character exchange, the attacker spends a large silhouette change while the dominant receiver shows compact, restrained reactions. An intention pose comes before the burst and a settled pose after it.
   Check (frame): compare silhouette change per exchange.
   Hero: Omni-Man (candidate only).
   Source: Character motion evidence/Omni-Man animated performance from inspected frames.md; Character motion evidence/Omni-Man cinematic production brief from animation.md

22. **D-022** · VFX · Doctor Fate magic uses three distinct scales: a hand-sized circle, a body-sized layered region, and an oversized emblem reserved for an approved cinematic moment. It is not one generic gold preset, and the blue/violet uses are kept.
   Check (frame): each scale appears in its own move context.
   Hero: Doctor Fate (candidate).
   Source: Visual studies/Doctor Fate - gesture symbol and dimensional layering.md

## Animation: bodies, contact and receivers

23. **D-023** · ANIM · The receiver has an intelligible response every beat (track, brace, redirect, protect), faces the threat, and never starts recoil before the visible contact frame.
   Check (data): the receiver recoil key is no earlier than the contact marker. (frame) A receiver-only muted pass lets a reviewer infer attack direction.
   Source: Cutscene direction/Preserving the opponent as a believable participant.md; Cutscene direction/Reaction shots that change the meaning of the next action.md

24. **D-024** · ANIM · Aerial exchanges use one shared action frame. A carried target has an explicit grip relation, a struck target transitions from incoming momentum to recoil, and the receiver's velocity never changes before the grip releases.
   Check (frame): a diagnostic side view shows no interpenetration or contact miss. (data) Grip/release markers are present.
   Source: Cutscene direction/Aerial exchanges need a shared body-space contract.md

25. **D-025** · ANIM · Moving bodies never translate in a rigid standing pose. Flight, swing, dash and arrival carry lean, banking, torso/hip connection through turns, and a settle.
   Check (frame): normal-speed playback of travel segments. (data) Rotation keys exist on torso/limbs during translation.
   Source: Cutscene direction/Believable Corps arrivals instead of instant formation snaps.md; Cutscene direction/Web-swing staging starts with an anchor the viewer can infer.md; Cutscene direction/Flight choreography built from destinations and decisions.md; Character motion evidence/Omni-Man cinematic production brief from animation.md; Visual studies/The Call - turning a small ignition into directional flight.md

26. **D-026** · ANIM · Heavy characters show weight through support changes, compression, delayed secondary settling and contact. Slow motion is not a substitute.
   Check (frame): the support foot and compression are visible at contacts. (data) Settle keys follow the main pose.
   Source: Visual studies/Honor and Glory - heavy silhouettes and shield readability.md

27. **D-027** · ANIM · Capes and cloth are authored directional shapes. They lag, fan and settle relative to the body's direction change, and they never permanently hide the shoulder line or both hands during preparation. No random per-joint noise.
   Check (frame): look at the cape silhouette at each direction change. Hide the cape, and the action must still read.
   Source: Character motion evidence/Omni-Man animated performance from inspected frames.md; Character motion evidence/Omni-Man cinematic production brief from animation.md; Cutscene motion studies/Fate - overlapping a new hand accent with an outgoing orb aftermath.md

28. **D-028** · ANIM · Hand-cast effects start from a readable hand: palm plane, thumb and at least two finger separations visible before the largest bright mass. The release is timed to the silhouette change (open hand to fist), so the energy neither hides the last open pose nor arrives as a delayed pulse after the fist.
   Check (frame): run a no-effects pose pass, then compare response before/during/after closure. (data) The release marker sits on the closure key.
   Source: Cutscene motion studies/The Hex - rotating from a reaching hand into a readable palm.md; Cutscene motion studies/The Hex - coordinating finger closure with the energy phase change.md; Visual studies/The Hex - graphic magic that follows a readable gesture.md

29. **D-029** · ANIM · Flight pose and energy envelope share one direction. The lead arm/head/torso imply direction with the trail hidden, and the envelope's brightest part sits near the lead without covering the leading anatomy.
   Check (frame): trail on vs off. A fixed-camera version still shows travel (energy should not come only from camera motion or shake).
   Source: Cutscene motion studies/The Call - aligning the recovered body with the flight envelope.md; Visual studies/The Call - turning a small ignition into directional flight.md

30. **D-030** · ANIM · Flight choreography has a destination and decision points (sees opening, commits turn, passes obstacle). The flyer never overshoots the target and reverses abruptly to recover the planned hit.
   Check (data): an overhead path diagram with decision points. (frame) A reviewer can point to the destination before each turn.
   Source: Cutscene direction/Flight choreography built from destinations and decisions.md

## Camera and editing

31. **D-031** · CAMERA · Every cut has a stated purpose: answer a question, reveal a consequence, transfer attention. Shots that only repeat "this is powerful" are removed.
   Check (data): there is a cut-purpose ledger (outgoing question, incoming answer, kept spatial anchor). (frame) Without music, a removed shot loses nothing.
   Source: Cutscene direction/Cut when the action changes the viewers question.md

32. **D-032** · CAMERA · Match cuts and transitions preserve two or three motion properties (screen position of the focal point, movement direction, apparent speed). They never reverse motion unintentionally, and a flash must not cover a mismatch.
   Check (frame): loop the end of shot A and the start of shot B with neutral materials, and track the focal point's screen path.
   Source: Cutscene direction/Match cuts that preserve motion instead of only shape.md; Cutscene direction/Earth-to-run transitions with a continuous Flash trail.md

33. **D-033** · CAMERA · Occlusion wipes come from a scene actor (wing, cape, building) with a visible source and path. They must not hide arbitrary relocation, and they must fully cover the frame at every supported aspect ratio.
   Check (frame): view with the cut removed; mobile/narrow capture shows no exposed corner. (data) There is a hard-cut fallback.
   Source: Cutscene direction/Occlusion wipes that belong to the choreography.md

34. **D-034** · CAMERA · Impacts are composed in screen space: approach vector, contact point, receiving mass and exit direction are all distinguishable just before contact. The camera has already established the contact region before the strike arrives.
   Check (frame): before/contact/after frames from the final camera. (data) The camera settles on the contact region before the contact marker.
   Source: Cutscene direction/Compose the impact in screen space before adding shock.md; Cutscene direction/A shared beat contract for camera animation audio and VFX.md

35. **D-035** · CAMERA · Camera shake is a separate, directional response to a specific force (direction, onset tied to the event, settle). The base camera path reads with shake off. Roll is not the default axis, and shake settles before the next important moment and before gameplay returns.
   Check (code): shake is a separate additive layer that can be toggled. (frame) Compare off/restrained/full with identical timing.
   Source: Cutscene direction/Camera shock that follows force instead of random noise.md; Cutscene direction/Compose the impact in screen space before adding shock.md

36. **D-036** · CAMERA · With three or more active characters, each beat has one primary actor. Supporting actors never begin a new attention-grabbing action during the primary actor's decisive moment, and full synchronisation is used only when coordination is the point.
   Check (data): there is a role/time matrix, and no supporting key overlaps the primary contact window.
   Source: Cutscene direction/An attention schedule for three or more active characters.md

37. **D-037** · CAMERA · Fast sequences budget at least one shared wide orientation view showing both actors' relative height and separation. Close-to-wide scale changes keep a followable anchor (hero, prop, route, landmark).
   Check (frame): in the wide shot, a reviewer can point to attacker, receiver and outgoing direction.
   Source: Character motion evidence/Omni-Man animated performance from inspected frames.md; Character motion evidence/Omni-Man cinematic production brief from animation.md; Visual studies/The Witcher 4 tech demo - visual continuity across world scales.md; Visual studies/Welcome to Noxus - alternate action and political staging.md

38. **D-038** · CAMERA · When an effect manifests away from the casting hand (for example from the ground), a wide view connects the hand intent to the emission region. Intent, origin and affected region are labelled separately so the origin never seems to teleport.
   Check (frame): with the wide view removed and then restored, a reviewer says where the spell begins.
   Source: Cutscene motion studies/Still Here - a hand gesture can own an effect that starts at the ground.md

39. **D-039** · CAMERA · Before a large launch flare, establish a compact source with dark surroundings and a ground landmark so the location reads. The flare must never detach from the ground or slide away from the actor.
   Check (frame): the launch location is identifiable before the flight stage.
   Source: Cutscene motion studies/The Call - maintaining a launch location before the large flare.md; Visual studies/The Call - turning a small ignition into directional flight.md

40. **D-040** · CAMERA · The receiver shot shows the target limb before the incoming connection. The connection points at a reserved clear region, the face and chest/costume accent stay uncovered, and the travelling component fades once the local result reads.
   Check (frame): before-overlap, overlap and local-result frames; mask the face and the result must still read.
   Source: Cutscene motion studies/Still Here - locating the encounter across the receiver cut.md; Cutscene motion studies/Still Here - preserving the receiving pose while purple detail changes scale.md

41. **D-041** · CAMERA · Every shot keeps its essential information (acting hand, target relation, construct silhouette, next direction) readable at supported narrow/mobile viewports, and no unfinished world edge appears.
   Check (frame): side-by-side captures at the same event time across viewport shapes.
   Source: Cutscene direction/Mobile shot variants that preserve the same dramatic information.md

42. **D-042** · CAMERA · The last cinematic shot hands back a usable orientation: the player's facing, the nearby threat and traversable space. It does not end on a full-frame emblem or an extreme face close-up.
   Check (frame): compare the last cinematic frame with the first gameplay frame and the first player action after return.
   Source: Cutscene direction/Return to gameplay with an orientation the player can use.md; Character motion evidence/Omni-Man cinematic production brief from animation.md; Cutscene motion studies/The Hex - ending the hand glow before all aftermath disappears.md

## Timing and synchronisation

43. **D-043** · TIMING · One shared beat contract (preparation, commitment, contact, accepted result, release, recovery) drives camera, animation, audio and VFX on a common time base (animation markers / GetMarkerReachedSignal or elapsed time, not separate frame counters). Intentional lead/lag offsets are recorded, and VFX never announces a confirmed hit early.
   Check (data): there is a beat table, and the tracks reference the same event IDs. (code) Callbacks are keyed to markers/elapsed time.
   Source: Cutscene direction/A shared beat contract for camera animation audio and VFX.md; Cutscene direction/Battery charging as visible causality rather than a pause.md

44. **D-044** · TIMING · A late cue is fixed by finding the first track that disagrees with the beat contract, separating start time from perceptual peak. Never retime the animation, or move the damage event, to suit one slow effect.
   Check (data): a discrepancy table (expected, observed, first divergence). (frame) A minimal marker version is compared with the full version.
   Source: Cutscene direction/Diagnose cue offsets by finding the first disagreement.md

45. **D-045** · TIMING · When the next attack overlaps the previous one, the outgoing aftermath is low, localized and centred on its own result. The incoming hand cue starts only once it can be found against the body, the two never merge into one cloud, and the residue never looks like an ongoing hazard.
   Check (frame): ending all old layers first vs low-residue overlap; a reviewer names the current force source.
   Source: Cutscene motion studies/Fate - transferring attention from the vertical column to the hands.md; Cutscene motion studies/Fate - overlapping a new hand accent with an outgoing orb aftermath.md

46. **D-046** · TIMING · Effect layers decay at different times. The primary hand/owner glow ends first, world-local residue finishes after with falling contrast, and residue never outlives its meaning or implies an active hazard.
   Check (data): end times are staggered per layer. (frame) Compare all-together, hand-first and residue-first.
   Source: Cutscene motion studies/The Hex - ending the hand glow before all aftermath disappears.md; Visual studies/The Hex - graphic magic that follows a readable gesture.md; VFX and AI/Material transitions from flame to smoke to ash.md

47. **D-047** · TIMING · A full-frame whiteout or abstract smear is brief and used only after the attack direction is understood. The dominant direction survives during it, a recognizable pose returns immediately after, and it never hides a meaningful contact or stands in for missing animation.
   Check (frame): normal-speed playback first, then frame-step to measure the unreadable interval.
   Source: Cutscene motion studies/The Call - treating the bright smear as a bounded readability gap.md; Visual studies/Still Here - ribbon identity and controlled brightness.md

48. **D-048** · TIMING · Charge effects lead with one variable (alignment, contraction, pulse) and stay bounded during holds. The release gesture differs visibly from a charge pulse, and release transitions from any held phase without resetting layers to frame one.
   Check (frame): release at the brightest and quietest held moments; compare the last held frame with the first release frame.
   Source: VFX and AI/Phase portraits for charging resonance.md

49. **D-049** · TIMING · Explicit units: every duration field states seconds or frames, and timings are sampled from elapsed time so playback rate does not change them.
   Check (code): manifest/config fields carry units and code converts explicitly. (data) Timing holds at different frame rates.
   Source: VFX and AI/Effect manifests with stable identifiers and explicit units.md; Cutscene direction/Believable Corps arrivals instead of instant formation snaps.md

## VFX construction

50. **D-050** · VFX · Each effect layer has one stated responsibility (departure accent, contact flash, environmental scale, residue). The owner's core outline/action survives with decorative layers disabled, and a reduced-quality tier keeps direction, contact and recovery.
   Check (code): layers are named by role and there is a quality-tier switch. (frame) Rich vs reduced comparison.
   Source: Character motion evidence/Omni-Man cinematic production brief from animation.md; Visual studies/The Hex - graphic magic that follows a readable gesture.md; VFX and AI/Constraint briefs an effect generator can execute.md

51. **D-051** · VFX · Hero identity comes from a shape/motion grammar (dominant contour, characteristic motion, edge texture, spatial organisation, ending behaviour), not hue. There is no global recolour of one package across heroes, and identity holds in neutral colour without bloom.
   Check (frame): anonymous neutral-colour clips are grouped correctly by hero.
   Source: VFX and AI/Style grammar for heroes sharing one color.md; VFX and AI/Asymmetric silhouette grammar for violent energy.md; Visual studies/The Hex - graphic magic that follows a readable gesture.md

52. **D-052** · VFX · Directional strikes use an asymmetric silhouette: a legible forward axis in a still, a few forward wedges plus one trailing mass, and a continuous large curve with detail on its border. There is no symmetric starburst for a directional hit and no equal-strength noise everywhere.
   Check (frame): the peak frame's silhouette reads direction with texture off.
   Source: VFX and AI/Asymmetric silhouette grammar for violent energy.md

53. **D-053** · VFX · Radial bursts reserve negative-space channels (hand to contact, around the target outline, between two or three asymmetric lobes), and later polish never fills those channels with sparks.
   Check (frame): front, side and target-height captures at the same phase in greyscale; source, contact and target can be pointed out.
   Source: VFX and AI/Negative space channels inside radial bursts.md; Visual studies/The Hex - graphic magic that follows a readable gesture.md

54. **D-054** · VFX · Debris and sparks come in velocity families (few heavy carriers, medium connectors, fine agitation), each with its own spread and lifetime. Not every fragment shares one speed, and fine sparks never travel past the attack's real reach.
   Check (code): separate emitters/params per family. (frame) The main force direction holds with fine particles removed.
   Source: VFX and AI/Fragment velocity families that explain force.md

55. **D-055** · VFX · Pressure waves travel across real geometry with delayed local responses as the front arrives (steps, walls, gaps). A flat ring that ignores stairs is a fail, and so is a shatter that loses the single advancing event.
   Check (frame): front progress over flat ground, a step, an edge and a wall.
   Source: VFX and AI/Traveling pressure fronts across geometry.md

56. **D-056** · VFX · Construct recoil keeps the anchor (grip, root, spine) fixed while secondary parts compress or settle. There is no balloon-like uniform scaling, and the rebound never crosses the opponent so as to read as a second hit.
   Check (frame): track anchor and contact surface positions through compression, overshoot and rest.
   Source: VFX and AI/Elastic recoil in magical constructs.md

57. **D-057** · VFX · Vortex columns vary angular phase along their height around one readable axis, with clear climb vs spin. They are not stacks of identical rotating rings and not counter-rotating chaos.
   Check (frame): orbit, side and near-axis views; release shows stored twist turning into outward motion.
   Source: VFX and AI/Torsion and release in vortex columns.md

58. **D-058** · VFX · Lightning has a hierarchy: one dominant route, a few forks and short-lived twigs, with major path identity stable. The branches do not all flicker independently every frame, and the face and hands stay clear.
   Check (frame): normal-speed playback for flicker dominance; primary-only, then staged forks.
   Source: VFX and AI/Branch hierarchy for lightning crowns.md; Visual studies/Gemini Skins - separating costume identity from active energy.md

59. **D-059** · VFX · Energy-to-body joins use a contact socket aligned to the hand/palm or surface normal (not the forearm). There is no gap on wrist turns, no camera-facing cap sliding over the target, and no oversized flash hiding the join.
   Check (frame): extreme wrist orientations and moving surfaces, with the joint shown without sparks.
   Source: VFX and AI/Energy transfer joints and contact sockets.md; Visual studies/The Hex - graphic magic that follows a readable gesture.md

60. **D-060** · VFX · Projectiles form near the casting hand (ownership), then hand off to an independent path with no positional jump at the boundary. They are not rigidly attached while the hand lowers and not detached before the gesture reads.
   Check (frame): normal-speed side and three-quarter views around the handoff time.
   Source: Cutscene motion studies/Fate - separating a projectile from its launching pose.md

61. **D-061** · VFX · A hit flash/reaction plays only on the authoritative result. A near miss has its own presentation, and the brightest contact ring sits on the correct depth side of the target (in front when contact is in front).
   Check (code): the hit VFX is triggered from the server-confirmed result, not proximity. (frame) Record a success and a near miss.
   Source: Cutscene motion studies/Fate - distinguishing near overlap from confirmed projectile contact.md; Cutscene direction/A shared beat contract for camera animation audio and VFX.md

62. **D-062** · VFX · Ribbon effects have a broad directional envelope plus internal distribution with dark gaps. They pass through distinct silhouette states (open curl, turn, elongated connection), their root never jumps, and they don't collapse edge-on or flip toward camera.
   Check (frame): fixed-camera silhouette sequence at thumbnail size; second camera for the edge-on view.
   Source: Cutscene motion studies/Still Here - tracking the open curve before the ribbon straightens.md; Visual studies/Still Here - ribbon identity and controlled brightness.md

63. **D-063** · VFX · An effect that hits several targets at different depths keeps a clear region around the foreground gesture. The nearest response never covers the gesture, and distant responses are not made brighter to compensate.
   Check (frame): nearest-only, farthest-only, then full.
   Source: Cutscene motion studies/The Hex - distributing a response without losing the foreground gesture.md

64. **D-064** · VFX · Fast-mover afterimages are sparse pose echoes at decisive silhouettes (takeoff, turn, finish). Older echoes fade in a consistent order, never as a row of equally opaque clones and never from tangled transitional poses.
   Check (frame): in a single frame a reviewer identifies the real body; in a clip, the travel direction.
   Source: VFX and AI/Afterimage poses instead of smeared bodies.md

65. **D-065** · VFX · Fire/energy endings stage material handoffs (flame, then smoke, then ash/residue) with staggered lifetimes. Smoke inherits the flame's location and direction, bright fire and opaque smoke never peak together over the contact, and residue loses contrast as it becomes harmless.
   Check (frame): a diagnostic-tinted contact sheet of family handoff, on bright and dark backgrounds.
   Source: VFX and AI/Material transitions from flame to smoke to ash.md

66. **D-066** · VFX · Dissolves are a moving frontier with a defined origin and direction, a narrow edge and an explicit final empty state. A uniform fade with a static edge is a fail, and so is a bright edge that implies continued danger.
   Check (frame): follow one landmark as the frontier reaches it.
   Source: VFX and AI/Dissolve as a moving frontier.md

67. **D-067** · VFX · Translucent shells/shields have a firm rim, a softer inner face and ground contact, are readable from inside, and respond to impacts locally (not whole-surface flashes). Protected figures behind them stay visible.
   Check (frame): camera outside, at the rim and inside, with characters on both sides; dark target against bright background.
   Source: VFX and AI/Apparent thickness in translucent energy shells.md; Visual studies/Honor and Glory - heavy silhouettes and shield readability.md

68. **D-068** · VFX · Planar sprites/flipbook explosions used for depth are stacked as complementary pieces at deliberate depths with a declared camera envelope. They are never duplicated sheets with small rotations, and they don't show floating rectangles from cinematic angles.
   Check (frame): an orbit at several distances for the same phase.
   Source: VFX and AI/Depth stacks for planar explosion illusions.md

69. **D-069** · VFX · Persistent costume accents (narrow seams, chest emblem) and temporary action energy differ in area, topology and motion. They don't share one noise texture and timing, and they don't flicker at the same frequency.
   Check (frame): greyscale, with costume and effect distinguishable.
   Source: Visual studies/Gemini Skins - separating costume identity from active energy.md; Visual studies/Still Here - ribbon identity and controlled brightness.md; Visual studies/Honor and Glory - heavy silhouettes and shield readability.md

70. **D-070** · VFX · Environmental response is cosmetic and anchored. It follows surface normals and the force direction, starts after the force arrives, is staggered primary/secondary/distant, and never implies new holes, blocked routes or collision changes. Marks are cleaned up and don't accumulate.
   Check (frame): several materials and edges. (code) Temp marks have bounded lifetime and no collision is altered.
   Source: VFX and AI/Environmental response without fabricated destruction.md; Cutscene direction/Environmental consequences that explain force and scale.md

71. **D-071** · VFX · Beams have both attachments resolved in the workspace, the texture is confirmed loaded (with an acceptable fallback, not a solid stripe), and the curvature sign convention is fixed. A beam stops implying connection once an endpoint vanishes.
   Check (code): attachment parent validation and asset preload. (frame) Move or remove each endpoint during playback.
   Source: VFX and AI/Beam compilers with endpoint and gradient validation.md

72. **D-072** · VFX · Flipbooks: OneShot spans the particle lifetime (FlipbookFramerate does not control it). The atlas frame order is verified, frames share bounds/origin, and sampling spends cells on the release rather than slow residue.
   Check (code): the flipbook mode matches the intended timing. (frame) Play at intended speed with a temporary index atlas.
   Source: VFX and AI/Flipbook temporal sampling and atlas assembly.md

## Lighting and value

73. **D-073** · LIGHT · Colour and brightness build across the sequence: peak saturation and brightness are reserved for the finale, there is no blinding white, and no layer blocks the screen. The identity colour stays recognizable while its proportion of the frame changes.
   Check (frame): sequence colour strip at thumbnail size and in greyscale; the finale reads as the most consequential.
   Source: Cutscene direction/A color crescendo that leaves room for the final image.md

74. **D-074** · LIGHT · Each beat has a protected value window (hand+face at command, contact+receiver at impact, dragon head at finale). The decisive element contrasts in value with the effect around it.
   Check (frame): greyscale and reduced size, hiding one layer at a time to find what closes the window.
   Source: Cutscene direction/A readable value window inside dense energy spectacle.md; Visual studies/Metroid Dread - small playable silhouettes and clear threat contrast.md

75. **D-075** · LIGHT · Energy cores have structure: a compact brightest peak, a coloured body and a darker separating band. The shape reads with bloom off, and the peak frame is distinctly brighter than its neighbours. Don't brighten the whole effect or change map lighting to rescue it.
   Check (frame): captures over dark, pale and mid backgrounds in colour and greyscale; peak vs adjacent frames.
   Source: VFX and AI/Luminous cores with readable internal structure.md

76. **D-076** · LIGHT · Escalation starts small and local: an eye glow, palm contour or weapon seam before any large glow. Eye/face glow keeps the nose, brow and helmet ridge readable, and bloom never joins the eyes across the face.
   Check (frame): close-up with facial landmarks visible at peak.
   Source: Cutscene motion studies/The Call - using eye exposure without flooding the close-up.md; Visual studies/The Call - turning a small ignition into directional flight.md

77. **D-077** · LIGHT · Lens/post effects (bloom, DOF, colour grading) are cinematic-only, owned and restored on exit. ColorGradingEffect is parented under Lighting, not Camera. There is no default full-screen blur, and no vital cue depends on post-processing.
   Check (code): post effects are created and destroyed by the cinematic owner with the correct parent. (frame) No grade remains after return.
   Source: VFX and AI/Lens artifacts confined to cinematic purpose.md; Cutscene direction/Return to gameplay with an orientation the player can use.md

## Cleanup, lifecycle and continuity

78. **D-078** · CLEANUP · Every cutscene/effect has an ending table for success, early cancel, mid-flight cancel, anchor/target loss and match exit. A cancelled charge never plays the confirmed-impact explosion, no victory pose plays if the target vanished, and an accepted result is not undone. Layers don't all fade slowly or pop at once.
   Check (code): cancel paths exist per boundary. (frame) Interrupt at entry, peak, travel and recovery.
   Source: VFX and AI/Interrupted effect endings as authored states.md; Cutscene direction/Cancellation must preserve what actually happened in the story.md; Cutscene direction/Preserving the opponent as a believable participant.md

79. **D-079** · CLEANUP · Camera ownership is a lease. A cancelled or older sequence releases only its own contribution (camera, shake, grading, letterbox) and never restores stale camera values over a newer owner or a respawned subject.
   Check (code): the release logic checks the current owner/subject before restoring. (frame) Overlapping cinematics and respawn tests.
   Source: Cutscene direction/Return to gameplay with an orientation the player can use.md; Cutscene direction/Cancellation must preserve what actually happened in the story.md; Cutscene direction/Camera shock that follows force instead of random noise.md

80. **D-080** · CLEANUP · All delayed callbacks, sockets, trails and pooled effects are bound to an owner plus action generation, so a stale callback from a previous cast cannot spawn, recolour, clear or attach to a new cast or respawned actor.
   Check (code): callbacks check a generation token before acting. (frame) Rapid re-activation and respawn.
   Source: VFX and AI/Trail compilers with path probes and reset fixtures.md; VFX and AI/Effect manifests with stable identifiers and explicit units.md; VFX and AI/Energy transfer joints and contact sockets.md; Cutscene direction/Diagnose cue offsets by finding the first disagreement.md

81. **D-081** · CLEANUP · Trail history is cleared on semantic discontinuities (teleport, respawn, hidden relocation behind a wipe, scale-space cut) and never just because motion slowed, so trails don't bridge the arena.
   Check (code): Trail:Clear() is called at relocation events. (frame) Sharp turn, stop, relocation and immediate reuse.
   Source: VFX and AI/Trail compilers with path probes and reset fixtures.md; Cutscene direction/Occlusion wipes that belong to the choreography.md; Cutscene direction/Earth-to-run transitions with a continuous Flash trail.md

82. **D-082** · CLEANUP · ParticleEmitter lifecycle: continuous layers have start, stop and tail policies, bursts use Emit(count) once per event ID, and Enabled/Rate are left non-emitting on cancel.
   Check (code): the cancel path disables emitters, and burst calls are guarded by event ID. (frame) Nothing emits after a cancel.
   Source: VFX and AI/ParticleEmitter compilers with bounded property contracts.md

83. **D-083** · CLEANUP · Cinematic and gameplay effects hand off continuously: source, colour relation, flow direction and current phase persist across the cut back. There is no re-activation flash or rebuild-from-nothing, and cinematic-only opaque layers are removed in normal play.
   Check (frame): the last cinematic frame beside the first gameplay frame at normal speed; an observer who never entered the cinematic.
   Source: VFX and AI/Continuity between cinematic effects and gameplay effects.md

84. **D-084** · CLEANUP · Late observers see the current beat, not replayed startup cues. Nearby non-participants keep their movement and camera.
   Check (code): the observer path reconstructs state from the current phase. (frame) Multi-client join at different phases.
   Source: Cutscene direction/Late observers should see the current beat rather than replay history.md

85. **D-085** · CLEANUP · Missing dependencies (target, supporting actor, distant scene, asset) degrade to a truthful fallback with no infinite wait, no black screen and no unseen decisive action claimed.
   Check (code): timeouts and fallback branches. (frame) Remove each dependency at each boundary.
   Source: Cutscene direction/Cancellation must preserve what actually happened in the story.md; Cutscene direction/Believable Corps arrivals instead of instant formation snaps.md; Cutscene direction/Mogo must cause an observable change in the scene.md; Cutscene direction/A visual setup that earns its later payoff.md

## Authoring process and evidence (applies to every visual candidate)

86. **D-086** · VFX (process) · Reconstruction starts from a reference evidence card: source, version, viewed interval, view mode (still / sampled / continuous) and landmarks. Implementation guesses are labelled as hypotheses, and sampled stills give no frame-exact timings.
   Check (data): a card is attached to the brief, and timings are labelled as prototype choices.
   Source: VFX and AI/Reference evidence cards before effect reconstruction.md; Cutscene motion studies/INDEX.md; Character motion evidence/Larfleeze reference gap and version-safe next study.md

87. **D-087** · VFX (process) · Review in layers at normal speed: silhouettes/blocking, then animation with the base camera, then camera polish, then VFX, then sound. Record the first layer that breaks readability, and judge animation in a no-effects pass before effects.
   Check (frame): one capture per layer from participant, opponent and spectator cameras.
   Source: Cutscene direction/A directors review that produces specific revisions.md; Visual studies/Honor and Glory - heavy silhouettes and shield readability.md; Visual studies/Warframe 1999 gameplay trailer - effect density in occupied scenes.md; Visual studies/The Hex - graphic magic that follows a readable gesture.md

88. **D-088** · VFX (process) · Iterate one variable at a time with a fixed camera, seed, timing and background. Findings are written as observation, diagnosis and one correction tied to a frame or interval. Never promote a candidate from its best still or an adjective score, keep the baseline and rejected candidates, and don't average away blocking failures.
   Check (data): a revision log with per-finding timestamps and the baseline retained.
   Source: VFX and AI/AI critique packets that separate observation from edits.md; VFX and AI/Parameter search with fixed cameras and controlled variants.md; VFX and AI/Regression galleries and evidence-based promotion.md; VFX and AI/Stable point identity for deterministic variation.md

89. **D-089** · VFX (process) · Effect briefs/manifests list purpose, source joint, phases, camera range, protected behaviour, units, stable layer IDs and a contradiction report. Generated textures/videos are concepts until alpha, bounds and runtime playback are checked.
   Check (data): manifest fields are present. (frame) Texture over several backgrounds at intended speed.
   Source: VFX and AI/Constraint briefs an effect generator can execute.md; VFX and AI/Effect manifests with stable identifiers and explicit units.md; VFX and AI/Generated concepts versus approved runtime textures.md; VFX and AI/Offline lints for effect artifact readiness.md

90. **D-090** · VFX (process) · Blender authoring: probe the installed version and sockets and fail closed. Verify the evaluated output, not operator success. Set curve cross-section/taper explicitly and avoid twist at bends, choose the resample mode (count vs length) deliberately, keep albedo bakes free of lighting, and record bake provenance in revisioned folders. Retries reuse checkpoints and never blindly re-run creation scripts that duplicate objects.
   Check (code): the Blender script logs version, sockets and created-object ownership. (frame) Wireframe/shaded check of the exported mesh.
   Source: VFX and AI/Geometry Nodes graph contracts and version probes.md; VFX and AI/Procedural cross sections and taper preservation.md; VFX and AI/Curve resampling for parameterized energy paths.md; VFX and AI/Texture pass baking without accidental lighting.md; VFX and AI/Simulation caches and baked output provenance.md; VFX and AI/Resumable authoring after failed tool calls.md

91. **D-091** · VFX (process) · VFXForge calls use only verified signatures from the installed version. Never invent or borrow APIs from other projects, and keep the art brief independent of Forge.
   Check (code): every Forge call matches the inspected module surface.
   Source: VFX and AI/VFXForge capability verification without invented commands.md

---

## Rules naming a specific hero

| Hero | Rules |
|---|---|
| Flash | D-012, D-013 (also D-032, D-081 via the Earth-to-run note) |
| Green Lantern (dragon, Corps, battery, Mogo) | D-014, D-015, D-016, D-017, D-018, D-019 |
| Larfleeze (candidate) | D-019 |
| Spider-Man | D-004, D-020 |
| Superman | D-004 |
| Batman | D-004 (D-010's note cites Batman as an example of preparation over prolonged punching) |
| Omni-Man (candidate) | D-021 (also D-027, D-037, D-042 sources) |
| Doctor Fate (candidate) | D-022 (Fate footage also underlies D-045, D-060, D-061) |
| Samus (candidate, via Metroid card) | D-074 (source only) |

## Files read

Root: `C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/90 Research Archive/Campaigns/Cinematic VFX Atlas 2026-10-15/`

- INDEX.md

VFX and AI/ (41)
- INDEX.md
- AI critique packets that separate observation from edits.md
- Afterimage poses instead of smeared bodies.md
- Apparent thickness in translucent energy shells.md
- Asymmetric silhouette grammar for violent energy.md
- Beam compilers with endpoint and gradient validation.md
- Branch hierarchy for lightning crowns.md
- Constraint briefs an effect generator can execute.md
- Continuity between cinematic effects and gameplay effects.md
- Curve resampling for parameterized energy paths.md
- Depth stacks for planar explosion illusions.md
- Dissolve as a moving frontier.md
- Effect manifests with stable identifiers and explicit units.md
- Elastic recoil in magical constructs.md
- Energy transfer joints and contact sockets.md
- Environmental response without fabricated destruction.md
- Flipbook temporal sampling and atlas assembly.md
- Fragment velocity families that explain force.md
- Generated concepts versus approved runtime textures.md
- Geometry Nodes graph contracts and version probes.md
- Interrupted effect endings as authored states.md
- Lens artifacts confined to cinematic purpose.md
- Luminous cores with readable internal structure.md
- Material transitions from flame to smoke to ash.md
- Negative space channels inside radial bursts.md
- Offline lints for effect artifact readiness.md
- Parameter search with fixed cameras and controlled variants.md
- ParticleEmitter compilers with bounded property contracts.md
- Phase portraits for charging resonance.md
- Procedural cross sections and taper preservation.md
- Reference evidence cards before effect reconstruction.md
- Regression galleries and evidence-based promotion.md
- Resumable authoring after failed tool calls.md
- Simulation caches and baked output provenance.md
- Stable point identity for deterministic variation.md
- Style grammar for heroes sharing one color.md
- Texture pass baking without accidental lighting.md
- Torsion and release in vortex columns.md
- Trail compilers with path probes and reset fixtures.md
- Traveling pressure fronts across geometry.md
- VFXForge capability verification without invented commands.md

Cutscene direction/ (41)
- INDEX.md
- A Larfleeze candidate cinematic organized around possession.md
- A color crescendo that leaves room for the final image.md
- A directors review that produces specific revisions.md
- A fast final punch that still reads as the culmination.md
- A giant construct dragon must perform the finale.md
- A novelty budget for repeated casts.md
- A readable value window inside dense energy spectacle.md
- A shared beat contract for camera animation audio and VFX.md
- A visual setup that earns its later payoff.md
- Action density is different from cutting faster.md
- Aerial exchanges need a shared body-space contract.md
- An attention schedule for three or more active characters.md
- An ultimate premise expressed as a dramatic verb.md
- Battery charging as visible causality rather than a pause.md
- Believable Corps arrivals instead of instant formation snaps.md
- Camera shock that follows force instead of random noise.md
- Cancellation must preserve what actually happened in the story.md
- Compose the impact in screen space before adding shock.md
- Construct choreography as a sentence of useful transformations.md
- Cut when the action changes the viewers question.md
- Design the ending image before the middle spectacle.md
- Diagnose cue offsets by finding the first disagreement.md
- Earth-to-run transitions with a continuous Flash trail.md
- Environmental consequences that explain force and scale.md
- Escalation through changed problems rather than larger explosions.md
- Flight choreography built from destinations and decisions.md
- Humor and surprise without deflating the decisive hit.md
- Late observers should see the current beat rather than replay history.md
- Match cuts that preserve motion instead of only shape.md
- Mobile shot variants that preserve the same dramatic information.md
- Mogo must cause an observable change in the scene.md
- Occlusion wipes that belong to the choreography.md
- Power choices that reveal character without inventing canon.md
- Preserving the opponent as a believable participant.md
- Reaction shots that change the meaning of the next action.md
- Return to gameplay with an orientation the player can use.md
- Reveal a power through consequences before full exposure.md
- Status changes that make a powerful hero interesting.md
- Structuring a forty-second ultimate without forty seconds of waiting.md
- Web-swing staging starts with an anchor the viewer can infer.md

Cutscene motion studies/ (17 notes; Evidence/ images not opened, written notes only)
- INDEX.md
- Fate - distinguishing near overlap from confirmed projectile contact.md
- Fate - overlapping a new hand accent with an outgoing orb aftermath.md
- Fate - separating a projectile from its launching pose.md
- Fate - transferring attention from the vertical column to the hands.md
- Still Here - a hand gesture can own an effect that starts at the ground.md
- Still Here - locating the encounter across the receiver cut.md
- Still Here - preserving the receiving pose while purple detail changes scale.md
- Still Here - tracking the open curve before the ribbon straightens.md
- The Call - aligning the recovered body with the flight envelope.md
- The Call - maintaining a launch location before the large flare.md
- The Call - treating the bright smear as a bounded readability gap.md
- The Call - using eye exposure without flooding the close-up.md
- The Hex - coordinating finger closure with the energy phase change.md
- The Hex - distributing a response without losing the foreground gesture.md
- The Hex - ending the hand glow before all aftermath disappears.md
- The Hex - rotating from a reaching hand into a readable palm.md

Visual studies/ (11)
- INDEX.md
- Doctor Fate - gesture symbol and dimensional layering.md
- Gemini Skins - separating costume identity from active energy.md
- Honor and Glory - heavy silhouettes and shield readability.md
- Metroid Dread - small playable silhouettes and clear threat contrast.md
- Still Here - ribbon identity and controlled brightness.md
- The Call - turning a small ignition into directional flight.md
- The Hex - graphic magic that follows a readable gesture.md
- The Witcher 4 tech demo - visual continuity across world scales.md
- Warframe 1999 gameplay trailer - effect density in occupied scenes.md
- Welcome to Noxus - alternate action and political staging.md

Character motion evidence/ (4 written notes; Frames/ and Media/ not opened)
- INDEX.md
- Larfleeze reference gap and version-safe next study.md
- Omni-Man animated performance from inspected frames.md
- Omni-Man cinematic production brief from animation.md
