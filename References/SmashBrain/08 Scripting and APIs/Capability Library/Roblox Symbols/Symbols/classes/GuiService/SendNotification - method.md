---
title: GuiService:SendNotification — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/GuiService/methods/GuiService:SendNotification
owner: GuiService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/GuiService.yaml
source_sha256: 581011d8695bc9b8bc85908f82313432abd58504462bbe128b41b7efac77269e
member_sha256: 0641d14b40ff21a0ba462638d85eb41978ee4cf2a56af4b33aab1a6dbb919c92
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GuiService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# GuiService:SendNotification — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiService.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#guiservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
GuiService:SendNotification(notificationInfo: Dictionary) -> string
```

Displays a notification described by `notificationInfo` and returns a
unique identifier for it.

Displays a notification built from the `notificationInfo` dictionary using
Roblox's native notification UI, and returns a unique identifier string
for the notification. The following fields of `notificationInfo` are
recognized:

<table>
<thead>
  <tr>
  	<th>Field</th>
  	<th>Type</th>
  	<th>Description</th>
  </tr>
</thead>
<tbody>
  <tr>
  	<td><code>Title</code></td>
  	<td><code>string</code></td>
  	<td>The notification's title text.</td>
  </tr>
  <tr>
  	<td><code>Text</code></td>
  	<td><code>string</code></td>
  	<td>The notification's body text.</td>
  </tr>
  <tr>
  	<td><code>Icon</code></td>
  	<td><code>string</code></td>
  	<td>An image asset to display with the notification.</td>
  </tr>
  <tr>
  	<td><code>Buttons</code></td>
  	<td><code>{[ButtonInfo]}</code></td>
  	<td>An array of button definitions. Each entry is a table with a <code>Text</code> (<code>string</code>), a <code>ButtonType</code> (<code>Enum.NotificationButtonType</code>), and an <code>OnActivated</code> (<code>function</code>) callback invoked when the button is pressed.</td>
  </tr>
  <tr>
  	<td><code>OnDisplay</code></td>
  	<td><code>function</code></td>
  	<td>Invoked when the notification is shown.</td>
  </tr>
  <tr>
  	<td><code>OnDismiss</code></td>
  	<td><code>function</code></td>
  	<td>Invoked when the notification is dismissed.</td>
  </tr>
</tbody>
</table>

The returned identifier can be passed to
[DismissNotification()](DismissNotification%20-%20method.md) to dismiss
the notification programmatically; an empty string is returned if the
notification could not be queued.

### Parameters

**notificationInfo** — `Dictionary`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

A dictionary describing the notification. Recognized fields are
`Title` (string), `Text` (string), `Icon` (string), `Buttons` (an
array of button tables, each with a `Text` string, a `ButtonType`
`NotificationButtonType` value, and an `OnActivated` callback),
and `OnDisplay`/`OnDismiss` callback functions.

### Returns

**Result 1** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

A unique identifier string for the notification, which can be passed
to [DismissNotification()](DismissNotification%20-%20method.md).
Returns an empty string if the notification could not be queued.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "UI"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GuiService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/GuiService#SendNotification) · [Exact member record](../../../Records/Members/95c7859eb1861f53ad5c.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
