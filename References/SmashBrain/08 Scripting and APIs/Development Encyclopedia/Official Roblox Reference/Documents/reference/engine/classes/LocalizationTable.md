---
title: LocalizationTable — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/LocalizationTable.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/LocalizationTable.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# LocalizationTable

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/LocalizationTable.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A LocalizationTable is a database of translations. It contains source strings
and translations for various languages.


A LocalizationTable is a database of translations. It contains source strings
and translations for various languages. It is used with the [Translator](Translator.md)
and [LocalizationService](LocalizationService.md) auto-translator system to control text
translations in the game. LocalizationTables are designed to be treated as
resources, like a texture or a script. They are not optimized to be modified
at runtime. Changing the contents of a table will cause the entire contents of
the table to be replicated to all players.

## LocalizationTable Entries

Each LocalizationTable contains a set of entries. Each entry contains the
translations of the text, along with some special fields:

- **Key** is an optional unique key for fast hash lookups in code. If it is
  non-empty it must be unique in the table.
- **Source** is the original text in the source language that will be used by
  the [LocalizationService](LocalizationService.md) automatic text replacement system to match
  GUI text and render a translation instead. The Source field can be filled by
  the text capture tools, or can be set manually. For key-based lookups the
  Source value can be used as a translation for
  [LocalizationTable.SourceLocaleId](LocalizationTable.md) if the entry doesn't have a
  translation for that locale. If Source is empty then the entry will not be
  used by the automatic replacement system.
- **Context** is the full Instance name for the object that the text appeared
  on. Context is used for disambiguation by the automatic text replacement
  system. When multiple matches for the Source are found, the system will pick
  the best match by matching backwards from the end of the Context string.
  There are other more robust ways to handle disambiguation available as well,
  like using multiple tables with [GuiBase2d.RootLocalizationTable](GuiBase2d.md).
- **Example** is whatever you want it to be. If the text capture tool guessed
  some parameters for a string the Example field will contain an example of
  them used in context.

All of these fields are optional, but at least either Key or Source must be
non-empty. No two entries can have the same Key, Source, and Context.

See
[Translating Dynamic Content](../../../production/localization/translate-dynamic-content.md)
for more information.


**Inherits:** [Instance](Instance.md)

**Memory Category:** Instances

**Code Samples:** ["LocalizationTable1"]

## Properties

### LocalizationTable.DevelopmentLanguage

The default IETF tag to use if the ''languageKey'' parameter is excluded
from the [LocalizationTable:GetString()](LocalizationTable.md) method.


The default IETF tag to use if the ''languageKey'' parameter is excluded
from the [LocalizationTable:GetString()](LocalizationTable.md) method.


**Type:** string

**Tags:** ["Hidden", "NotReplicated", "Deprecated"]

**Deprecation Message:** This item has been superseded by `Class.LocalizationTable.SourceLocaleId`
which should be used in all new work.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Localization

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["Basic"]

### LocalizationTable.Root

The object that is being targeted for localization by this table.
Localization is applied to it and all of it's descendants.


The object that is being targeted for localization by this table.
Localization is applied to it and all of it's descendants.


**Type:** Instance

**Tags:** ["Hidden", "NotReplicated", "Deprecated"]

**Deprecation Message:** This item is deprecated. Do not use it for new work.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Basic"]

### LocalizationTable.SourceLocaleId

The locale of source strings.


The Roblox locale of the input key strings for this table, for example
"en-us" or "es-es." This is typically the "development language" of the
game. For a Translator that merges multiple LocalizationTable objects,
it's the LocaleId of the Default LocalizationTable. Defaults to "en-us".


**Type:** string

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Localization

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

## Methods

### LocalizationTable:GetContents

Returns the contents of the [LocalizationTable](LocalizationTable.md) serialized as a JSON
string.


