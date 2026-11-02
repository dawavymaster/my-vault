---
title: ParticleEmitter.FlipbookMode — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ParticleEmitter/properties/ParticleEmitter.FlipbookMode
owner: ParticleEmitter
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ParticleEmitter.yaml
source_sha256: d4c41ec398774118b8cf309ada64f4bf3b86525b03ec67edc577d205439ffefc
member_sha256: a5dc461fff7c6fdca4634541834bb95aa45b5f01665b2d5ee0aedadc6068fec8
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ParticleEmitter.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ParticleEmitter.FlipbookMode — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ParticleEmitter.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#particleemitter) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
ParticleEmitter.FlipbookMode: ParticleFlipbookMode
```

Determines the type of the flipbook animation. Must be Loop, OneShot,
PingPong, or Random.

The **FlipbookMode** property determines the type of the flipbook
animation. It can be any value of the [ParticleFlipbookMode](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ParticleFlipbookMode.md) enum:

- **Loop** &ndash; Continuously play through all frames, starting back at
  the first frame after playing the last.
- **OneShot** &ndash; Play through the animation only once across the
  particle's lifetime. With this setting, the
  [FlipbookFramerate](FlipbookFramerate%20-%20property.md) property
  doesn't apply; instead, the framerate is determined by the particle's
  [Lifetime](Lifetime%20-%20property.md) divided evenly by the number
  of frames in the animation. **OneShot** animations are useful for clear
  non-repeating animations, such as an explosion that creates a puff of
  smoke and then fades out.
- **PingPong** &ndash; Play from the first to the last frame, then in
  reverse from the last to the first, repeating throughout the
  [Lifetime](Lifetime%20-%20property.md) of the particle.
- **Random** &ndash; Play the frames in a random order,
  blending/crossfading from one frame to the next. This can be useful for
  organic particle textures at low framerates, such as stars slowly
  twinkling between subtly different shapes.

**Type:** `ParticleFlipbookMode` — [ParticleFlipbookMode](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ParticleFlipbookMode.md)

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
  "category": "Flipbook",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "Basic"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ParticleEmitter.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter#FlipbookMode) · [Exact member record](../../../Records/Members/3edadc59560fa0a2cd2d.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
