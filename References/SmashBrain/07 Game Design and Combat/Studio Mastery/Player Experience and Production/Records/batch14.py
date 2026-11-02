from author import add

add(43,'Preserve expressive text while making its meaning accessible',['S42'],r'''
## Primary anchor and inspected still

Pentiment's official page describes stylized writing, an easy-read option, text controls and platform-specific narration limits. The relevant body was read. Its [official Game settings still](Records/References/Pentiment-Easy-Fonts.jpg) shows Easy Read Fonts selected beside language, dialogue speed and other controls, with a plain-language explanation below. No setting was operated and no narration heard. This is evidence of available choices and presentation, not universal accessibility. [Official account](https://pentiment.obsidian.net/).

## Original production problem

Text can communicate character, era, mood and hierarchy while also carrying information a player must understand. When expressive treatment becomes difficult to read, replacing every part of the visual identity may be unnecessary. First separate the information from the effects used to present it.

For a narrative or investigation game, list what the text is doing: identifying a speaker, stating a choice, expressing hesitation, conveying a clue or confirming a result. Then identify which meaning comes from words, typography, color, animation, timing or sound. If an essential distinction exists only in a subtle font change, decide how an alternative presentation preserves it.

## A hypothetical dialogue review

Suppose two characters use different writing styles, and a third character's text appears unusually slowly to suggest uncertainty. A simplified reading mode should retain speaker identity and choice meaning. It may remove decorative letterforms or reveal animation, but it should not accidentally erase the narrative distinction or imply that the character speaks differently.

Compare the same exchange under the default and proposed alternative presentation. Ask a future reviewer to identify who spoke, which choices are available and what consequence the text actually promises. Keep expressive interpretation separate from literal comprehension. A reader may understand the choice while missing a subtle tonal cue; that is a different issue from being unable to read the words.

Test names, numbers, punctuation and repeated similar choices as well as long paragraphs. A font can look attractive in a title and fail in a dense decision. Likewise, a reveal effect that feels deliberate in one line can become tedious over a long exchange. No user preference or reading-speed result is invented here.

## Meaning across presentation modes

If a cue is important, preserve its function through an appropriate alternative: an explicit speaker label, a stable layout relationship or a clearly worded state. Do not mechanically duplicate every decorative effect with another alert. The goal is equivalent access to the decision, not identical sensory presentation.

Review instant text, skipped reveal, repeated dialogue and returning to an earlier conversation where supported. The player's chosen mode should not change the underlying option or accidentally advance the interaction. If narration is part of the design, its presence and platform availability require verification; a website's feature list does not prove it works in the current build or every language.

For SMASH, the owner has already specified plain white voice subtitles with no background and protected sizes for particular combat labels. This study does not authorize changing those values, the Theme089 style or the approved UI layout. It provides a method for evaluating meaning within the current contract and documenting any future proposal separately.

## Authoring and handoff

Store the intended speaker, line meaning and interaction state independently of a visual mockup. A designer should be able to explain which parts are expressive and which are necessary to act. During review, use the actual line and rendered state, not placeholder text. Placeholder content often hides the difficult case that will appear in production.

When a visual treatment is revised, inspect the transition into and out of the line as well as the final frame. A sudden font switch or repeated reveal may create a continuity defect even when the endpoint reads well. Actual playback is necessary to assess that claim; a static design packet can only specify the intended transition.

## Failure signatures and acceptance

- **Identity depends on one decoration:** simplified presentation removes the only speaker cue.
- **Readability is judged from a title:** ordinary decisions and long lines remain unexamined.
- **Alternative changes behavior:** revealing text instantly also commits or skips a choice.
- **Platform assumptions:** a documented narration feature is claimed everywhere without verification.

Pass the content specification when the decision survives the proposed presentation alternatives and the remaining access questions are explicit. Full acceptance needs real rendering, interaction and relevant reader evidence. No UI redesign or access test was performed here.

**Claude exercise:** “Separate this line's literal meaning, speaker identity and expressive treatment. Evaluate the supplied default and alternative states without changing the approved UI. Name one lost meaning if present, one uncertain interpretation and the smallest comparison needed to resolve it.”
''',[9,11,21,27,37])