Deprecated. Prefer [LocalizationTable:GetEntries()](LocalizationTable.md), which returns
the same data as a structured array of dictionaries. Returns all entries
in the [LocalizationTable](LocalizationTable.md) encoded as a JSON-formatted string, the
legacy serialized representation of the table's contents. Each entry is an
object containing its `key`, `context`, `examples`, and `source` fields
(each omitted when empty) along with a `values` map of locale IDs to
translated strings.


**Returns**

- result (`string`): The table's entries encoded as a JSON-formatted string.


**Tags:** ["Deprecated"]

**Deprecation Message:** This item has been superseded by `Class.LocalizationTable:GetEntries()`
which should be used in all new work.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### LocalizationTable:GetEntries

Returns an array of dictionaries, where each dictionary represents an
entry of localization data.


The GetEntries function returns an array of dictionaries contained in a
given [LocalizationTable](LocalizationTable.md), where each dictionary represents an entry
of localization data.

To set the entries of a LocalizationTable, you can use
[LocalizationTable:SetEntries()](LocalizationTable.md).

Each dictionary in the array contains the following fields:

<table>
    <thead>
        <tr>
            <th>Index</th>
            <th>Type</th>
            <th>Description</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td>
                <b>Key</b>
            </td>
            <td><code>Library.string</code></td>
            <td>A lookup key for this specific entry in the LocalizationTable.</td>
        </tr>
        <tr>
            <td>
                <b>Source</b>
            </td>
            <td><code>Library.string</code></td>
            <td>The string used to format the localized string. Used as a lookup if a key is not provided.</td>
        </tr>
        <tr>
            <td>
                <b>Context</b>
            </td>
            <td><code>Library.string</code></td>
            <td>An <code>Class.Instance:GetFullName()</code> path to the object that was used to generate the LocalizationTable. Used as a lookup if a key is not provided.</td>
        </tr>
        <tr>
            <td>
                <b>Example</b>
            </td>
            <td><code>Library.string</code></td>
            <td>The string used to format the localization. Optional.</td>
        </tr>
        <tr>
            <td>
                <b>Values</b>
            </td>
            <td><code>Dictionary</code></td>
            <td>A dictionary of language translations for this localization entry. The keys of this dictionary are locale ids, and the values are strings that are used to apply localization for the language corresponding to the locale id.</td>
        </tr>
    </tbody>
</table>


**Code Samples:** ["LocalizationTable-GetEntries"]

**Returns**

- result (`Array`): An array of dictionaries, where each dictionary represents an entry of
localization data.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### LocalizationTable:GetString

Returns a translation based on the specified language and key.


The GetString function returns a translation based on the specified
language and key.


**Parameters**

- targetLocaleId (`string`): Specified language.


- key (`string`): An optional unique key for fast hash lookups in code. If it is
non-empty it must be unique in the table.


**Returns**

- result (`string`): Translated string.


**Tags:** ["Deprecated"]

**Deprecation Message:** This item has been superseded by `Class.LocalizationTable:GetTranslator()`
which should be used in all new work.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### LocalizationTable:GetTranslator

Returns a [Translator](Translator.md) for entries in this LocalizationTable, in the
specified locale.


Returns a [Translator](Translator.md) for entries in this LocalizationTable, in the
specified language. The translator will first search in this table and
then look in ancestor tables.


**Parameters**

- localeId (`string`): A Roblox locale identifier (for example, "en-us" or "es-es")
specifying the language the returned Translator should target.


**Returns**

- result (`Instance`): The [Translator](Translator.md) instance for the specified locale.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### LocalizationTable:RemoveEntry

Removes an entry from the LocalizationTable, using the specified `key`,
`source`, and `context` to narrow down the specific entry to be removed.


Removes an entry from the LocalizationTable, using the specified `key`,
`source`, and `context` to narrow down the specific entry to be removed.

The entry is identified by the (`key`, `source`, `context`) triple. If
`key` is non-empty it alone identifies the entry because keys are unique
within the table. If `key` is empty the entry is matched by the (`source`,
`context`) pair. When no matching entry exists the call is a silent no-op.

Removing an entry deletes all of its translations and metadata. To remove
only a single locale's translation from an entry while keeping the entry
itself, use [LocalizationTable:RemoveEntryValue()](LocalizationTable.md) instead.


