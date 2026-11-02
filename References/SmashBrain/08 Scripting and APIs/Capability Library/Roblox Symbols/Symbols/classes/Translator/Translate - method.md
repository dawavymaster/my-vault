---
title: Translator:Translate — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Translator/methods/Translator:Translate
owner: Translator
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Translator.yaml
source_sha256: a34e0cdd1d3f9413399fc792a0d90b8db94f7951f608dbe357a7c72f411815b4
member_sha256: 9e2da189435ee269df5c932c57eaf33cea997dd4c5a36e579ad064d7c5d6e77e
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Translator.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Translator:Translate — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Translator.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#translator) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
Translator:Translate(context: Instance, text: string) -> string
```

Returns the localized text string in a [LocalizationTable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LocalizationTable.md) based on
its [Translator](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Translator.md) locale, by source lookup.

Returns the localized text string in a [LocalizationTable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LocalizationTable.md) based on
its [Translator](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Translator.md) locale. This string will be in the context of the
provided object, given the provided **Source** text.

See
[Localize with scripting](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/production/localization/localize-with-scripting.md)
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
in-game [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md) &mdash; can be used as a "tie breaker" when
multiple GUI objects use the same source string. To implement this,
specify the "path" to the [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md) you'd like to override as the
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
[Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md) as the first argument, followed by the **Source** lookup
text as the second argument:

### Parameters

**context** — `Instance`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

A valid in-game [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md) to use for context override as
outlined above. Note that this argument can be arbitrary, for example
`game`, if you don't require a context override.

**text** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The **Source** text to look up and translate.

### Returns

**Result 1** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

The translated text.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Basic"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "Translator-Translate"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Translator.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Translator#Translate) · [Exact member record](../../../Records/Members/92bc3c8e7e9755b50b4b.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
