---
title: MessageType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/MessageType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/MessageType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# MessageType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/MessageType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Message category and severity level.


A message can be a simple diagnostic or a sign of a system instability or
failure. The channel that the message appears in indicates its severity. The
MessageType indicates which channel the message displays in.


## Items

### MessageOutput

The message is from the standard output channel.


**Value:** 0

### MessageInfo

The message is from the information channel.


**Value:** 1

### MessageWarning

The message is from the warning channel.


**Value:** 2

### MessageError

The message is from the error channel.


**Value:** 3

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