**Parameters**

- key (`string`): The unique key of the entry to remove. If non-empty, identifies the
entry by itself.


- source (`string`): The source text of the entry. Used with context to identify the entry
when key is empty.


- context (`string`): The [Instance:GetFullName()](Instance.md) path used for disambiguation. Used
with source to identify the entry when key is empty.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### LocalizationTable:RemoveEntryValue

Removes a single language translation from the LocalizationTable, using
the provided `key`, `source`, `context`, and `localeId` to narrow down the
specific entry to be removed.


Removes a single language translation from the LocalizationTable, using
the provided `key`, `source`, `context`, and `localeId` to narrow down the
specific entry to be modified.

The entry is identified by the (`key`, `source`, `context`) triple (see
[LocalizationTable:RemoveEntry()](LocalizationTable.md) for lookup rules). Once the entry
is found, only the translation for `localeId` is erased; the entry itself
and all other locale translations remain intact. The `localeId` is
case-insensitive (it is canonicalized internally). If no matching entry
exists, or the entry has no translation for `localeId`, the call is a
silent no-op.

To remove the entire entry including all translations, use
[LocalizationTable:RemoveEntry()](LocalizationTable.md). To remove every translation of a
given locale across all entries, use
[LocalizationTable:RemoveTargetLocale()](LocalizationTable.md).


**Parameters**

- key (`string`): The unique key of the entry. If non-empty, identifies the entry by
itself.


- source (`string`): The source text of the entry. Used with context to identify the entry
when key is empty.


- context (`string`): The [Instance:GetFullName()](Instance.md) path used for disambiguation. Used
with source to identify the entry when key is empty.


- localeId (`string`): The locale identifier (for example, "fr-fr") whose translation should
be removed from the entry.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### LocalizationTable:RemoveKey

Deprecated in favor of [LocalizationTable:RemoveEntry()](LocalizationTable.md).


Deprecated in favor of [LocalizationTable:RemoveEntry()](LocalizationTable.md). Calling
RemoveKey is the same as making the following call to RemoveEntry:


**Code Samples:** ["LocalizationTable-RemoveKey"]

**Parameters**

- key (`string`): The unique key of the entry to remove.


**Returns**

