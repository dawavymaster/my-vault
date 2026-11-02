---
title: VoiceChatService.EnableVoiceVolumeControls — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/VoiceChatService/properties/VoiceChatService.EnableVoiceVolumeControls
owner: VoiceChatService
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/VoiceChatService.yaml
source_sha256: 2663db4c7b90876b637ea0f740a9987084c7e8f17b8e8048d48c18bf0941dae8
member_sha256: a48860546bb5b5b1f57d27264dca8c7d9cb06d9f0f0210c31102d03ac7943412
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/VoiceChatService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# VoiceChatService.EnableVoiceVolumeControls — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/VoiceChatService.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#voicechatservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
VoiceChatService.EnableVoiceVolumeControls: RolloutState
```

Controls whether Roblox's built-in voice chat volume controls are
available to players.

This [RolloutState](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/RolloutState.md) property controls whether Roblox's built-in voice
chat volume controls are available to players, including a global voice
chat volume slider and per-user volume adjustments.

When set to [Enabled](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/RolloutState.md), these controls are available to
players. When set to [Disabled](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/RolloutState.md), the built-in controls
are hidden, though creators can still implement their own custom voice
volume controls. [Default](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/RolloutState.md) follows the default for this
feature.

If [UseAudioApi](UseAudioApi%20-%20property.md) is disabled, this
property has no effect and built-in controls will be hidden.

**Type:** `RolloutState` — [RolloutState](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/RolloutState.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": {
    "read": "RobloxScriptSecurity",
    "write": "RobloxScriptSecurity"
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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/VoiceChatService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/VoiceChatService#EnableVoiceVolumeControls) · [Exact member record](../../../Records/Members/551a23ebaa0e61336bb4.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
