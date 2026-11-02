---
title: VoiceChatService.EnableDefaultVoice — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/VoiceChatService/properties/VoiceChatService.EnableDefaultVoice
owner: VoiceChatService
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/VoiceChatService.yaml
source_sha256: 2663db4c7b90876b637ea0f740a9987084c7e8f17b8e8048d48c18bf0941dae8
member_sha256: 548859a3e2ff7f57a6a284616ab7393c93dc4460c02012fe2a87dda7ac517f9d
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/VoiceChatService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# VoiceChatService.EnableDefaultVoice — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/VoiceChatService.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#voicechatservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
VoiceChatService.EnableDefaultVoice: boolean
```

Controls whether each voice-eligible player can be heard as though they
were speaking through their character.

When enabled, each voice-eligible player can be heard as though they were
speaking through their character. The implementation details of the voice
setup depend on [UseAudioApi](UseAudioApi%20-%20property.md).

When [UseAudioApi](UseAudioApi%20-%20property.md) is
[Enabled](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AudioApiRollout.md), disabling this property disables the
default setup, but [AudioDeviceInput](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioDeviceInput.md) will still work. Conversely,
when [UseAudioApi](UseAudioApi%20-%20property.md) is
[Disabled](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AudioApiRollout.md), disabling the default voice setup
effectively disables voice chat altogether.

**Type:** `boolean`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": {
    "read": "PluginSecurity",
    "write": "PluginSecurity"
  },
  "thread_safety": "ReadSafe",
  "category": "Behavior",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "Audio",
    "Chat"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/VoiceChatService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/VoiceChatService#EnableDefaultVoice) · [Exact member record](../../../Records/Members/1b2fbc4ab6611d2c7b11.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
