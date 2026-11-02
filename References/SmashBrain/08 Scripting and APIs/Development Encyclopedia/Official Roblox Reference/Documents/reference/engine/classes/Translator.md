---
title: Translator — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Translator.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Translator.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Translator

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Translator.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The role of a Translator is to manufacture/return strings localized for the
viewing player.


The role of a Translator is to manufacture/return strings localized for the
viewing player. It can be used to retrieve display-ready localized text from a
[LocalizationTable](LocalizationTable.md). The source of the [Translator.LocaleId](Translator.md)
property, the set of tables it will search, and the order it will search them
in depends on which method was used to create the Translator instance.

The input for a Translator is the original development language string and a
context, where all or part of the context can be used to find a more
precise/situational translation for the source string.

The Translator can also be used to manufacture translated strings with inserts
(data replacements) which may change order based on the target language.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "NotReplicated"]

**Memory Category:** Instances

## Properties

### Translator.LocaleId

The locale of translated strings.


The Roblox locale of the output translated strings from this table, for
example "en-us" or "es-es." Defaults to "en-us".


**Type:** string

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["Basic"]

## Methods

### Translator:FormatByKey

Returns the localized text string in a [LocalizationTable](LocalizationTable.md) based on
its [Translator](Translator.md) locale, by key.


Returns the localized text string in a [LocalizationTable](LocalizationTable.md) based on
its [Translator](Translator.md) locale, by key. The optional **args** table is used
for filling format parameters in the matching text entry.

Note that this method will throw an error in the following cases:

- If none of the [LocalizationTables](LocalizationTable.md) available to
  this [Translator](Translator.md) include a value for the given key.
- If the
  [format string](../../../production/localization/translate-dynamic-content.md)
  for the key uses numbered parameters and **args** is not an array.
- If the
  [format string](../../../production/localization/translate-dynamic-content.md)
  uses named parameters and **args** is not a table of key-value pairs.
- If **args** is missing values for parameters that are used in the
  matching
  [format string](../../../production/localization/translate-dynamic-content.md).

See
[Localize with scripting](../../../production/localization/localize-with-scripting.md)
for more details and usage examples of this function.


**Parameters**

- key (`string`): The **Key** value to look up and translate.


- args (`Variant`): To be provided if the **Source** text and translations contain format
strings. Will be a Luau table of values **or** key-value pairs,
depending on whether the format strings are numbered or named.


**Returns**

- result (`string`): The localized text string associated with the given **key**, with any
format parameters filled in from **args**.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### Translator:Translate

Returns the localized text string in a [LocalizationTable](LocalizationTable.md) based on
its [Translator](Translator.md) locale, by source lookup.


Returns the localized text string in a [LocalizationTable](LocalizationTable.md) based on
its [Translator](Translator.md) locale. This string will be in the context of the
provided object, given the provided **Source** text.

See
[Localize with scripting](../../../production/localization/localize-with-scripting.md)
for more details and usage examples of this function.

#### Context Overrides

In some cases, duplicate **Source** strings may have completely different
translations in other languages. For example, the English noun "Screen"
can indicate both a computer screen and a window screen, but the Spanish
translations are completely different:

<table>
<tbody>
    <tr>
      <td width="12%">A</td>
      <td width="16%">B</td>
      <td width="18%">C</td>
      <td width="12%">D</td>
      <td width="18%">E</td>
    </tr>
    <tr>
      <td>Key</td>
      <td>Context</td>
      <td><b>Source</b></td>
      <td>Example</td>
      <td><b>es</b></td>
    </tr>
    <tr>
      <td></td>
      <td></td>
      <td>Screen</td>
      <td></td>
      <td>Pantalla</td>
    </tr>
    <tr>
      <td></td>
      <td></td>
      <td>Screen</td>
      <td></td>
      <td>Mosquitero</td>
    </tr>
    <tr>
      <td> </td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
    </tr>
  </tbody>
</table>

In these cases, the first argument to this function &mdash; a valid
in-game [Instance](Instance.md) &mdash; can be used as a "tie breaker" when
multiple GUI objects use the same source string. To implement this,
specify the "path" to the [Instance](Instance.md) you'd like to override as the
**Context** value of the translation data:

<table>
<tbody>
    <tr>
      <td width="12%">A</td>
      <td width="36%">B</td>
      <td width="18%">C</td>
      <td width="12%">D</td>
      <td width="18%">E</td>
    </tr>
    <tr>
      <td>Key</td>
      <td><b>Context</b></td>
      <td>Source</td>
      <td>Example</td>
      <td>es</td>
    </tr>
    <tr>
      <td></td>
      <td>workspace.ComputerScreen.SurfaceGui.TextLabel</td>
      <td>Screen</td>
      <td></td>
      <td>Pantalla</td>
    </tr>
    <tr>
      <td></td>
      <td></td>
      <td>Screen</td>
      <td></td>
      <td>Mosquitero</td>
    </tr>
    <tr>
      <td> </td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
    </tr>
  </tbody>
</table>

Then, when calling this function in a script, pass the same
[Instance](Instance.md) as the first argument, followed by the **Source** lookup
text as the second argument:


**Code Samples:** ["Translator-Translate"]

**Parameters**

- context (`Instance`): A valid in-game [Instance](Instance.md) to use for context override as
outlined above. Note that this argument can be arbitrary, for example
`game`, if you don't require a context override.


- text (`string`): The **Source** text to look up and translate.


**Returns**

- result (`string`): The translated text.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#translator) — 3 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
