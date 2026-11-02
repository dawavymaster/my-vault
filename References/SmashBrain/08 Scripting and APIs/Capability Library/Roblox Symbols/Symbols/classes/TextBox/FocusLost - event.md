---
title: TextBox.FocusLost — event
tags:
- roblox-symbol
- imported-reference
- event
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/TextBox/events/TextBox.FocusLost
owner: TextBox
namespace: classes
kind: events
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/TextBox.yaml
source_sha256: e6397a7a79a5c19b410e14132381523c7414d30522977899c982816ad457e842
member_sha256: 6e26fc5b4470f4a62b934f69d23e30be1b7aa3c08dfa0fd341ad0ec396b4eab4
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextBox.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# TextBox.FocusLost — event

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextBox.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#textbox) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [GuiObject](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiObject.md).

### Declaration

```text
TextBox.FocusLost(enterPressed: boolean, inputThatCausedFocusLoss: InputObject)
```

Fires when the `TextBox` loses its focus.

This event fires when the `TextBox` loses its focus, typically when a
player clicks/taps outside of it or presses <kbd>Enter</kbd>. Also fires
if `TextBox` focus release is forced through
[ReleaseFocus()](ReleaseFocus%20-%20method.md).

This event can be used alongside [FocusLost](FocusLost%20-%20event.md) to
track when a `TextBox` both gains and loses focus.

### Parameters

**enterPressed** — `boolean`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

A boolean indicating whether the client pressed <kbd>Enter</kbd> to
lose focus (`true`) or not (`false`).

**inputThatCausedFocusLoss** — `InputObject` — [InputObject](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/InputObject.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

An [InputObject](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/InputObject.md) instance indicating the type of input that
caused the `TextBox` to lose focus.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "capabilities": [
    "UI"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "TextBox-Focus",
  "TextBox-FocusLost",
  "TextBox-FocusLost1"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextBox.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/TextBox#FocusLost) · [Exact member record](../../../Records/Members/6de4c90bb59f535ccb5b.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
