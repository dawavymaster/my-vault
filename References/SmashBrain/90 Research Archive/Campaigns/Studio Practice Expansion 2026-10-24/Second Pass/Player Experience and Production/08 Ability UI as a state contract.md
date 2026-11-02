---
title: Ability UI as a state contract
date: 2026-10-24
tags: [smash, studio-methods, ui, state, feedback]
type: applied-study
source_mode: primary-guideline-and-article-text
implementation: false
---

# Ability UI as a state contract

This original SMASH specification exercise draws professional context from [Microsoft's input guideline](https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/107) and [Riot's Clarity in League](https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/). See [Sources](SOURCES.md) for bounded factual summaries and prior-source reuse. The note proposes state reasoning; it does not assert that the current interface is broken or replace the approved Theme089/Inked Steel design.

An ability card makes a promise about the next input. If the card looks ready but a request will be rejected, the interface owes the player an explanation. If the card shows cooldown before an action is accepted, it may imply a resource was spent when nothing happened. Treat these as state-contract problems before changing colors or animation. The relevant question is what the player can reasonably infer at each moment and whether that inference matches the actual action lifecycle.

Write a state table using game meanings, not visual names. Candidate states include unavailable, ready, selected, awaiting acceptance, active, recovering, cooling down, and temporarily blocked. The exact implementation may combine some of them; do not force unnecessary complexity. For each retained state record entry cause, allowed actions, exit cause, visible message, and owner of the underlying fact. A local input event, a server acceptance, and an animation marker are different evidence. The table should not quietly treat them as interchangeable.

Use a hypothetical Spider-Man ability near an invalid target. The player selects the move, aims at an ineligible actor, then presses the activation control. The design must distinguish whether selection was invalid from the start or whether a previously valid request became invalid. A concise rejection explanation may be enough; the entire screen should not flash. If a cooldown is not consumed, its presentation should not imply otherwise. If an action is queued or pending, use a bounded representation that cannot remain stuck indefinitely after cancellation.

Prepare event traces for normal success and failure. Include target loss, death, respawn, menu focus changes, interruption, and delayed acceptance. Each trace lists facts in order and the corresponding visible state. This can be reviewed on paper before code exists. Later, compare real event logs or inspected behavior against the trace. A static mockup proves only that a state can look good; it does not prove transitions are correct. Record the difference explicitly in the review evidence.

Choose feedback proportional to importance. A routine cooldown tick does not deserve the same emphasis as a rejected cinematic start. Repeated rejection should not flood the screen with identical messages. Conversely, suppression should not conceal a persistent fault. Specify whether repeated feedback is grouped, replaced, or temporarily limited, and ensure the first relevant explanation remains accessible. These are proposed interaction rules, not live changes. Preserve protected ability text size and existing visual hierarchy while evaluating the behavior.

Keep UI state independent from decorative animation completion. A card flourish that ends late should not delay the actual ability unnecessarily. An effect that fails to play should not prevent recovery from completing. Likewise, a confident ready animation should not authorize combat by itself. The UI presents rules owned elsewhere. Claude should identify that ownership before implementing transitions, because two competing writers can produce flicker, stale cooldowns, and sudden state reversals that appear to be visual bugs but originate in logic.

Failure signatures include ready-to-blocked flicker, cooldown resetting after rejection, duplicate activation sounds, missing cancellation cleanup, and a persistent selected state after a hero change. Pass when every tested transition has one understandable outcome and a defined recovery path. Fail if a state depends on an event that can be skipped without fallback. Ask a reviewer to predict what pressing the button will do from the visible interface alone; disagreement exposes ambiguity worth investigating before adding polish.

**Claude production prompt:** Build a semantic state table and six event traces for this inspected ability. Separate input intent, accepted action, animation presentation, and cooldown ownership. Preserve the approved visual design. Identify one likely stale-state failure and its recovery path. Do not claim correctness from mockups; mark runtime transitions untested until demonstrated.

## Related

- [Input concurrency](07%20Input%20ergonomics%20during%20simultaneous%20actions.md) defines how the request is made.
- [Crowded targeting](03%20Crowded%20fights%20and%20target%20ownership.md) supplies target-loss cases.
- [Cue arbitration](09%20Cue%20arbitration%20under%20combat%20load.md) limits competing feedback.
- [Index](INDEX.md)
