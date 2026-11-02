---
title: "Preserve command intent when adapting complex controls to a controller"
date: 2026-10-25
tags: [studio-mastery, player-experience, production-study]
evidence: primary-text-and-official-static-image-review-with-original-exercise
implementation_tested: false
---
# Preserve command intent when adapting complex controls to a controller

## Primary source capsule and still

[World's Edge's console-production account](https://www.ageofempires.com/news/age-of-empires-iv-embarks-on-a-new-journey-to-playstation-5-starting-november-4th/) describes context-sensitive menus, economic delegation and console-specific teaching. One [official interface still](Records/References/AgeIV-Console-UI-Official.webp) was inspected: resource information sits above the world, category controls below, and a map at the lower right. No menu was operated. The article's promotional claims about ease and performance are not adopted as measured findings.

## Original production distinction

Adapting controls is more than assigning keyboard commands to buttons. The player must still understand what is selected, what action a command will perform, what target it will use, and whether that action has been committed. Reducing the number of inputs can help execution while making those relationships less visible. The review must preserve the player's intent through the entire command sequence.

Use a command contract with subject, action, target, cost, confirmation and cancellation. The subject is the object or group being controlled. The action may change with context, but the interface should not silently substitute a different subject while the player is choosing. A visible command label and an internal selection state need to agree at the moment of commitment, not merely when the menu first opened.

## Worked strategy exercise

Imagine a Roblox strategy prototype with workers, buildings and a selected resource. A context menu offers gather, construct and inspect. In one scenario, the player changes selection while the menu is open. In another, the resource disappears before confirmation. In a third, a worker is unavailable. State what each command should do, what should be disabled or revised, and how the player can recover without losing their larger plan.

Do not accept a click-count reduction as sufficient evidence of improvement. A single command that selects an unexpected worker and places an unintended building may be faster to issue but more expensive to understand and undo. Compare actual task completion, errors, correction effort and player explanation. Keep automation effects separate from menu-navigation effects so a test does not attribute the wrong benefit to the interface.

For SMASH, this method applies narrowly to any existing contextual interaction or supported-device flow. It does not authorize replacing the approved ability cards with radial menus or changing fixed combat bindings. The broader strategy example belongs to genre learning, while the live fighter's accepted UI remains intact.

## Stable meaning across modes

Map each control to its current mode and provide a clear way to leave temporary modes. A controller input used to select a menu item may have a combat meaning when the menu closes. Review the exact boundary so the closing input does not unintentionally trigger the gameplay action beneath it. A screenshot cannot establish that boundary; it requires an input sequence and runtime evidence.

Also test a return from a notification, pause or device switch. The visible focus should identify where the next action goes. If a menu restores an old selection after the world changes, the player may commit an obsolete order. Decide which state is restored and which must be refreshed, then make that behavior explicit in the handoff.

## Failure signatures and acceptance

Failure signatures include commands applying to an unseen selection, context choices moving under the thumb, confirmation using stale costs, and a return from another screen leaving no reachable focus. Diagnose whether the problem is selection ownership, context refresh, focus navigation or the command itself. A new visual skin will not resolve a mismatch between those states.

Accept the paper design when each command has a subject/action/target contract and a defined recovery path. Accept the interaction only after representative sequences run on the supported device. Do not infer competitive fairness, access success or responsiveness from the official reference still or from a list of fewer button presses.

Prompt: Adapt this command sequence to the supplied device without changing its strategic intent. Track subject, action, target, cost, confirmation and cancellation through selection changes and interruptions. Preserve SMASH's approved UI where applicable. Return one concrete mode-boundary risk, one bounded revision and the actual sequence needed to validate it. Do not claim usability from a static menu layout.

Related: [Track index](INDEX.md), [Source ledger](SOURCES.md), [Build a UI grammar around decisions rather than borders](09%20Build%20a%20UI%20grammar%20around%20decisions%20rather%20than%20borders.md), [Make assistance boundaries understandable in racing and simulation](18%20Make%20assistance%20boundaries%20understandable%20in%20racing%20and%20simulation.md), [Review input burden across a complete play sequence](27%20Review%20input%20burden%20across%20a%20complete%20play%20sequence.md), [Make reversible actions explain their complete scope](39%20Make%20reversible%20actions%20explain%20their%20complete%20scope.md), [Test accessibility settings as combined interaction states](46%20Test%20accessibility%20settings%20as%20combined%20interaction%20states.md), [Make delegated gameplay controls expose their policy and exceptions](70%20Make%20delegated%20gameplay%20controls%20expose%20their%20policy%20and%20exceptions.md)
