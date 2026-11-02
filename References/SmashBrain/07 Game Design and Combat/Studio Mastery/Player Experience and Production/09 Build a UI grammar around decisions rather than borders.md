---
title: "Build a UI grammar around decisions rather than borders"
date: 2026-10-25
tags: [studio-mastery, player-experience, production-study]
evidence: primary-text-study-and-original-proposed-experiment
implementation_tested: false
---
# Build a UI grammar around decisions rather than borders

## Evidence boundary

Housemarque UX director Johannes Koski describes Returnal's interface as a gameplay-first system: important information belongs near attention, less urgent information can sit farther out, and hierarchy was iterated alongside the game's visual identity. The article also describes accessibility settings with previews. This is a primary text study, not a visual inspection of the game or a Roblox performance result. [Primary interview](https://blog.playstation.com/2021/05/11/unpacking-returnals-ux-design-gameplay-first-ui-retro-futuristic-tech-and-accessibility/).

## Original production problem

A screen can look consistent because every object sits inside the same rounded outlined box, yet leave the player unsure what matters. The current owner explicitly rejects generic thin-outline rounded cards, pills and corner glints. Theme089/Inked Steel remains the approved direction. The practical task is therefore to establish a hierarchy from information and behavior while respecting that art direction, not to decorate every rectangle with more effects.

Start with a decision map rather than a screenshot mood board. For each state, record what the player must decide, what evidence supports the decision, and what can wait. In active combat, actionable readiness, immediate danger and current targeting may matter more than account progression. In a character selection screen, identity, availability and selection confirmation may matter more than momentary combat statistics. These are proposed categories; inspect the existing screen before deciding which signals actually belong there.

Separate persistent state from change notification. A cooldown readout may continuously describe a state; a restrained ready cue may announce the transition. Rendering both at maximum emphasis for the entire match destroys that distinction. Similarly, an unavailable action needs a reason when the player requests it, but it does not necessarily need a permanent explanatory paragraph in the center of combat.

## A controlled composition experiment

Prepare three layouts containing exactly the same information and the approved typography sizes. Vary placement, grouping, negative space, value contrast and emphasis timing. Do not add a fashionable border system as a substitute for these decisions. Keep the existing ability-card X/C/V/G/Q text sizes protected. Record what differs, so a reviewer can connect a comprehension result to a real design change.

Give a participant one concrete question at a time: identify the usable ability; identify whether a selection succeeded; explain why an action cannot be used; recover from opening the wrong panel. Use the real interaction context when available. An isolated still can test discoverability but cannot establish whether the information competes with motion during combat. Record the viewing condition, device, coaching and wrong answers instead of collapsing them into a vague beauty score.

Then test a high-demand state with several simultaneous changes. Inspect whether the same critical information remains discoverable. Add one transition at a time to find the first source of confusion. If the player can find an ability only while nothing else is happening, the quiet-screen result is insufficient.

The approved voice-line subtitle treatment is plain white text with no background. Do not quietly replace that with a panel because an external game uses one. If readability is weak, document the scene and investigate permitted placement, timing or other approved presentation choices; an unresolved conflict must remain visible rather than becoming an unauthorized redesign.

## Failure signatures and acceptance

- **Uniform emphasis:** every label is bright, animated or outlined; no clear first read emerges. Remove competing emphasis before adding another highlight.
- **State ambiguity:** selected, hovered, focused and unavailable items appear interchangeable. Define each state's meaning and inspect transitions using mouse, controller and touch where supported.
- **Decoration-driven approval:** reviewers praise polish but cannot answer the screen's decision questions. Return to the decision map.
- **Screenshot-only confidence:** a static comparison passes while moving gameplay hides readiness cues. Require a contextual review before accepting the combat interface.

Pass the composition stage when reviewers can explain the hierarchy, identify the active state without coaching, and trace each prominent element to a player decision. Fail if the proposed design violates the owner's UI constraints, silently changes protected text sizes, or claims accessibility or playability from a still alone. No user study or implementation has been performed for this note.

## Compact Claude review prompt

“Read the current UI constraints and inspect the actual screen. List its three most important decisions, map each visible element to a decision, and identify competing emphasis. Propose the smallest revision inside Theme089/Inked Steel. Preserve protected text sizes and plain white subtitles without a background. Supply state-transition checks and a contextual comprehension experiment; distinguish a proposed result from an observed one.”

Related: [Track index](INDEX.md), [Source ledger](SOURCES.md), [Separate a correct hit from an understandable hit](01%20Separate%20a%20correct%20hit%20from%20an%20understandable%20hit.md), [Test onboarding through unassisted transfer](07%20Test%20onboarding%20through%20unassisted%20transfer.md), [Give important sounds a job and a concurrency budget](10%20Give%20important%20sounds%20a%20job%20and%20a%20concurrency%20budget.md), [Preserve essential information across access needs and game modes](11%20Preserve%20essential%20information%20across%20access%20needs%20and%20game%20modes.md), [Accept art and animation through comparable evidence](12%20Accept%20art%20and%20animation%20through%20comparable%20evidence.md)
