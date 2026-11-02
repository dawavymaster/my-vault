---
title: AudioRecorder:GetUnrecordableInstancesAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AudioRecorder/methods/AudioRecorder:GetUnrecordableInstancesAsync
owner: AudioRecorder
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AudioRecorder.yaml
source_sha256: d7afdcc7e267760097bcd270477cf1910bbd8fce9cbafadf7f2dc4fca98c3d92
member_sha256: d445a260463e40b46d5b222a106bc41742e1e597daca7fa68a4b88918a76f034
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioRecorder.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AudioRecorder:GetUnrecordableInstancesAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioRecorder.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#audiorecorder) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotBrowsable"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
AudioRecorder:GetUnrecordableInstancesAsync() -> List<Instance>
```

Returns any instances which cannot be recorded.

Traverses the audio graph, starting from this recorder's inputs, to find
unrecordable instances. Currently, [AudioDeviceInput](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioDeviceInput.md) is not
recordable.

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `List<Instance>`

A table of [Instances](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md) that are not recordable.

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
    "Audio"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioRecorder.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AudioRecorder#GetUnrecordableInstancesAsync) · [Exact member record](../../../Records/Members/1a7b0d4b8806975e97f8.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
