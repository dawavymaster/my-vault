---
title: TextFilterTranslatedResult — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/TextFilterTranslatedResult.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextFilterTranslatedResult.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# TextFilterTranslatedResult

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextFilterTranslatedResult.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Holds the filtered source text and its filtered translations produced by
[TextService:FilterAndTranslateStringAsync()](TextService.md).


A [TextFilterTranslatedResult](TextFilterTranslatedResult.md) is the object returned by
[TextService:FilterAndTranslateStringAsync()](TextService.md). It bundles the filtered
source text together with filtered translations of that text into each
requested target locale.

Read [TextFilterTranslatedResult.SourceText](TextFilterTranslatedResult.md) and
[TextFilterTranslatedResult.SourceLanguage](TextFilterTranslatedResult.md) for the filtered original
text and its language, call
[TextFilterTranslatedResult:GetTranslationForLocale()](TextFilterTranslatedResult.md) to retrieve the
filtered translation for a single locale, or call
[TextFilterTranslatedResult:GetTranslations()](TextFilterTranslatedResult.md) to retrieve all of them
at once.

Instances of this class cannot be created, parented, or replicated; they are
only produced by the engine as the return value of the filtering call. That
call, [TextService:FilterAndTranslateStringAsync()](TextService.md), is deprecated, so
new work should filter and translate chat through [TextChatService](TextChatService.md)
instead.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "NotReplicated"]

**Memory Category:** Instances

## Properties

### TextFilterTranslatedResult.SourceLanguage

The language of the original text that was filtered.


The language string of the original text that was submitted to
[TextService:FilterAndTranslateStringAsync()](TextService.md). This is the source
language that the translations returned by
[TextFilterTranslatedResult:GetTranslations()](TextFilterTranslatedResult.md) were translated from.
This property is read-only.


**Type:** string

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["UI"]

### TextFilterTranslatedResult.SourceText

The filtered form of the original, untranslated text.


A [TextFilterResult](TextFilterResult.md) representing the filtered form of the original
text that was submitted to
[TextService:FilterAndTranslateStringAsync()](TextService.md), in its
[TextFilterTranslatedResult.SourceLanguage](TextFilterTranslatedResult.md). Use the returned
[TextFilterResult](TextFilterResult.md) to obtain the correctly filtered string for each
recipient before displaying the untranslated text. This property is
read-only.


**Type:** TextFilterResult

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["UI"]

## Methods

### TextFilterTranslatedResult:GetTranslationForLocale

Returns the filtered translation of the source text for the given locale.


Returns the filtered [TextFilterResult](TextFilterResult.md) for the translation of the
source text into `locale`, or `nil` if the result contains no translation
for that locale. The `locale` argument is normalized to its language
before lookup, so locale variants that share a language resolve to the
same translation.


**Parameters**

- locale (`string`): The locale identifier of the translation to retrieve.


**Returns**

- result (`TextFilterResult`): The filtered [TextFilterResult](TextFilterResult.md) for the requested locale, or
`nil` if the result contains no translation for it.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["UI"]

### TextFilterTranslatedResult:GetTranslations

Returns all filtered translations of the source text, keyed by language.


Returns a dictionary that maps each translation's language string to its
filtered [TextFilterResult](TextFilterResult.md). The keys are the languages that the
source text was translated into for the requested target locales; use
[TextFilterTranslatedResult:GetTranslationForLocale()](TextFilterTranslatedResult.md) to look up a
single locale directly.


**Returns**

- result (`Dictionary`): A dictionary mapping each translation's language string to its
filtered [TextFilterResult](TextFilterResult.md).


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#textfiltertranslatedresult) — 4 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
