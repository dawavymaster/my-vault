---
title: "Design multi-front pressure with a recoverable regrouping decision"
date: 2026-10-25
tags: [studio-mastery, player-experience, production-study]
evidence: primary-text-and-official-static-image-review-with-original-exercise
implementation_tested: false
---
# Design multi-front pressure with a recoverable regrouping decision

## Source capsule and actual inspection

[Joe Lansford and Brian Yam's Fracture account](https://playvalorant.com/en-gb/news/dev/controlled-ruptures-making-valorant-s-fracture/) describes a map built around attacks from opposite sides. Iteration added a safer defender rotation after the initial arrangement allowed post-plant utility to isolate defenders. The account also describes developing useful neutral territory. These are historical design decisions and intentions, not evidence that an analogous SMASH map is balanced.

The [official early layout still](Records/References/Fracture-Iteration-Official.jpg) shows grey structures around a dark central separation and a red crossing volume. No traversable dimensions, travel times or successful escapes were measured.

## Original production problem

A surrounding attack can create an interesting decision or erase every meaningful choice. The difference is not simply the number of entrances. A player needs a way to detect a changing threat, decide whether to hold or leave, and complete an appropriate action before the available options disappear. Fairness does not require every position to remain safe. It requires the map's intended commitments and consequences to be understandable and evaluated with the game's actual mobility.

For an arena fighter, distinguish a deliberate flank from accidental camera overload. Two opponents may appear on opposite sides while a third effect occupies the center. A screenshot can show all three positions, but the player's normal camera may not. The review must state which information the player could have obtained before committing. Do not solve that problem by casually increasing stun duration, changing the approved BZ1 locomotion, or granting an unrequested escape ability.

## Worked map exercise

Imagine a neutral courtyard connected to two outer alleys and a sheltered inner passage. It is an original proposal, not an existing SMASH layout. The design question is whether a defender can exchange temporary courtyard control for a useful regrouping position. Draw the defender's observation point, first commitment point, retreat entrance and eventual re-entry choices. Then draw the attacker's opportunities to recognize and punish that retreat. A completely private escape that instantly restores superior positioning may simply move the unfairness to the pursuer.

Create three scenario cards. In the first, the defender sees both approaches before entering. In the second, an attacker becomes visible only after the defender commits. In the third, the defender has already spent a relevant movement resource. Record the same route with a grounded profile and each approved flying profile. Flight may bypass the intended commitment; that is a map-and-matchup finding, not permission to rewrite flight.

For each card, separate four questions: what was knowable, what remained physically reachable, what remained survivable under the stated attacks, and whether the player understood those distinctions. A route can be reachable but obviously lethal; a survivable route can be invisible; a visible option can be unavailable under the current action state. Naming the category is more actionable than declaring the map cramped.

## Failure signatures and competing diagnoses

- Repeated deaths near one doorway may reflect trapped defenders, a desirable contested route, or new players misreading a one-way commitment. Examine approach histories before changing the doorway.
- A retreat never used may be hidden, slow, strategically worthless, or simply irrelevant in the observed matchup. Counts without opportunity context cannot decide which.
- The defender appears to twitch between targets: inspect target selection, camera behavior and incoming attack overlap before blaming pose interpolation.
- A safe regrouping passage becomes a permanent camping pocket: test exit visibility, objective incentives and whether opponents can pressure it without unavoidable damage.

## Acceptance and compact Claude prompt

Pass the design-review stage only when each intended commitment has a recorded information state and at least a clearly described consequence. Runtime balance remains untested until representative scenarios are played. Require both successful and failed retreat examples; successful exits alone conceal the map's cost structure. Keep drawings, current movement rules and evidence timestamps attached to the review.

Prompt: Review this arena's multi-front pressure using the supplied layout and actual player views. Identify where detection, commitment, retreat and re-entry occur. Separate visibility, reachability and survival. Preserve approved movement and scoped combat rules. Return one competing explanation for the observed trap, one bounded layout experiment, and the evidence needed to decide between them. Do not infer balance from the top-down image.

Related: [Track index](INDEX.md), [Source ledger](SOURCES.md), [Evaluate arena routes as opportunities with costs](13%20Evaluate%20arena%20routes%20as%20opportunities%20with%20costs.md), [Treat moving doors and changing routes as encounter state](32%20Treat%20moving%20doors%20and%20changing%20routes%20as%20encounter%20state.md), [Couple powerful positions to contestable encounter objectives](36%20Couple%20powerful%20positions%20to%20contestable%20encounter%20objectives.md), [Budget simultaneous threats without flattening combat mastery](48%20Budget%20simultaneous%20threats%20without%20flattening%20combat%20mastery.md)
