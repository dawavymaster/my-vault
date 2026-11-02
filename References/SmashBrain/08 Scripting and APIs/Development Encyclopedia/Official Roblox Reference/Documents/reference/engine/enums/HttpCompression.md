---
title: HttpCompression — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/HttpCompression.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/HttpCompression.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# HttpCompression

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/HttpCompression.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Specifies the compression algorithm applied to HTTP request body sent via
[HttpService](../classes/HttpService.md).


Specifies the compression algorithm applied to the body of an HTTP request
when calling [HttpService:RequestAsync()](../classes/HttpService.md) or
[HttpService:PostAsync()](../classes/HttpService.md). Pass this enum value in the `Compress` field
of the request options table to reduce bandwidth when sending large payloads.


## Items

### None

No compression is applied to the request body. This is the default.


**Value:** 0

### Gzip

The request body is compressed using the Gzip algorithm before being sent.


**Value:** 1

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
