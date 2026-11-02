---
title: Localization as combat semantics
date: 2026-10-24
tags: [smash, studio-methods, localization, terminology, ui]
type: applied-study
source_mode: primary-documentation-text
implementation: false
---

# Localization as combat semantics

The primary source is [Valve's Steamworks localization guidance](https://partner.steamgames.com/doc/store/localization), read as a professional publishing and localization reference. Its bounded capsule appears in [Sources](SOURCES.md). Steam-specific distribution mechanisms are not instructions for Roblox. The workflow below is an original proposal for preserving SMASH's combat meanings across languages and presentation surfaces.

Start with a semantic glossary before translating strings. A glossary entry should name the concept, its gameplay meaning, what it does not mean, an example, and any protected spelling. Terms such as recovery, cooldown, stun, knockdown, guard, and parry cannot be treated as interchangeable dramatic words. A mistranslated distinction can teach an unavailable response. Character names and fictional ability titles may need a separate policy from explanatory text, especially when the same title appears in voice, UI, tutorials, and promotional material.

Use stable meaning identifiers behind the wording. A label can change without changing its intended concept, while two similar English phrases may represent different states. Include context for each string: speaker, audience, screen, maximum practical space, input placeholders, and the situation in which it appears. Do not send a translator an unexplained list of fragments. Avoid constructing important instructions by concatenating words whose order may differ by language. If the actual project already has a localization system, inspect it before proposing a replacement.

For a hypothetical Spider-Man move, distinguish a cosmetic title from a target restriction and a rejection reason. The title can carry personality. The restriction must explain eligibility. The rejection must explain the present failure without sounding like an unrelated cooldown. A translator should see a screenshot or clearly described state for each, plus the allowed vocabulary. If the user presses a remapped action, the string should reference the current action binding rather than hard-code a keyboard letter into every language version.

Perform a layout stress pass before commissioning large amounts of text. Use pseudolocalized strings to reveal clipping, line wrapping, missing glyphs, and rigid spacing. This is a layout test, not a substitute for native-language review. Include right-to-left behavior only if the project intends to support relevant languages and the actual interface can be inspected. Preserve the approved visual theme and protected ability-card type sizes; solve constraints through scoped layouts, wrapping, and concise language rather than globally shrinking or enlarging everything.

Review meaning in motion. A warning that appears for a short interval may be readable in one language and too dense in another. A subtitle can cover a character's contact pose or compete with a target indicator. A tutorial may refer to a screen position that changes after localization. Build test cases around the actual encounter, not only a spreadsheet of translations. If no localized build exists, mark these as planned checks. Do not declare a language supported merely because a set of strings was machine-translated.

Keep marketing and game support claims aligned. A localized trailer or description can attract players whose preferred language is not fully supported in gameplay. Specify what is translated: interface, teaching text, subtitles, voice, or only promotional material. Do not infer a player's language solely from their location. A project can prioritize a small number of well-reviewed languages while documenting others as future work. That decision should follow actual audience evidence and available review capacity, not invented market-size predictions.

Failure signatures include different words for the same defensive state, the same word for distinct states, outdated ability names in tutorials, literal key labels after remapping, and copy that fits only in an editor preview. Pass when the glossary, contextual strings, UI checks, and a qualified language review agree on the important combat concepts. Fail if the only evidence is automated translation completion. Record reviewer scope and unresolved phrases so the next update does not silently erase decisions.

**Claude production prompt:** Prepare a localization packet for these inspected combat states. Separate ability names, rules, and rejection messages. Provide a glossary, context, placeholders, and layout stress cases. Preserve approved UI. Mark machine-generated wording as draft and identify where native-language and in-context review are still required. Do not claim language support from untranslated or untested screens.

## Related

- [Ability state contract](08%20Ability%20UI%20as%20a%20state%20contract.md) defines the concepts to translate.
- [Hero production packets](15%20Hero%20content%20recipes%20and%20dependency%20records.md) keeps terminology attached to versions.
- [Trailer proof](18%20Trailers%20that%20prove%20the%20player%20experience.md) keeps external promises consistent.
- [Index](INDEX.md)
