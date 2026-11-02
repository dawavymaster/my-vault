---
title: "Test accessibility settings as combined interaction states"
date: 2026-10-25
tags: [studio-mastery, player-experience, production-study]
evidence: official-text-and-unverified-community-report-with-original-exercise
implementation_tested: false
---
# Test accessibility settings as combined interaction states

## Evidence and limits

Pentiment's official feature account provides a concrete set of reading and presentation options. Separately, a Factorio community post reports clipped information at a preferred enlarged UI scale; visible replies suggest workarounds. The post and selected replies were read, but its image, game, reported fix and version were not verified. It is an anecdotal failure scenario, not prevalence evidence. [Official precedent](https://pentiment.obsidian.net/) · [Unverified community report](https://www.reddit.com/r/factorio/comments/1unr0bc/using_ui_at_175_cuts_off_building_production/).

Wube's staff release note documents scrolling for tall docked tooltips; it does not verify that reporter's configuration. Microsoft's XAG101 calls for scaled text to retain content and function. Neither establishes compliance or authorizes changing SMASH's protected settings. [Staff record](https://forums.factorio.com/viewtopic.php?t=128050) · [Professional guidance](https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/101).

## Original production problem

An option can work in isolation and fail when combined with another supported setting. Larger text may expose clipping; instant dialogue may interact with narration; reduced motion may remove the only visible acknowledgement. Counting settings is therefore a poor substitute for checking the player actions those settings are supposed to support.

Create a proposed state matrix around actual interactions rather than every mathematical combination. Select representative settings that affect reading, timing, input and motion, then choose the places where their effects overlap. Prioritize combinations that share a layout, a state transition or an important cue. This is a risk-based review plan, not a claim that a small matrix proves universal accessibility.

## A hypothetical configuration test

Consider a narrative game with larger text, instant dialogue and an optional narration mode. The player opens a choice, changes a setting, returns to the choice and selects an answer. Review whether the full option remains visible, focus stays on the intended item, narration reflects the current state and the selection occurs only when deliberately committed.

Now introduce a long localized line and a narrow display. The correct response is not automatically to shrink the text until it fits. The setting exists because the player needs a particular presentation. Explore appropriate wrapping, scrolling, content ordering or another approved layout response, then test whether the essential decision remains reachable and understandable.

For SMASH, retain Theme089, the protected combat-label sizes and plain white voice subtitles without a background. This study does not authorize changing them. If a review exposes a conflict with an owner-approved value, document the exact failing state and a bounded proposal for the owner rather than silently replacing the design system.

## Setting lifecycle matters

Review entering the options screen, previewing a change, applying it, leaving the screen and returning later. A value displayed as enabled should match the actual active behavior. If a change takes effect later, communicate that clearly. Do not claim persistence or cross-device synchronization unless the current implementation has been inspected and tested.

Include cancellation and restoration. A player should not lose their working configuration because an experiment was difficult to undo. The restore path must itself remain usable under the settings being changed. A reset control hidden by the very layout problem it should fix is a particularly important failure case.

Changes during active content deserve a separate contract. Switching a reading option while text is revealing may require restarting, completing or preserving the current line. Each choice can be coherent, but an undefined combination can produce duplicate narration, skipped content or a mismatched focus state. These remain proposed test cases until actually exercised.

## Use community reports carefully

The Factorio report supplies a concrete question: can a preferred readable scale also expose all needed information? It does not establish how often that problem occurs, whether it exists in the current version, or whether suggested workarounds are suitable for every device. The staff record corroborates the historical scrolling feature, not resolution of this person's particular situation. Retain the distinction between a documented capability and a verified fix.

A useful follow-up would reproduce the specific state in an authorized environment and compare it with the documented settings behavior. If reproduction fails, record the version and conditions rather than declaring the person wrong. If it succeeds, separate the direct defect from any larger claim about the product's accessibility.

## Failure signatures and acceptance

- **Option-count approval:** the checklist passes because features exist, without evaluating a complete action.
- **Readable but unreachable:** the player can read text yet cannot expose or select the needed control.
- **State mismatch:** the setting label and actual behavior disagree after navigation or reload.
- **Unusable recovery:** the configuration cannot be restored through an accessible path.

Accept the test plan when each selected combination is justified by a real interaction risk and has an observable expected outcome. Product acceptance requires appropriate device, rendering, interaction and user evidence. No configuration, player test or live game was changed here.

**Claude exercise:** “Choose a small, justified set of combined settings cases for this interaction. Trace focus, content, acknowledgement, application and restoration. Separate a reproduced defect from an unverified report, and preserve all owner-approved values while proposing the next bounded check.”

Related: [Track index](INDEX.md), [Source ledger](SOURCES.md), [Build a UI grammar around decisions rather than borders](09%20Build%20a%20UI%20grammar%20around%20decisions%20rather%20than%20borders.md), [Preserve essential information across access needs and game modes](11%20Preserve%20essential%20information%20across%20access%20needs%20and%20game%20modes.md), [Test localized interfaces as behavior as well as text](21%20Test%20localized%20interfaces%20as%20behavior%20as%20well%20as%20text.md), [Review input burden across a complete play sequence](27%20Review%20input%20burden%20across%20a%20complete%20play%20sequence.md), [Give an external playtest a question and an exit contract](28%20Give%20an%20external%20playtest%20a%20question%20and%20an%20exit%20contract.md), [Evaluate Claude on delivered outcomes with fair evidence-sensitive tasks](37%20Evaluate%20Claude%20on%20delivered%20outcomes%20with%20fair%20evidence-sensitive%20tasks.md), [Make reversible actions explain their complete scope](39%20Make%20reversible%20actions%20explain%20their%20complete%20scope.md), [Preserve expressive text while making its meaning accessible](43%20Preserve%20expressive%20text%20while%20making%20its%20meaning%20accessible.md)
