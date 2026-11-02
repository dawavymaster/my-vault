---
title: "Make the first session understandable on every input"
date: 2026-10-17
verified_utc: 2026-10-18
tags: [studio-playbook, player-experience, onboarding, accessibility, mobile]
status: researched-decision-guide
implementation: false
evidence: official-documentation-and-original-proposed-protocol
---

# Make the first session understandable on every input

Related: [Player experience index](INDEX.md)

## Define understanding as an action and an explanation

The first session should help a newcomer enter a real, understandable fight and discover a reason to try another. Completing a sequence of highlighted buttons is weaker evidence. A player may click everything without understanding what their hero can do, why an attack failed or how to return after defeat. Plan a small set of observable capabilities and ask the player to explain one result in their own words. Keep completion, comprehension and enjoyment separate.

Roblox’s onboarding guidance recommends teaching essential controls and the core loop through a quick, meaningful introduction. Treat its examples as design options, not a mandatory tutorial duration or proof that a completed introduction causes later return. [Official onboarding guide](https://create.roblox.com/docs/production/game-design/onboarding).

Use the current documented PLAY, voting, hero selection and round flow. Older notes describe test-spawn paths and earlier timings; do not reinstate those because they appear convenient for a tutorial. Verify the current build before designing an onboarding overlay. The approved Theme089/Inked Steel presentation and locomotion remain protected. This guide proposes review protocols; it does not authorize a menu redesign, new practice mode or publication.

## Build an orientation path around the real game

Map the newcomer’s uncertainties in order: where am I, what can I do now, which selection is usable, how do I enter combat, what happens when I lose, and what progress was retained? A useful first task should answer more than one uncertainty through play. For example, entering the next available round with an available hero can establish selection, readiness and the transition into the arena without forcing a store visit first.

Do not present all sixty documented public heroes as sixty equally urgent lessons. Offer a small, clearly explained starting choice using currently available access, while leaving the full approved selection discoverable. Distinguish “easy to begin using” from “objectively best” or “only viable free choice.” A favorite character that is unavailable needs an honest explanation and an accessible way to continue playing, not a misleading equip affordance or pressure to purchase before learning.

For the first attack, show only the cue needed for the next decision. If a player presses an unavailable ability, distinguish cooldown, invalid state, lack of target and an input that was never received. Repeating the same generic hint after every failure can make the system appear broken. A contextual explanation should disappear when irrelevant and should not cover the opponent or consume the movement input needed to respond.

## Treat input transitions as a state change

Roblox supports multiple input families. Its current input documentation recommends detecting `UserInputService.PreferredInput`, which can change with connected devices and recent interaction. It also documents reserved platform inputs. A touch-capable screen alone does not prove that touch is the player’s current control method. [Official input documentation](https://create.roblox.com/docs/input).

The proposed test starts on touch, connects or uses a gamepad, then changes to keyboard and mouse where the device supports it. Prompts should match the active interaction without duplicating actions or leaving a held input stuck. A currently open selection screen must remain navigable after the change. Do not automatically swap the approved movement model or create an RMB ability: Q and the owner’s character-specific movement rules remain the design contract on keyboard, with equivalent approved actions mapped for other inputs.

On a phone, inspect physical thumb occlusion, not just a desktop screenshot of the interface. Have a tester move, adjust camera and attempt an ability in the same encounter. Record whether a required simultaneous action is physically awkward, whether a thumb covers the target and whether feedback is visible while the control is pressed. Check different hand positions and relevant screen sizes. These observations may justify a scoped future layout change, but do not assume that shrinking the desktop layout is a complete mobile solution.

## Preserve information across accessibility choices

Roblox documents `GuiService.PreferredTextSize`, `PreferredTransparency` and `ReducedMotionEnabled`. `TextScaled` text does not use the preferred text-size value, and size constraints can limit enlargement. Reduced motion expresses a preference for reduced UI animation; it does not automatically repair camera shake, world flashes or combat effects. The guide also recommends information that does not depend exclusively on color or audio. [Official accessibility guidance](https://create.roblox.com/docs/production/publishing/accessibility).

Use those facts to define checks rather than claim compliance. At enlarged text settings, confirm that hero names, cooldown explanations and the route back from results remain readable and actionable. Combine color with shape, labels or stable placement for critical states. With sound muted, check whether a player can still identify readiness and confirmed outcomes. With unnecessary UI motion reduced, preserve the order and meaning of state transitions rather than replacing every transition with an ambiguous flash.

Separately propose world-effect comfort options for review: less camera shake, less intrusive flash and reduced decorative density. These must preserve threat origin, direction and relevant timing so an option does not become a competitive disadvantage. Such world controls require their own implementation and validation; the documented UI preference does not supply them automatically. For Flash, do not restore the owner-rejected see-through afterimages as an accessibility fallback.

## Make defeat, skipping and returning understandable

A first defeat can reveal whether the player understands the game. Ask what they believe caused it before explaining. If they attribute it to a locked hero when the real issue was entering a crowded fight, the next intervention should clarify the event, not sell the hero. Offer the next actionable route and a concise explanation of earned progress. Avoid a mandatory lecture while their friends have already entered the next round.

Allow an introduction to be skipped or resumed without marking unobserved skills as demonstrated. A returning player may need only the changed control or move explanation. Rejoining after disconnect should not duplicate rewards, hide the real round state or replay a long reveal before they can act. Existing reward and ownership systems remain authoritative; a tutorial animation must not become the transaction that grants the reward.

Keep bot and human encounters distinct in research. A scripted or forgiving bot can help introduce an action but may conceal the pressure of camera control, target switching and unpredictable opponents. Do not claim the player has learned human combat because a bot exercise succeeded. Include a bridge observation: can the player identify a similar opportunity against a human without a new wall of instructions?

## Instrument progress without manufacturing comprehension

Roblox funnel events are server-side and available in published experiences, not client or Studio event delivery. Skipping forward in a funnel automatically completes earlier steps, and repeated steps can still consume logging rate limits. Funnel filters use the first step’s attributes. These semantics matter when interpreting progress or device changes. [Official funnel-event documentation](https://create.roblox.com/docs/production/analytics/funnel-events).

Therefore, proposed evidence should separate `instruction_presented`, a verified action outcome and a human comprehension observation. These names are design sketches, not implemented events or an API schema. A completed onboarding funnel can describe a path through the product; it must not be reported as proof that every earlier skill occurred. Maintain separate validated outcome evidence when order is optional. Record a device change explicitly in a suitable bounded investigation rather than expecting a funnel’s entry filter to describe every later action.

## Human protocol and rejection scenarios

Recruit people with relevant differences in input familiarity, fighter experience and source-character familiarity. Give a neutral task—enter a fight and show one action you understand—then observe without coaching. Ask what they expect before pressing an unfamiliar control and what they think happened afterward. Record interventions; a task completed after instruction is not unassisted success. Do not report a convenience sample as representative of all Roblox players.

A candidate fails if enlarged text hides the continue action, a device switch triggers duplicate moves, skipping consumes or grants unintended rewards, a tutorial resurrects removed test spawning, or comfort settings remove essential threat information. The candidate remains uncertain if only emulation was checked and no physical touch interaction was observed. Define supported-device and usability targets before the test using the project’s actual baseline rather than importing a universal conversion target.

For efficient Claude work, retrieve the single flow being changed, the approved UI rules, the matching control contract and the exact failed session moment. Request one proposed correction and one regression scenario. Reuse a compact first-session test script across revisions. That reduces repeated setup while keeping actual human observation and device verification as necessary evidence.

## Related

- [Player experience index](INDEX.md)
- [Ordinary fight review](01%20Prove%20the%20ordinary%20fight%20is%20worth%20repeating.md)
- [Analytics interpretation](04%20Measure%20enjoyment%20without%20confusing%20it%20with%20retention.md)
- [First actionable moment](../../Development%20Studies/Player%20onboarding/The%20first%20actionable%20moment.md)
- [Skipping and resuming](../../Development%20Studies/Player%20onboarding/Skipping%20and%20resuming%20instruction%20safely.md)
- [First defeat](../../Development%20Studies/Player%20onboarding/The%20first%20defeat%20as%20a%20learning%20opportunity.md)
- [Accessibility before overload](../../Development%20Studies/Player%20onboarding/Accessibility%20choices%20before%20overload.md)
- [Match flow and dated changes](../../SMASH%20Systems/Match%20flow.md)
- [Camera and controls](../../SMASH%20Systems/Camera%20and%20controls.md)
- [Menus and UI](../../../11%20UI%20and%20UX/SMASH%20Production/Menus%20and%20UI.md)
- [The Flash](../../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/The%20Flash.md)
- [Rewards independent of reveal](../../Development%20Studies/Economy%20and%20progression/Reward%20grants%20independent%20of%20reveal%20animation.md)
