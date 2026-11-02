---
title: "Make delegated gameplay controls expose their policy and exceptions"
date: 2026-10-25
tags: [studio-mastery, player-experience, production-study]
evidence: primary-text-and-official-static-image-review-with-original-exercise
implementation_tested: false
---
# Make delegated gameplay controls expose their policy and exceptions

## Shared source and inspected interface

The [World's Edge console account](https://www.ageofempires.com/news/age-of-empires-iv-embarks-on-a-new-journey-to-playstation-5-starting-november-4th/) is summarized in study 67. A second [official still](Records/References/AgeIV-Villager-Priority-Official.webp) was inspected: a large radial selection surrounds a Balanced label and colored allocation bar; preset/custom choices and a disable prompt are visible. This is a pictured configuration, not proof of the allocation algorithm, responsiveness or actual worker behavior.

## Original design problem

Delegation reduces repetitive commands only if the player can understand the policy being delegated. An automated system can perform valid actions while violating the player's intended priority. A useful control therefore exposes what it is trying to achieve, which resources it can use, what exceptions it respects, and how the player can reclaim control.

Separate choosing a policy from observing its outcome. A preset label such as balanced may describe a desired distribution, a behavior rule or a rough preference. Those meanings differ when resources are unavailable or the world changes. The interface should not imply that selecting the label guarantees a particular result at every moment.

## Worked strategy and management exercise

Imagine a small resource-management prototype in which workers can gather food or materials. A proposed assistance policy divides effort between them. A useful specification states whether it chooses workers, moves them, interrupts existing assignments, spends resources or merely recommends actions. Record reserved workers and player-issued exceptions. This is an original design exercise, not a claim about Age of Empires implementation.

Test the policy on paper under four conditions: ordinary resources, one depleted source, an urgent construction order, and the player manually reassigning a worker. For each, write the intended priority and visible explanation. If the system silently takes back the manually assigned worker, the player may experience a control fight rather than assistance. If it never adapts after depletion, the selected policy can appear active while accomplishing nothing.

For a tycoon, automation may distribute production effort. For a social game, a proposed helper may organize routine preparation. For a fighter, assistance requires particular care because it can change skill expression and competition. This note does not authorize combat automation in SMASH. It provides a way to evaluate a future requested system against the game's intended decisions and current rules.

## Exceptions and recovery

Design an explicit manual override and a clear return to the policy. Decide whether override lasts for one action, the selected object or the entire session. A disable control should explain what stops immediately and what already-committed work continues. An indicator saying automation off is misleading if hidden orders keep being renewed.

Handle unavailable goals without pretending success. If no valid resource remains, the system can expose an unmet condition rather than continually issue ineffective commands. The appropriate message depends on the genre and urgency. Do not turn every exception into an intrusive modal; keep the information connected to the affected task and preserve approved visual language.

## Evaluate the retained decision

Ask what meaningful judgment remains with the player. Reducing execution burden can preserve strategic choices, but it can also remove the activity players came to enjoy. Compare the intended decision before and after delegation. A reduction in input count is a mechanical measure; it does not prove improved engagement, fairness or accessibility.

A future test should include a participant explaining what the policy is doing and correcting an exception. Observe whether the participant can predict and recover from the system's actions. Record actual errors and correction effort rather than inventing a satisfaction score. No such test ran during this research.

## Gates and Claude prompt

Pass the design stage when policy, authority, reserved decisions, exceptions, override and stop behavior are explicit. Pass implementation only after the stated conditions are executed and the resulting actions match the contract. Pass usability only after appropriate player evaluation. These are separate gates, not one promise of effortless play.

Prompt: Specify this delegated control by policy, allowed actions, exceptions and player override. Identify which strategic decisions remain with the player and how unmet goals are communicated. Compare ordinary, depleted-resource, urgent-order and manual-intervention cases. Preserve SMASH's current scope and avoid adding combat automation. Do not infer actual behavior or player benefit from a preset menu screenshot.

Related: [Track index](INDEX.md), [Source ledger](SOURCES.md), [Make assistance boundaries understandable in racing and simulation](18%20Make%20assistance%20boundaries%20understandable%20in%20racing%20and%20simulation.md), [Budget progression rewards by the decisions they unlock](25%20Budget%20progression%20rewards%20by%20the%20decisions%20they%20unlock.md), [Review input burden across a complete play sequence](27%20Review%20input%20burden%20across%20a%20complete%20play%20sequence.md), [Make reversible actions explain their complete scope](39%20Make%20reversible%20actions%20explain%20their%20complete%20scope.md), [Design shared resources for cooperation under disagreement](49%20Design%20shared%20resources%20for%20cooperation%20under%20disagreement.md), [Preserve command intent when adapting complex controls to a controller](67%20Preserve%20command%20intent%20when%20adapting%20complex%20controls%20to%20a%20controller.md)