- result (`()`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** This item has been superseded by `Class.LocalizationTable:RemoveEntry()`
which should be used in all new work


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### LocalizationTable:RemoveTargetLocale

Removes all translations from the LocalizationTable with the specified
localeId.


Removes all translations from the LocalizationTable with the specified
`localeId`.

This is a bulk operation that iterates every entry in the table and erases
the translation for `localeId` from each one. Entries themselves are not
removed even if they have no remaining translations after this call. To
remove a single translation from one specific entry, use
[LocalizationTable:RemoveEntryValue()](LocalizationTable.md) instead.


**Parameters**

- localeId (`string`): A Roblox locale identifier (for example, "fr-fr") specifying which
language's translations to remove from all entries.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### LocalizationTable:SetContents

Sets the contents of the LocalizationTable, via the legacy JSON format.


The SetContents function sets the contents of the LocalizationTable, via
the legacy JSON format.


**Parameters**

- contents (`string`): A JSON-formatted string encoding the table's entries, in the same
format returned by [LocalizationTable:GetContents()](LocalizationTable.md).


**Returns**

- result (`()`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** This item has been superseded by `Class.LocalizationTable:SetEntries()`
which should be used in all new work


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### LocalizationTable:SetEntries

Sets the contents of the LocalizationTable.


Sets the contents of the LocalizationTable.

The entries parameter should be an array of dictionaries in the same
format as the one returned from the [LocalizationTable:GetEntries()](LocalizationTable.md)
function.


**Parameters**

- entries (`Variant`): An array of dictionaries in the same format returned by
[LocalizationTable:GetEntries()](LocalizationTable.md), each containing Key, Source,
Context, Example, and Values fields.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### LocalizationTable:SetEntry

Sets the translation `text` for the `targetLocaleId` locale on the entry
identified by `key`, creating the entry if it doesn't exist.


Deprecated. Prefer [LocalizationTable:SetEntryValue()](LocalizationTable.md) for matching
an entry by key, source, and context, or
[LocalizationTable:SetEntries()](LocalizationTable.md) to set many entries at once. Sets
the translation `text` for the locale `targetLocaleId` on the
[LocalizationTable](LocalizationTable.md) entry identified by `key`, creating a new entry
with an empty source and context if no entry with that key exists. When
`targetLocaleId` matches the table's
[LocalizationTable.SourceLocaleId](LocalizationTable.md), the entry's **Source** field is
also set to `text`.


**Parameters**

- key (`string`): The unique key identifying the entry. If no entry with this key
exists, a new entry is created.


- targetLocaleId (`string`): The Roblox locale identifier (for example, "en-us" or "fr-fr") for the
translation to set.


- text (`string`): The translation text to store for the specified locale.


**Returns**

- result (`()`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** This item has been superseded by `Class.LocalizationTable:SetEntries()`
which should be used in all new work.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### LocalizationTable:SetEntryContext

Sets the **Context** field of a LocalizationTable entry to `newContext`,
using the specified `key`, `source`, and `context` to narrow down the
entry that will have this change applied.


Sets the **Context** field of a LocalizationTable entry to `newContext`,
using the specified `key`, `source`, and `context` to narrow down the
entry that will have this change applied.

The entry is identified by the (`key`, `source`, `context`) triple (see
[LocalizationTable:RemoveEntry()](LocalizationTable.md) for lookup rules). If no matching
entry exists, a new entry is created with the provided `key`, `source`,
and `newContext`. The method throws an error if setting the new context
would cause the entry to conflict with another existing entry that shares
the same key, source, and context combination.

The **Context** field stores an [Instance:GetFullName()](Instance.md) path that
the automatic text replacement system uses for disambiguation when
multiple entries share the same **Source** string.


**Parameters**

- key (`string`): The unique key of the entry. If non-empty, identifies the entry by
itself.


- source (`string`): The source text of the entry. Used with context to identify the entry
when key is empty.


- context (`string`): The current [Instance:GetFullName()](Instance.md) path of the entry. Used
with source to identify the entry when key is empty.


- newContext (`string`): The new context string to assign to the entry.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### LocalizationTable:SetEntryExample

Sets the **Example** field of a LocalizationTable entry to `example`,
using the specified `key`, `source`, and `context` to narrow down the
entry that will have this change applied.


Sets the **Example** field of a LocalizationTable entry to `example`,
using the specified `key`, `source`, and `context` to narrow down the
entry that will have this change applied.

The entry is identified by the (`key`, `source`, `context`) triple (see
[LocalizationTable:RemoveEntry()](LocalizationTable.md) for lookup rules). If no matching
entry exists, a new entry is created with the provided `key`, `source`,
and `context`. The new `example` value always overwrites any existing
example text on the entry.

The **Example** field is an arbitrary metadata string. The text-capture
tools use it to store a sample of parameterized content in context, but
developers may store any helpful annotation.


**Parameters**

- key (`string`): The unique key of the entry. If non-empty, identifies the entry by
itself.


- source (`string`): The source text of the entry. Used with context to identify the entry
when key is empty.


- context (`string`): The [Instance:GetFullName()](Instance.md) path of the entry. Used with source
to identify the entry when key is empty.


- example (`string`): The new example text to assign to the entry, typically a sample of
parameterized content in context.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### LocalizationTable:SetEntryKey

Sets the **Key** field of a LocalizationTable entry to `newKey`, using the
specified `key`, `source`, and `context` to narrow down the entry that
will have this change applied.


Sets the **Key** field of a LocalizationTable entry to `newKey`, using the
specified `key`, `source`, and `context` to narrow down the entry that
will have this change applied.

The entry is identified by the (`key`, `source`, `context`) triple (see
[LocalizationTable:RemoveEntry()](LocalizationTable.md) for lookup rules). If no matching
entry exists, a new entry is created with `newKey`, the provided `source`,
and `context`. The method throws an error if `newKey` would conflict with
an existing entry's key, because keys must be unique within the table. If
`newKey` equals the entry's current key the call is a no-op.

The **Key** field is an optional unique identifier for fast hash lookups
via [Translator:FormatByKey()](Translator.md). When non-empty it must be unique
across the entire table.


**Parameters**

- key (`string`): The current unique key of the entry. If non-empty, identifies the
entry by itself.


- source (`string`): The source text of the entry. Used with context to identify the entry
when key is empty.


- context (`string`): The [Instance:GetFullName()](Instance.md) path of the entry. Used with source
to identify the entry when key is empty.


- newKey (`string`): The new key string to assign to the entry. Must be unique within the
table if non-empty.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### LocalizationTable:SetEntrySource

Sets the **Source** field of a LocalizationTable entry to `newSource`,
using the specified `key`, `source`, and `context` to narrow down the
entry that will have this change applied.


Sets the **Source** field of a LocalizationTable entry to `newSource`,
using the specified `key`, `source`, and `context` to narrow down the
entry that will have this change applied.

The entry is identified by the (`key`, `source`, `context`) triple (see
[LocalizationTable:RemoveEntry()](LocalizationTable.md) for lookup rules). If no matching
entry exists, a new entry is created with the provided `key`, `newSource`,
and `context`. The method throws an error if the resulting (`key`,
`newSource`, `context`) combination would conflict with an existing entry.
If `newSource` equals the entry's current source the call is a no-op.

The **Source** field is the original text in the source language used by
the [LocalizationService](LocalizationService.md) automatic text replacement system to match
GUI text at runtime. Changing the source also recomputes the internal
expression matcher, so parameterized format strings (e.g. `{1:translate}`)
are re-parsed immediately.


**Parameters**

- key (`string`): The unique key of the entry. If non-empty, identifies the entry by
itself.


- source (`string`): The current source text of the entry. Used with context to identify
the entry when key is empty.


- context (`string`): The [Instance:GetFullName()](Instance.md) path of the entry. Used with source
to identify the entry when key is empty.


- newSource (`string`): The new source text to assign to the entry. Used by the automatic text
replacement system for matching GUI text at runtime.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### LocalizationTable:SetEntryValue

Sets the text of the specified localeId in a LocalizationTable entry,
using the specified `key`, `source`, and `context` to narrow down the
entry that will have this change applied.


Sets the text of the specified `localeId` in a LocalizationTable entry,
using the specified `key`, `source`, and `context` to narrow down the
entry that will have this change applied.

The entry is identified by the (`key`, `source`, `context`) triple (see
[LocalizationTable:RemoveEntry()](LocalizationTable.md) for lookup rules). If no matching
entry exists, a new entry is created with the provided `key`, `source`,
and `context` — this throws an error if both `key` and `source` are empty.
The `localeId` is case-insensitive (it is canonicalized internally).

If `text` is non-empty the translation is stored (or replaced) for
`localeId` on that entry. The text must be a valid format string
(parameters like `{1:translate}` must be well-formed or the call throws).
If `text` is an empty string the translation for `localeId` is removed
from the entry, equivalent to calling
[LocalizationTable:RemoveEntryValue()](LocalizationTable.md).

To set multiple entries at once, use
[LocalizationTable:SetEntries()](LocalizationTable.md).


**Parameters**

- key (`string`): The unique key of the entry. If non-empty, identifies the entry by
itself.


- source (`string`): The source text of the entry. Used with context to identify the entry
when key is empty.


- context (`string`): The [Instance:GetFullName()](Instance.md) path of the entry. Used with source
to identify the entry when key is empty.


- localeId (`string`): The Roblox locale identifier (for example, "fr-fr") for the
translation to set or remove.


- text (`string`): The translation text to store. If empty, the translation for the
specified locale is removed from the entry.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20J-M.md#localizationtable) — 18 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
