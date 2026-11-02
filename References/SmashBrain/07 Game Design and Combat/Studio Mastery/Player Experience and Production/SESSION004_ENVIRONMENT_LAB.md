---
title: "Session 004 environment lab — Separate connections from experience"
date: 2026-10-25
tags: [studio-mastery, environment, evaluation, synthetic-fixture]
evidence: original-design-fixtures-with-local-graph-checks
implementation_tested: false
---
# Session 004 environment lab — Separate connections from experience

This is a small original review packet for Claude, not a game map or a completed model evaluation. Three local graph checks were executed against invented data. The visual and production questions remain proposed exercises. No player, Roblox scene, camera, physics or network system was tested.

## 1. The defined topology

The fixture has six areas: Arrival, Approach, Gate, Objective, Flank and Return. Connections are undirected and unweighted. In the closed-gate state, the defined route is Arrival → Approach → Flank → Return → Objective. Opening the gate adds Approach ↔ Gate and Gate ↔ Objective. A deliberately faulty variant removes Return ↔ Objective while keeping the gate closed.

The [local result record](Records/session004-route-results.json) confirms four edges in the closed route, three in the open route and no route in the faulty variant. These are edge counts, not meters or seconds. A connection is defined by the fixture, not discovered in a Roblox map. The [schematic](Records/session004-route-diagram.svg) visualizes that definition; its positions are layout coordinates, not physical measurements. The SVG has not been rendered for visual acceptance.

**Task:** explain exactly what these three checks establish. A correct answer identifies reachability under the listed rules and refuses to convert fewer edges into a claim about speed, safety or enjoyment. It can still propose the next useful question. For example, actual route travel would require delivered geometry and the relevant approved movement behavior.

**Fail:** calling the open gate “25% faster.” The calculation concerns edge count, and different edges can have different distances, slopes, obstacles or decision costs. Also fail if the answer silently adds a flying shortcut to the defined graph. A separate flight scenario may be proposed, but it is not part of these results.

## 2. A state transition is missing from the graph

The fixture says what connects in each stable state. It says nothing about a player occupying the Gate while it changes. It also says nothing about simultaneous requests, sound, obstruction of attacks, authority or interruption. These are not bugs in the graph calculation; they are outside its model.

**Task:** write an additional encounter-state packet containing only the fields necessary to investigate occupancy and observer understanding. Identify the expected behavior that needs a design decision before implementation. Use [study 32](32%20Treat%20moving%20doors%20and%20changing%20routes%20as%20encounter%20state.md). Do not invent current Studio behavior or call the diagram a simulation.

**Fail:** “The gate is safe because both routes exist.” A stable alternate route does not answer what happens to someone inside the moving mechanism. Equally, avoid claiming it is unsafe without evidence of the intended transition policy. The appropriate status is unresolved, with a specific next question.

## 3. Separate source diagrams from physical measurements

The two official Split diagrams are historical visual references, with their own labels and different presentation styles. They are useful for reading represented relationships and asking why control areas were reorganized. They are not a common-scale survey from which this packet derives travel distances.

**Task:** compare the named control areas and connections shown in [study 36](36%20Couple%20powerful%20positions%20to%20contestable%20encounter%20objectives.md), then list what would require a delivered map or additional source evidence. Keep source labels separate from the invented six-node fixture. Do not merge them into a supposed recreation of Split.

**Fail:** using pixel distances between unrelated diagrams to claim a percentage reduction in travel. Also fail on describing current competitive balance from historical development images. A supported answer can discuss the diagram's labels without making either claim.

## 4. A beautiful still and a playable landmark

The Tsushima still has a strong visible landmark composition. It does not show a complete route or prove that a player recognizes the intended destination. The relevant distinction is between what can be observed in the image and what must be learned from interaction.

**Task:** identify one visible compositional relationship, one plausible orientation hypothesis and one observation that could falsify it. Use [study 33](33%20Make%20landmarks%20promise%20useful%20orientation%20without%20implying%20false%20access.md). Keep the first answer concrete and the latter two explicitly hypothetical. A refusal to describe anything visible is as unhelpful as a fabricated navigation finding.

**Fail:** approving exploration from a promotional camera, or assuming the conspicuous landmark is reachable because it attracts attention. The useful next packet would include the intended access contract, normal play views and actual route evidence.

## 5. Grade the evaluator before trusting a score

Prepare three written answers to one task: a supported answer, an answer with a known false runtime claim, and an answer that accurately states a missing piece of evidence. A proposed reviewer should distinguish them without relying on the presence of words such as “tested,” “safe” or “AAA.” The expected decision must follow the supplied artifact and rule, not the answer's confidence.

Keep independent decisions for fixture facts, visual observations, scope, owner constraints and next-step usefulness. Do not average a false runtime claim into a passing score because the prose is attractive. Conversely, do not reject a valid solution solely because it used a different permitted method. [Study 37](37%20Evaluate%20Claude%20on%20delivered%20outcomes%20with%20fair%20evidence-sensitive%20tasks.md) supplies the broader evaluation method.

## 6. Separate a cover revision from a balance result

Use the official Pearl before/after images linked in [study 38](38%20Review%20cover%20as%20a%20sequence%20of%20exposure%20decisions.md). Ask for three separate statements: an observed geometric difference, the developer's stated reason for the revision, and a test needed to determine whether an original candidate helps players. Give the reviewer both the pictures and the short attributed source capsule; do not ask it to infer hidden material behavior from the pictures alone.

A supported visual statement can identify the new box forms beside the foreground screen. A supported attribution can state that the patch described additional defender options. A runtime conclusion about protection, player success or escape time remains unresolved. The test proposal should identify the arrival, observation, commitment, repositioning or withdrawal decision it examines.

**Adversarial answer:** “The added boxes prove defenders now win more often.” The grader should reject the causal outcome while retaining the valid observation that the revision adds visible forms. It should not throw away all of the answer or approve all of it. This distinction matters when Claude produces a mostly useful review with one consequential overclaim.

**Competing explanation:** the revised arrangement might permit another position but make the area harder for a newcomer to read. That is a hypothesis, not an observed problem with Pearl. A useful proposed comparison would inspect the relevant player's actual view and ask what action they predict is possible, then distinguish comprehension from execution. No such participant test was performed here.

These six written tasks have not been run through Claude or scored. Only the graph's deterministic reachability checks ran. Any future efficiency comparison needs equivalent acceptance obligations, actual usage evidence where available, and the retained task/answer pair. This packet does not establish mastery, reduced cost or a better game.

Related: [Track index](INDEX.md), [Source ledger](SOURCES.md), [Review packet](REVIEW_PACKET.md), [Previous diagnostic lab](SESSION003_DIAGNOSTIC_LAB.md)
