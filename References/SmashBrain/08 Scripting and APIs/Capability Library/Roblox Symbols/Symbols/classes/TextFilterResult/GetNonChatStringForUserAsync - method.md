---
title: TextFilterResult:GetNonChatStringForUserAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/TextFilterResult/methods/TextFilterResult:GetNonChatStringForUserAsync
owner: TextFilterResult
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/TextFilterResult.yaml
source_sha256: d178e0be18ced69d7ae77660912fc5531afd9ffb9d51a8878ed1e693e90836cc
member_sha256: 1cdb5910a1023371e22e8636d82265275f16a98dd44011c1a65524d722525659
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextFilterResult.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# TextFilterResult:GetNonChatStringForUserAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextFilterResult.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#textfilterresult) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
TextFilterResult:GetNonChatStringForUserAsync(toUserId: int64) -> string
```

Returns the text in a properly filtered manner for the specified
[Player.UserId](../Player/UserId%20-%20property.md) based on age and other details.

Returns the text in a properly filtered manner for the specified
[Player.UserId](../Player/UserId%20-%20property.md) based on age and other details. This should be used
in the context of non-chat text that one specific user can see, such as
the name of a pet.

### Parameters

**toUserId** — `int64`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

[Player.UserId](../Player/UserId%20-%20property.md) of the user intended to see/receive the text.

### Returns

**Result 1** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Filtered text string.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Yields"
  ],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "UI"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextFilterResult.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/TextFilterResult#GetNonChatStringForUserAsync) · [Exact member record](../../../Records/Members/85d1ce44aa2a7b0210d8.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
