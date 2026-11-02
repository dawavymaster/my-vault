---
title: OpenCloudService — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/OpenCloudService.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/OpenCloudService.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# OpenCloudService

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/OpenCloudService.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Deprecated. Do not use for new work; prefer [HttpService](HttpService.md) for
in-experience HTTP requests.


Deprecated. Do not use for new work; prefer [HttpService](HttpService.md) for
in-experience HTTP requests. See the
[In-experience HTTP requests guide](../../../cloud-services/http-service.md).


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service", "NotReplicated", "Deprecated"]

**Deprecation Message:** This class is deprecated and should not be used for new work. Use
`Class.HttpService` instead and see the
[In-experience HTTP requests guide](../../../cloud-services/http-service.md).


**Memory Category:** Instances

## Methods

### OpenCloudService:GetApiV1

Returns an [OpenCloudApiV1](OpenCloudApiV1.md) object. Always raises an error.


Deprecated. Always raises an error with the message
`"API is not enabled"`.


**Returns**

- result (`OpenCloudApiV1`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** This method is deprecated. Do not use it for new work.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Network"]

### OpenCloudService:InvokeAsync

Deprecated. Dispatches a named Open Cloud call and returns its result.


Deprecated. Do not use for new work.

Dispatches a server-side Open Cloud call identified by `version` and
`methodName` with the given `arguments` and optional `headers`, and
returns the response dictionary.


**Parameters**

- version (`string`): API version string identifying the call surface.


- methodName (`string`): Name of the Open Cloud method to invoke.


- arguments (`Dictionary`): A dictionary of arguments forwarded with the call.


- headers (`Dictionary`): Optional request headers dictionary.


**Returns**

- result (`Dictionary`): A dictionary containing the response.


**Tags:** ["Yields", "Deprecated"]

**Deprecation Message:** This method is deprecated. Do not use it for new work.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Network"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20N-P.md#opencloudservice) — 2 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
