---
title: MDN — BCP 47 language tag
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/BCP_47_language_tag
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b81b91158b7b3cf735d5d4f3f7d44da5c39027515fa56bc6cdb3a578f0fea161
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 393
---

# MDN — BCP 47 language tag

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CanvasRenderingContext2D: lang property](../web-api/Web-API-CanvasRenderingContext2D-lang--3111255c54.md) · [Translator and Language Detector APIs](../web-api/Web-API-Translator_and_Language_Detector_APIs--2fcd2ba02a.md) · [`<track>` HTML embed text track element](../web-html/Web-HTML-Reference-Elements-track--87c55428c6.md) · [`lang` HTML global attribute](../web-html/Web-HTML-Reference-Global_attributes-lang--0d2ec34950.md) · [Temporal](../web-javascript/Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/BCP_47_language_tag) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/bcp_47_language_tag/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/bcp_47_language_tag/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

A **BCP 47 language tag** is a string of characters that precisely specifies a human language in terms of the basic language, but also optionally the writing system and dialect. For example, `en` specifies English, but `en-GB` and `en-US` more precisely specify British English and American English, respectively.

BCP 47 language tags are used anywhere on the web platform where a feature has been designed to output different results depending on the specified language, enabling [internationalization](https://developer.mozilla.org/en-US/docs/Glossary/internationalization) support.

Examples include:

- The HTML [`lang`](../web-html/Web-HTML-Reference-Global_attributes-lang--0d2ec34950.md) attribute
- The HTML [track](../web-html/Web-HTML-Reference-Elements-track--87c55428c6.md) element
- The [Temporal](../web-javascript/Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md) object
- The [CanvasRenderingContext2D.lang](../web-api/Web-API-CanvasRenderingContext2D-lang--3111255c54.md) property
- The [Translator and Language Detector APIs](../web-api/Web-API-Translator_and_Language_Detector_APIs--2fcd2ba02a.md)

## BCP 47 syntax

The full BCP 47 syntax is specified in [RFC 5646](https://www.rfc-editor.org/rfc/rfc5646.html). It is capable of identifying extremely specific language dialects, but most usage is much simpler.

A language tag is made of hyphen-separated _subtags_, where each subtag indicates a certain property of the language. The three most common subtags are:

- Language subtag
  - : A 2-or-3-character code that defines the basic language, typically written in all lowercase. For example, the language code for English is `en`, and the code for Badeshi is `bdz`.
- Script subtag *[optional]*
  - : This subtag defines the writing system used for the language, and is always 4 characters long, with the first letter capitalized. For example, French-in-Braille is `fr-Brai` and Japanese written with the Katakana alphabet is `ja-Kana`.

    > [!NOTE]
    > If the language is written in a highly typical way, like English in the Latin alphabet, there is no need to use this subtag.

- Region subtag *[optional]*
  - : This subtag defines a dialect of the base language from a particular location and is either two upper-case letters matching a country code or three numbers matching a non-country area. For example, `es-ES` is for Spanish as spoken in Spain, and `es-013` is Spanish as spoken in Central America. "International Spanish" would just be `es`.

The script subtag precedes the region subtag if both are present — `ru-Cyrl-BY` is Russian, written in the Cyrillic alphabet, as spoken in Belarus.

## See also

- [List of common primary language subtags](https://en.wikipedia.org/wiki/IETF_language_tag#List_of_common_primary_language_subtags)
- [RFC 5646: Tags for Identifying Languages](https://datatracker.ietf.org/doc/html/rfc5646): where BCP 47 language tags are specified.
- [Choosing a Language Tag](https://www.w3.org/International/questions/qa-choosing-language-tags): W3C guide on choosing the right language tag.
- [BCP 47 language subtag lookup](https://r12a.github.io/app-subtags/): look up subtag codes for a language.
