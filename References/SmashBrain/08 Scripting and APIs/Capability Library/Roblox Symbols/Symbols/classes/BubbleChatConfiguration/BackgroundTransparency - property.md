---
title: BubbleChatConfiguration.BackgroundTransparency — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/BubbleChatConfiguration/properties/BubbleChatConfiguration.BackgroundTransparency
owner: BubbleChatConfiguration
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/BubbleChatConfiguration.yaml
source_sha256: ec43cae744101d955e409905bae6a08a2ef8b2b8fe76e8daa07bdd80cb803924
member_sha256: aa636640d6fad8fb7b1ce2bc2230e466182cc90ceeba1127d4276e78382d149a
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BubbleChatConfiguration.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# BubbleChatConfiguration.BackgroundTransparency — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BubbleChatConfiguration.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#bubblechatconfiguration) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable"]`.

Owner declared inheritance: [TextChatConfigurations](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextChatConfigurations.md).

### Declaration

```text
BubbleChatConfiguration.BackgroundTransparency: double
```

Determines the background transparency of the default bubble chat as a
number between 0 and 1.

Determines the background transparency of the default bubble chat as a
number between 0 and 1. This value is multiplied with the user's
[GuiService.PreferredTransparency](../GuiService/PreferredTransparency%20-%20property.md) to create the effective
background transparency used by the bubble chat, which may be more opaque
than this value set here. Default value is 0.1.

**Type:** `double`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Appearance",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "Chat"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BubbleChatConfiguration.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/BubbleChatConfiguration#BackgroundTransparency) · [Exact member record](../../../Records/Members/7c61dd52301aa61ca9b4.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
