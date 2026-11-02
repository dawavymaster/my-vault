---
title: "Preserve essential information across access needs and game modes"
date: 2026-10-25
tags: [studio-mastery, player-experience, production-study]
evidence: primary-text-study-and-original-proposed-experiment
implementation_tested: false
---
# Preserve essential information across access needs and game modes

## Evidence boundary

Naughty Dog's accessibility feature account describes configurable presets, control options, motion adjustments, alternative cues and an audio cue glossary for The Last of Us Part II. The game also offers single-player assistance settings. That is evidence of a deliberate configuration and explanation workflow, not evidence that each feature transfers unchanged to a competitive Roblox arena. No embedded footage or audio was reviewed. [Primary feature account](https://www.naughtydog.com/blog/the_last_of_us_part_ii_accessibility_features_detailed).

## Original design task

Accessibility work starts with the information or action a player needs, not a list of impressive settings. Identify the task, the barrier, the proposed alternative and any interaction with competition. A player may need to recognize readiness, locate a threat, understand dialogue, hold an input or tolerate camera motion. These are different problems and should not be grouped into a single “accessible mode” without explanation.

For every essential signal, write its meaning in plain language. “Danger approaching from the left” is meaning; “red edge flash” is one implementation. This distinction makes it possible to evaluate another presentation without accidentally removing the information. Check whether the alternative arrives at a useful time and carries enough specificity. A generic alert that says something happened is not equivalent to a cue that enables a timely response.

Separate access changes from difficulty changes and competitive advantages. A solo game's optional assistance is not an automatic model for a shared arena. If an alternative changes target acquisition, reveals otherwise hidden information or automates a tactical decision, flag the competitive consequence for a separate design review. Do not reject accessibility on that basis; investigate a representation that preserves the relevant information contract.

## A concrete review exercise

Take one hypothetical ability-ready cue and one incoming-threat cue. Write the exact information each provides under ordinary play. Review the existing visual, audible and textual channels, then propose alternatives only where a barrier is identified. The experiment is to compare task completion and comprehension under the selected conditions, not to simulate every disability or claim universal coverage.

Include a short learnable explanation of unfamiliar cues. A glossary or safe preview can help a player connect a signal to its meaning before high-pressure play. Test whether the explanation transfers to the actual encounter. Reading the label correctly in settings does not prove the player can distinguish the signal among effects during a match.

Test settings as a flow: find the option, understand its effect, preview or try it, return to play, and recover if it was not helpful. Preserve a route back to a usable state. Record input method, display and audio conditions, the participant's volunteered needs, and any researcher help. Do not turn a small convenience sample into a claim that the entire game is accessible.

The current Batman glide contract is hold Space, release to end, with no grapple-release flip. A general article about hold/toggle options does not authorize changing that behavior. Likewise, the owner's voice-line subtitles remain plain white text with no background; a source's background options do not override that request. Record a potential conflict as a design question with evidence, rather than silently changing an approved contract.

## Failure signatures and review gates

- **Checkbox completion:** a feature exists but the player cannot find or understand it. Review the configuration journey.
- **Late equivalence:** an alternative cue appears after the useful response window. Inspect timing, not merely presence.
- **Information asymmetry:** an option exposes more tactical information than intended. Review the shared information contract before release.
- **One-size preset:** a preset bundles helpful and harmful changes with no understandable adjustment path. Test the actual combinations.
- **Proxy certainty:** a developer briefly tries a setting and claims it proves another group's experience. Seek appropriate participant evidence and report limitations.

Pass a proposal when the task and barrier are explicit, the alternative preserves necessary meaning, conflicts are identified, and the test plan can reveal failure. Release acceptance requires actual implementation and relevant player evaluation; neither occurred here. A useful report should be comfortable saying “not evaluated” rather than substituting a broad compliance label.

## Compact Claude review prompt

“Identify essential information and actions in this flow. For each observed barrier, propose an alternative, explain information and timing equivalence, and flag competitive consequences separately. Preserve approved controls and presentation unless explicitly changed. Write a settings-discovery and transfer test with honest participant limitations. Distinguish source precedent, proposed adaptation and measured evidence.”

Related: [Track index](INDEX.md), [Source ledger](SOURCES.md), [Make counterplay visible at the moment it matters](02%20Make%20counterplay%20visible%20at%20the%20moment%20it%20matters.md), [Test onboarding through unassisted transfer](07%20Test%20onboarding%20through%20unassisted%20transfer.md), [Build a UI grammar around decisions rather than borders](09%20Build%20a%20UI%20grammar%20around%20decisions%20rather%20than%20borders.md), [Give important sounds a job and a concurrency budget](10%20Give%20important%20sounds%20a%20job%20and%20a%20concurrency%20budget.md), [Accept art and animation through comparable evidence](12%20Accept%20art%20and%20animation%20through%20comparable%20evidence.md)
