---
title: "Make a setback preserve a useful next decision"
date: 2026-10-25
tags: [studio-mastery, player-experience, production-study]
evidence: primary-text-study-and-original-proposed-experiment
implementation_tested: false
---
# Make a setback preserve a useful next decision

## Primary anchor

Supergiant's Hades FAQ describes repeated runs that carry knowledge forward, persistent progression, characters between combat and adjustable challenge. It also describes development around community feedback. The FAQ body was read; no run, dialogue sequence or difficulty mode was played. The recovery framework below is original and does not transfer a single-player progression system directly into SMASH. [Primary studio account](https://www.supergiantgames.com/blog/hades-faq/).

## Original production problem

A defeat can create an interesting next attempt, or it can leave the player unsure what mattered. Review the transition after the loss: what is removed, retained, learned and offered next. These categories should be visible in the design rather than buried in a reward screen. A generous reward does not compensate for an unexplained defeat or a long route back to meaningful play.

Create a continuity ledger for a hypothetical challenge. List temporary resources, persistent choices, discovered information, social context and the next available action. For each, state whether a setback changes it and how the player learns that change. Avoid combining loss of progress, unfamiliar menus and mandatory exposition at the same moment unless the intended experience supports that burden.

Consider three different failures: the player understood the threat and mistimed a response; the player never saw the threat; a technical failure interrupted a valid attempt. These should not automatically receive the same diagnosis or remedy. A timing practice option may help the first case, clearer presentation may help the second, and a technical correction is required for the third.

## A recovery-loop experiment

Review the sequence from the final meaningful decision before defeat through the first meaningful decision of the next attempt. Record where the player regains control, which information explains the outcome and what choices are available. Do not measure recovery only by the duration of a loading screen. A fast respawn can still feel inert if the player must repeat irrelevant steps.

Offer a small set of purposeful next actions where the genre permits: retry, practice the misunderstood component, change a relevant choice or leave safely. Explain what each does. A menu with many options is not automatically empowering; it can turn a setback into another comprehension test. Preserve a clear route for a player who simply wants another attempt.

Test whether outcome information helps the next decision without overwhelming the moment. A concise account of the relevant event can be useful; a long list of every statistic may obscure it. Do not invent precise causes such as “you lost because of spacing” without evidence. Where the system knows only the final event, avoid presenting a broader tactical judgment as fact.

## Character and genre adaptation

SMASH can use this lens for defeat, respawn or training review while preserving competitive rules. It does not authorize extra power for losing, changes to recovery timing, new invulnerability or a new progression system. Character presentation should fit the moment without blocking essential control or information. Voice lines and plain-white subtitles remain subject to the current owner's requirements.

A roguelike may deliberately reset temporary choices while retaining knowledge. A survival game may make recovery of lost items a new objective. A puzzle game may reset the arrangement while preserving discovered rules. The continuity ledger helps explain the difference; it does not imply that one loss model is correct for every genre.

Review repeated failure as well as the first defeat. A dramatic sequence that is effective once may become an obstacle on the fifth attempt. Consider whether repeated exposition, unskippable animation or an irrelevant travel segment still serves a purpose. Any skip or acceleration must preserve necessary state and intended player control, and requires actual implementation review.

## Failure signatures and acceptance

- **Unexplained loss:** the result supplies no reliable information for another attempt. Review outcome communication.
- **Reward as distraction:** new currency is added while the underlying failure remains confusing. Diagnose first.
- **Fast respawn, slow return:** control returns quickly but meaningful play is delayed by irrelevant steps. Review the whole loop.
- **Technical failure moralized:** an interruption is framed as poor skill. Separate system faults from player decisions.
- **First-time drama repeats forever:** repeated presentation obstructs learning. Review later attempts explicitly.

Accept a recovery design when losses and retained value are understandable and the next choice serves the intended genre. Whether players feel motivated or respected requires actual observation; no such finding is claimed here.

## Claude prompt

“Map what this setback removes, retains, teaches and offers next. Review from the last pre-defeat decision to the next meaningful action. Separate execution, comprehension and technical failures, and test repeated attempts. Preserve approved rules; do not hide confusion under rewards or invent tactical diagnoses.”

Related: [Track index](INDEX.md), [Source ledger](SOURCES.md), [Make counterplay visible at the moment it matters](02%20Make%20counterplay%20visible%20at%20the%20moment%20it%20matters.md), [Test onboarding through unassisted transfer](07%20Test%20onboarding%20through%20unassisted%20transfer.md), [Design reasons to return that respect time away](08%20Design%20reasons%20to%20return%20that%20respect%20time%20away.md), [Test replay variation without confusing it with fairness or fun](14%20Test%20replay%20variation%20without%20confusing%20it%20with%20fairness%20or%20fun.md), [Separate challenge dimensions before changing the difficulty ramp](23%20Separate%20challenge%20dimensions%20before%20changing%20the%20difficulty%20ramp.md), [Define what social presence is allowed to change](24%20Define%20what%20social%20presence%20is%20allowed%20to%20change.md), [Budget progression rewards by the decisions they unlock](25%20Budget%20progression%20rewards%20by%20the%20decisions%20they%20unlock.md), [Give an external playtest a question and an exit contract](28%20Give%20an%20external%20playtest%20a%20question%20and%20an%20exit%20contract.md)
