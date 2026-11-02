from author import add

add(67,'Preserve command intent when adapting complex controls to a controller',['S68'],r'''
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
''',[9,18,27,39,46,70])

add(68,'Make invalid actions recoverable without losing interface context',['S70'],r'''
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
''',[9,24,39,40,46,67])

add(69,'Treat spectator and replay presentation as an audience-specific state handoff',['S70'],r'''
## Evidence anchor

The shared [Riot 10.07 release record](https://playvalorant.com/en-gb/news/valorant-patch-notes-10-07/) includes an observer/spectator duration correction, lingering presentation fixes and a console match timeline feature. Its relevant text was read, but no replay, spectator session or screenshot from that article was viewed. These historical records motivate an original review method; they do not establish how SMASH currently replicates state.

## Original production distinction

A player experiences an event from its beginning. A spectator may enter halfway through it. A replay viewer may jump backward or forward. Those audiences need different ways to reconstruct the same relevant state. Simply replaying the original start effect on every viewpoint change can make an ability seem to restart, double a sound or report the wrong remaining duration.

Define the audience contract before designing a shared HUD. What information may an active player see? What may a teammate, eliminated player, free camera or replay viewer see? Which facts are intentionally hidden? A clear spectator view is not permission to reveal that information to every active player. Treat role and mode as part of the presentation input.

## Worked ability handoff

Consider a hypothetical timed ability already in progress when an observer selects its owner. The observer needs a truthful current state, not necessarily the same entrance animation the player saw earlier. The design record should distinguish start history, current status, remaining condition and ending behavior. Do not infer the remaining duration from the length of a decorative animation; use the actual authoritative contract in a future implementation.

Create cases for entering the view before activation, during the ability, after cancellation and after the actor is removed. Add rapid viewpoint switching. Ask whether old HUD elements, sound loops, targeting overlays or camera modifiers persist across the switch. A clean static screenshot cannot establish that cleanup occurred; actual transitions and relevant state evidence are required.

In a replay, jumping to a later point introduces another distinction. Some presentation can be reconstructed from current state, while a past impact may belong only in event history. Repeating every historical sound after seeking would be misleading. The appropriate behavior depends on the replay's purpose; a coaching timeline, cinematic capture tool and live broadcast do not need identical interfaces.

## SMASH and other genre adaptations

For SMASH, begin with the approved player presentation and current ability rules. A spectator tool, if later requested, should report those rules faithfully. It should not become a reason to change ability durations, accepted locomotion or the visual theme. Character-specific cinematic presentation remains the art track's responsibility; this study concerns what state an audience receives when its perspective changes.

For a strategy game, selected armies and hidden information require explicit audience rules. For a racing replay, camera changes should not imply that a vehicle's actual control state changed. For a horror broadcast, developer diagnostic overlays should not accidentally become part of the intended audience experience. Each genre needs a deliberate distinction between helpful explanation and exposure of information the design withholds.

## Failure signatures and acceptance

Repeated activation on viewpoint changes suggests replayed event triggers, but could also be an intentional entrance treatment that needs clearer meaning. Incorrect timers may come from stale state, local clock assumptions or a wrong source field. Effects remaining after a switch may reflect missing cleanup or shared ownership. Record alternatives before prescribing a specific architecture.

Accept the design stage when audience permissions, state reconstruction and cleanup obligations are explicit. Accept delivery only after viewpoint changes, seeking if supported, and interrupted actions are actually tested. Do not certify spectator fidelity from the normal player view alone.

Prompt: Review this perspective change as a state handoff. Separate historical events, current state, audience permissions and cleanup. Identify which presentation should reconstruct and which should not replay. Preserve gameplay rules and approved styling. Request actual viewpoint-switch evidence, and report any unknown replication or timing behavior instead of inventing it.
''',[1,16,22,41,44,64])

add(70,'Make delegated gameplay controls expose their policy and exceptions',['S68'],r'''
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
''',[18,25,27,39,49,67])
