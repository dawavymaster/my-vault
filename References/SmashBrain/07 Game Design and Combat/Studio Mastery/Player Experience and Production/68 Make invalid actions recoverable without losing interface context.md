---
title: "Make invalid actions recoverable without losing interface context"
date: 2026-10-25
tags: [studio-mastery, player-experience, production-study]
evidence: primary-text-study-and-original-proposed-experiment
implementation_tested: false
---
# Make invalid actions recoverable without losing interface context

## Primary source capsule

[Riot's 10.07 release notes](https://playvalorant.com/en-gb/news/valorant-patch-notes-10-07/) record historical fixes for an invalid invite leaving a window locked and for selection problems after filter and scrolling changes. Relevant UI, audio and observer sections were read. These are documented failure categories, not reproduced bugs or evidence about current clients. No invite was sent, account accessed or interface operated in this research.

## Original production problem

An invalid action should leave the player able to understand what happened and decide what to do next. Many interfaces display an error yet strand focus, erase useful input or leave a disabled state behind. The failure is not just wording. It is a broken transition from a failed attempt back to a usable state.

Describe the sequence as editing, checking, pending, result and recovery. For every transition, state where focus goes, what information remains, and which actions are available. Keep a pending attempt distinguishable from an invalid attempt. If an operation has an external or persistent consequence, a timeout alone may not prove that it failed; the eventual implementation needs an authoritative outcome contract rather than blindly encouraging repeated submission.

## Worked SMASH interface exercise

Choose an existing non-combat screen only when its actual flow is available. A hypothetical training-room invitation illustrates the method without authorizing any invitation. The player enters an unavailable target, receives an explanation, corrects the entry and retries. The corrected attempt should not inherit a stale loading flag or disabled control from the rejected one. The player should be able to cancel and return to the previous context without restarting the whole interface.

Add two adverse cases. First, the target changes state while the request is pending. Second, the player changes input device before the result arrives. Record which result owns the visible message and where the next input goes. If multiple attempts are allowed, the interface must not display an older result as the answer to the newest entry. This is a proposed behavioral contract, not a claim about Roblox networking APIs or the current game code.

For a tycoon or management game, the equivalent may be an invalid placement or an unaffordable upgrade. For a social game, it may be a group action that is no longer available. For a narrative game, it may be loading an unavailable save. The recovery design should preserve the player's useful context while explaining the specific unavailable action.

## Test useful recovery rather than a decorative error state

Prepare a small interaction transcript: starting screen, input, attempted action, response, focus location, retained information and next successful action. The transcript is incomplete until the actual result is observed. A mockup showing an error label does not establish keyboard, controller or touch recovery.

Keep the existing Theme089 visual language and protected sizing. Error clarity does not require generic outlined cards, glints or a new modal for every failure. Sometimes an in-context message and restored control are sufficient; sometimes the player needs an explicit choice because the operation's outcome is uncertain. Choose based on the real consequence rather than a fashionable component pattern.

## Failure signatures and gates

Watch for repeated retry prompts when the first request may have succeeded, focus returning to an unrelated control, corrected text being ignored, and cancellation dismissing the message while leaving the underlying operation active. Also distinguish a slow response from a locked interface. An animated spinner proves that pixels move, not that the player has a usable recovery path.

Pass the design stage when every unsuccessful state has a truthful explanation and an intentional next action. Pass behavior only after the complete failure-to-recovery sequence is executed. A successful happy path cannot substitute for this review.

Prompt: Review the supplied invalid-action sequence from attempted input through recovery. Track pending state, authoritative outcome, retained context and focus. Identify stale-result or duplicate-attempt risks and propose one bounded fix. Preserve the approved UI. Do not send any real invitation, purchase or account action; use a controlled test fixture when implementation testing is authorized.

Related: [Track index](INDEX.md), [Source ledger](SOURCES.md), [Build a UI grammar around decisions rather than borders](09%20Build%20a%20UI%20grammar%20around%20decisions%20rather%20than%20borders.md), [Define what social presence is allowed to change](24%20Define%20what%20social%20presence%20is%20allowed%20to%20change.md), [Make reversible actions explain their complete scope](39%20Make%20reversible%20actions%20explain%20their%20complete%20scope.md), [Turn alerts into an actionable incident view](40%20Turn%20alerts%20into%20an%20actionable%20incident%20view.md), [Test accessibility settings as combined interaction states](46%20Test%20accessibility%20settings%20as%20combined%20interaction%20states.md), [Preserve command intent when adapting complex controls to a controller](67%20Preserve%20command%20intent%20when%20adapting%20complex%20controls%20to%20a%20controller.md)
