---
title: "Re-teach inference when social game rules change"
date: 2026-10-25
tags: [studio-mastery, player-experience, production-study]
evidence: primary-text-and-one-diagram-study-and-original-proposed-experiment
implementation_tested: false
---
# Re-teach inference when social game rules change

## Primary anchor

Innersloth's November 2021 update introduces configurable roles, including a crewmate who can use vents and an impostor who can change appearance. The same post documents cosmetic progression, account considerations and changed controls. The main post was read and one officially embedded role-settings still was inspected; the trailer was not viewed. This is historical documentation, not a current-client test or evidence that players understood the update. [Official update](https://www.innersloth.com/new-roles-cosmicubes-out-now-emergency-meeting-33/).

## Inspected configuration, bounded meaning

The [official still](Records/References/Among-Us-Role-Settings-Official.png) shows four role rows, count and percentage controls, and a selected-role explanation at right. Engineer is pictured with count zero and zero percent; Shapeshifter shows one and seventy percent. These are visible values in one historical image, not defaults, tested probabilities or proof that players read the settings. No interface was operated.

## Original production problem

An update can preserve a familiar action while changing what that action means. In a social deduction game, a previously reliable clue may become ambiguous. In an arena fighter, a new defensive mechanic may change what a familiar pose predicts. Returning players can therefore be confidently wrong even when they already know the controls.

Create an inference migration table. For each changed rule, list the old observation, the old conclusion, the new possible explanations and the information available in the current session. Distinguish a deliberate ambiguity from an accidental missing explanation. The goal is not to eliminate deception in a deduction game; it is to make the boundaries of legitimate inference understandable.

## Hypothetical social-mode exercise

Suppose a fictional party game once treated entering a restricted passage as strong evidence of a hidden role. A new public role may also use that passage. Before shipping the update, test a returning player's interpretation with the new role enabled, disabled and configured at an unfamiliar probability. The exercise should state the actual setting rather than assume all servers share one ruleset.

Ask players what they observed, what they concluded and what would change their mind. Do not coach the correct answer during the first observation. A mistaken conclusion can reveal a stale mental model, an unreadable session setting or an intentional gamble. These should not all be labeled failure to read patch notes.

Use a concise session-level explanation of changed possibilities where appropriate. Avoid burying the only meaningful rule change in a long news feed. Preserve surprise about which player owns a role while making clear which roles can exist. The same distinction applies to a hypothetical SMASH mode with altered objectives: rules should be knowable without exposing hidden tactical information.

## Configuration is part of the product

Configurable games have multiple experiences, not one default experience plus irrelevant options. A host's setting can change the meaning of an action for everyone else. Review the path from configuration to joining, observing, acting and reporting a result. A preset name alone may be insufficient if settings were changed afterward.

Do not solve this by forcing a large modal explanation every round. Investigate the smallest reliable presentation that reaches the affected participant at the needed moment. For SMASH, use the current approved UI language and preserve protected text sizes; this note authorizes no theme redesign. A rule explanation must remain truthful when settings differ from defaults.

## Content and economy boundaries

An update may also introduce cosmetics and progression. Keep its gameplay explanation separate from its purchasing explanation so a player does not mistake a paid appearance for a new mechanical capability. Any proposed economy needs transparent earning and ownership rules, but this note does not recommend copying the historical currencies or account flow from another product.

For trend-driven games, novelty should not erase the shared understanding that makes social play possible. A new joke skin, movement pose or disguise can alter recognition even when it has no programmed power. Review silhouette, voice and visual affordances in context. “Cosmetic only” in code does not automatically prove perceptual equivalence.

## Acceptance and Claude prompt

Fail an update review that checks only new-player instruction, assumes returning players read announcements, or ignores nondefault configurations. Pass the proposed migration plan when it identifies changed inferences, explains session possibilities and tests both returning and unfamiliar participants. No actual comprehension test was conducted in this session.

Prompt: “List the conclusions an experienced player could now draw incorrectly from familiar actions. Separate intentional hidden information from rules the session must communicate. Design a minimal explanation and three configuration cases. Preserve current UI and mechanics, and do not equate a cosmetic label with proven perceptual fairness.”

Related: [Track index](INDEX.md), [Source ledger](SOURCES.md), [Turn a trend premise into a replayable social round](06%20Turn%20a%20trend%20premise%20into%20a%20replayable%20social%20round.md), [Test localized interfaces as behavior as well as text](21%20Test%20localized%20interfaces%20as%20behavior%20as%20well%20as%20text.md), [Define what social presence is allowed to change](24%20Define%20what%20social%20presence%20is%20allowed%20to%20change.md), [Design shared resources for cooperation under disagreement](49%20Design%20shared%20resources%20for%20cooperation%20under%20disagreement.md)
