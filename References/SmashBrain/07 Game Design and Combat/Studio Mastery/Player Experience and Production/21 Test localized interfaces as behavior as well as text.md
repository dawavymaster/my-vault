---
title: "Test localized interfaces as behavior as well as text"
date: 2026-10-25
tags: [studio-mastery, player-experience, production-study]
evidence: primary-text-and-one-diagram-study-and-original-proposed-experiment
implementation_tested: false
---
# Test localized interfaces as behavior as well as text

## Primary anchor

Microsoft's globalization guidance discusses variable text length, reading direction and separating localizable resources from code. Bungie's localization issue page records examples involving wrong instructions, missing text or audio and interface loading problems. Both bodies were read. The Bungie list is evidence of reported failure categories, not a claim that each old issue remains reproducible today. [Microsoft guidance](https://learn.microsoft.com/en-us/windows/apps/design/globalizing/globalizing-portal) and [Bungie issue record](https://help.bungie.net/hc/en-us/articles/360048722292-Destiny-2-Known-Localization-Issues).

## One primary UI example actually inspected

David Candland's [2016 Bungie deck](https://media.gdcvault.com/gdc2016/Presentations/Candland_David_Tenacious_Design_and.pdf) discusses localization on PDF pages 41–51. [Rendered page 45](Records/References/Bungie-UI-Localization-45.png) shows three equal-width controls containing different strings; the wide-letter row visibly overflows while narrow letters occupy less space. This supports checking rendered width instead of relying on character count. It does not authorize copying that visual style into Theme089, and no talk or interface was played.

## Original production problem

A translated label can fit perfectly and still tell the player to do the wrong thing. A correct translation can also become unusable if a menu clips it, changes order unexpectedly or loses focus during a language switch. Review semantic correctness, layout and interaction as independent dimensions. A screenshot of English text does not settle any of them for another language.

Create a small string contract for an ability card, an unavailable-action message, a reward description and a settings option. Record the exact meaning, the player decision it supports, variable values and terminology that must remain consistent. Provide context to the reviewer: where the text appears and what happens before and after it. An isolated string such as “charge” may refer to an attack, a resource or a payment; the word alone is insufficient evidence.

Treat AI-generated translation as a draft requiring appropriate language review. Do not label it verified because it is fluent or because a second model agrees. The person or method checking it needs access to the gameplay meaning. For critical instructions, ask the reviewer to explain what action the text asks for and compare that explanation with the actual behavior.

## A layout and state matrix

Test representative short and long strings, supported writing systems, variable values and the current target displays. Include selected, focused, unavailable, loading and error states. A card may look fine until an explanation wraps into the action area. A truncation that hides a decorative title differs from one that hides a restriction; classify the consequence before choosing a remedy.

For SMASH, Theme089/Inked Steel and protected ability-card text sizes remain constraints. Do not solve every overflow by shrinking X/C/V/G/Q labels or replacing the approved design with generic rounded cards. Investigate spacing, grouping, available width or approved wording first. If the constraints genuinely conflict, report the concrete case rather than silently changing the design. Voice-line subtitles remain plain white text without a background.

Review language switching as an interaction, not only a fresh launch. Check whether the selected item, setting values and current task remain understandable. Test fallback behavior when a string or voice asset is unavailable. The fallback should avoid inventing a new gameplay meaning. This note does not prescribe unsupported Roblox APIs; implementation support must be verified separately.

## Cross-channel consistency

Compare the displayed term, spoken term, control hint and relevant tutorial reference. A polished voice line that names an action differently from the menu can create unnecessary learning work. Likewise, a localized numerical description should describe the same current contract as the source language. Keep a revision link between the gameplay change and the affected text so old instructions do not survive unnoticed.

Do not infer a player's language from their region or assume every player uses one language across all communication. The project should define supported choices and test them deliberately. This is an interface design requirement, not a demographic conclusion about the audience.

## Failure signatures and acceptance

- **Fluent but wrong:** natural text describes the wrong action, target or condition. Review meaning with gameplay context.
- **Layout-only approval:** fitting strings are accepted without checking interaction states. Expand the matrix.
- **Switch regression:** changing language loses text, selection or a usable route back. Test the transition.
- **Terminology drift:** UI, audio and tutorials use conflicting names. Maintain a shared semantic contract.
- **Unauthorized shrink:** protected typography changes to conceal overflow. Preserve the owner's constraints and escalate the actual conflict.

Accept a localized flow only for the languages, states and devices actually evaluated. No translation, language review or runtime check occurred here. The result is a production protocol and proposed matrix, not a claim of multilingual readiness.

## Claude prompt

“Create a semantic contract for these strings, with context and stable gameplay terminology. Review meaning, layout and language-switch behavior separately. Preserve Theme089, protected sizes and subtitle styling. Label machine translations as drafts and report evaluated languages and states precisely. Do not infer correctness from fluency or a single screenshot.”

Related: [Track index](INDEX.md), [Source ledger](SOURCES.md), [Test onboarding through unassisted transfer](07%20Test%20onboarding%20through%20unassisted%20transfer.md), [Build a UI grammar around decisions rather than borders](09%20Build%20a%20UI%20grammar%20around%20decisions%20rather%20than%20borders.md), [Preserve essential information across access needs and game modes](11%20Preserve%20essential%20information%20across%20access%20needs%20and%20game%20modes.md), [Make assistance boundaries understandable in racing and simulation](18%20Make%20assistance%20boundaries%20understandable%20in%20racing%20and%20simulation.md), [Plan a social games growth without spending its reliability](20%20Plan%20a%20social%20games%20growth%20without%20spending%20its%20reliability.md), [Deliver sound assets with behavioral contracts and reviewable variants](22%20Deliver%20sound%20assets%20with%20behavioral%20contracts%20and%20reviewable%20variants.md)
