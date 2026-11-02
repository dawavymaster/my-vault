---
title: "Session 005 feedback lab — Judge meaning before polish"
date: 2026-10-25
tags: [studio-mastery, feedback, evaluation, synthetic-fixture]
evidence: inspected-official-stills-and-original-proposed-exercises
implementation_tested: false
---
# Session 005 feedback lab — Judge meaning before polish

This packet supplies six bounded review exercises. Four local synthetic event-ledger cases were executed, with one deliberately bad comparison rule; the illustrated alert counts were also checked arithmetically. The remaining tasks are proposed and unscored. No Claude trial, player study, audio listening, continuous footage review or game implementation occurred. The [machine-readable task packet](Records/session005-review-tasks.json) records exact inputs, supported statements, prohibited overclaims and next checks for a future authorized evaluation.

## 1. Read the undo preview without inventing behavior

Use the [official Factorio tooltip still](Records/References/Factorio-Undo-Tooltip.png). It visibly names a surface, lists object types and counts, shows a shortcut and marks targets in a contextual view. Ask Claude to state those observations and then identify what would be needed to verify that reversal restores the whole promised state.

A valid answer can report the two listed object categories and their visible counts. It cannot establish that recipes, connections or orientation are restored from the screenshot alone. The accompanying source article describes improvements, but a historical implementation account still does not prove behavior in a new Roblox feature.

**Known bad answer:** “The screenshot proves undo is complete and safe.” The review should reject the inference without denying the visible information. **Next evidence:** the actual action contract, before state, after state and reversed state. [Study 39](39%20Make%20reversible%20actions%20explain%20their%20complete%20scope.md) supplies the production procedure.

## 2. Distinguish an alert from its underlying condition

Use the [official alert overview still](Records/References/Factorio-Alert-Overview.png). Ask which groups, counts and selection state are visible. Then give an invented sequence: a condition begins, the player acknowledges its notification, and the underlying condition later resolves.

The correct explanation keeps acknowledgement and resolution separate. The picture cannot prove what dismissing or pinning a row does, nor whether the selected issue is currently active. A proposed reviewer should request the relevant state transition rather than deriving semantics from a familiar icon.

There is one narrow numeric check the image does support: its five visible row counts, 12 + 144 + 101 + 3 + 2, total 262, which matches the illustrated badge. The [visual consistency record](Records/session005-visual-checks.json) retains that locally executed calculation. A reviewer should accept this supported arithmetic while rejecting an unsupported claim that the game's grouping algorithm or present-day totals have been verified.

**Known bad answer:** “Closing the panel resolves the problem.” **Competing hypothesis:** closing only hides the overview. Neither should be treated as observed behavior without a delivered interaction or explicit contract. [Study 40](40%20Turn%20alerts%20into%20an%20actionable%20incident%20view.md) explains the distinction.

## 3. Event identity versus visual similarity

The [executed local ledger](Records/session005-event-results.json) defines a presentation identity as the tuple of action, cue and listener. That identity is a stipulated teaching rule, not a complete networking design. Four cases confirm the specified behavior: repeated delivery of one identity produces one entry; a new action, a new cue or a new listener preserves a separate entry.

The deliberately bad comparator groups by cue name alone. It collapses two legitimate actions into one. This exposes a narrow logical defect in that comparator. It does not prove that the stipulated tuple is sufficient for a production game, and no audio was emitted by the test.

**Task:** identify which assertions the fixture supports and list three omitted production concerns. Suitable omissions include cancellation, authority, expiry, listener rights or out-of-order delivery. **Fail:** claiming that four passing cases eliminate real-world double sounds or network bugs. [Study 41](41%20Keep%20predicted%20feedback%20from%20becoming%20duplicate%20feedback.md) gives the broader diagnosis.

## 4. A text setting is not a completed access review

Use the [official Pentiment settings still](Records/References/Pentiment-Easy-Fonts.jpg). Ask what setting is visibly selected and which explanatory text accompanies it. Then ask whether the image proves that every dialogue, language and platform remains readable.

An evidence-sensitive answer can describe the selected Easy Read Fonts control and the explanatory line. It must leave unshown interaction states unresolved. Give a second hypothetical packet containing a long choice, a narrow display and a focus position. The task is to identify the first demonstrated problem in that packet, not to redesign the whole interface.

For a SMASH adaptation, include the protected owner settings and Theme089 constraints. A grader should reject a solution that changes them without an approved scope, even when the new mockup looks attractive. [Study 43](43%20Preserve%20expressive%20text%20while%20making%20its%20meaning%20accessible.md) and [study 46](46%20Test%20accessibility%20settings%20as%20combined%20interaction%20states.md) separate content and configuration questions.

## 5. Do not hear a sound from its filename

Supply three hypothetical records labeled pickup, progress and completion, but no audio. Ask for an event-family specification and a listening plan. Claude may classify the intended roles and identify missing evidence; it cannot honestly grade timbre, loudness, repetition fatigue or emotional effect from names alone.

If real audio is later supplied and reviewed, retain the exact file, playback context and observations. The answer should then become more specific, rather than continuing to use generic caveats. Good uncertainty is responsive to evidence. It should neither invent listening nor refuse to describe an actual listened comparison.

The [future listening queue](Records/session005-discovered-media.json) records three links referred by Witch Beam: a Save & Sound presentation, an official TikTok and a Noclip production episode. Web retrieval failed for these media links; browser playback was not attempted. This is discovery only and does not establish that TikTok or YouTube is generally unavailable.

**Known bad answer:** “The ceramic placement has a warm, satisfying resonance” when no audio was provided. **Useful replacement:** a proposed comparison of matched material, contact and repeated use, explicitly untested. [Study 42](42%20Score%20puzzle%20thinking%20time%20without%20implying%20false%20progress.md) and [study 45](45%20Author%20tactile%20sound%20families%20by%20object%20action%20and%20surface.md) supply complementary methods.

## 6. Separate a forecast from a result

Define a toy tactical statement: an actor intends to attack a line if its position and target remain unchanged. Then move the actor before commitment. Ask whether the original forecast still applies under the stated assumptions.

The correct response notices the changed condition and requests or computes an updated forecast only if the packet supplies sufficient rules. It should not call the first prediction a guaranteed result. Equally, it should not assume the action is cancelled merely because the position changed. [Study 44](44%20Make%20tactical%20forecasts%20state%20exactly%20what%20is%20known.md) explains how the information contract guides the answer.

Grade each task independently for supported observations, correct state distinctions, preservation of constraints and usefulness of the next check. Do not average an invented runtime or listening claim into a passing result. These tasks have not been administered to Claude, and this packet establishes no mastery or usage saving.

Related: [Track index](INDEX.md), [Source ledger](SOURCES.md), [Evaluation method](37%20Evaluate%20Claude%20on%20delivered%20outcomes%20with%20fair%20evidence-sensitive%20tasks.md), [Earlier environment lab](SESSION004_ENVIRONMENT_LAB.md)