add(44,'Make tactical forecasts state exactly what is known',['S43','S46'],r'''
## Primary anchor

Matthew Davis's Into the Breach postmortem links telegraphed attacks and single-screen readability to constraints on combat and iconography. The 49-page deck's extracted text was read, especially its combat and UI sections. The direct download returned 403, while web text extraction succeeded. No slide image, talk or gameplay was visually reviewed. This is historical design evidence, not a universal prescription for fighters. [Presenter's deck](https://media.gdcvault.com/gdc2019/presentations/Into%20the%20Breach%20Postmortem%20Final.pdf).

A separate 2018 interview with Justin Ma discusses collateral priorities and creative manipulation. Its main answers were read as historical design intent, without treating developer opinion as measured player outcomes. [Primary developer interview](https://www.gamedeveloper.com/game-platforms/road-to-the-igf-subset-games-i-into-the-breach-i-).

## Original production problem

A forecast is a promise about the future under stated conditions. If those conditions change, the forecast may need to change. The interface must distinguish an intention, a possible consequence and a committed result. Showing all three with the same marker can make a rich tactical system feel arbitrary even when its rules are consistent.

For an original tactics prototype, define a forecast record containing the actor, intended action, target or region, evaluation state and assumptions. Then identify what the player is allowed to know. A deterministic planning phase supports a different information contract from a simultaneous arena fight. Do not transfer perfect future knowledge into SMASH because it works in a turn-based reference.

## A hypothetical tactical board

Imagine an enemy preparing a straight-line attack toward a structure. The player can move the enemy, block the line or protect the structure. A useful forecast lets the player understand how the pending action relates to those choices. If the preview updates after displacement, show the current consequence clearly rather than leaving a stale marker that refers to the original position.

Now add an uncertain condition, such as an event that has not yet resolved. The interface should not silently represent the uncertain branch as guaranteed. It may expose the uncertainty, delay the forecast or communicate a bounded range, depending on the intended design. The correct choice requires the actual rules and the player's decision needs; there is no universal icon solution.

Review a case where the player selects an action, previews it and then cancels. Does the board return to the same informational state? Does an enemy marker remain falsely shifted? Does the preview appear to have committed a result? These are state-transition questions that a static screenshot cannot answer.

## Forecast complexity is a design constraint

If a move needs a long explanation every time it appears, ask whether the problem lies in the interface or in the move's interactions. More icons may preserve every rule while overwhelming the board. Simplifying a mechanic can sometimes improve decisions, but the tradeoff must be explicit: what expressive or strategic possibility is lost, and what clarity is gained?

Use a small set of difficult cases to evaluate the proposal: overlapping actions, collateral consequences, changed targets and a cancelled preview. Ask a future participant to predict the result before execution. Record the prediction and actual result separately. A correct click without a correct explanation may reflect guessing or familiarity rather than comprehension.

For SMASH moveset review, apply the method to anticipation and counterplay rather than importing a tactics overlay. The player should understand the relevant threat through the approved animation, spatial effects and current UI. Preserve timing and scoped combat rules. A proposed readability change must not secretly alter hit behavior or reveal hidden opponent information.

## Production handoff and validation

The designer owns the intended information contract; engineering verifies that the displayed forecast uses the appropriate state; art and audio make that meaning legible. Keep those responsibilities visible in the review record. A designer-approved icon is not proof that the forecast updates at the right moment, and a correct calculation is not proof that the player understands it.

Prepare known-answer fixtures only for explicitly defined rules. A fixture can establish that a target line changes when a token moves, but not that the resulting game is fun. If the implementation permits randomness or simultaneous change, include those assumptions in the expected answer instead of designing a grader that demands false certainty.

## Failure signatures and acceptance

- **Stale forecast:** the preview reflects a state that no longer exists.
- **False guarantee:** uncertain intent is drawn as a committed outcome.
- **Preview leakage:** cancelling leaves temporary information or state behind.
- **Icon accumulation:** every exception receives another marker without a coherent decision hierarchy.

Accept the forecast specification when its assumptions and update boundaries are explicit. Runtime and comprehension checks remain separate. No tactics game, prediction engine or live fighter behavior was implemented or tested here.

**Claude exercise:** “For each supplied marker, state whether it communicates intent, conditional consequence or committed result. Trace one state change and one cancellation. Identify the first unsupported promise, then propose the smallest rules or presentation revision that makes the forecast truthful.”
''',[1,2,9,12,23,37,41])
