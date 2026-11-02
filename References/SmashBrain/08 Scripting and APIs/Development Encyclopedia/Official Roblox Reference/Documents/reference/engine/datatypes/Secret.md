---
title: Secret — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-datatype
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/datatypes/Secret.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Secret.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Secret

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Secret.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Stores secret non-printable content.


The [Secret](Secret.md) data type stores the secret content returned by
[HttpService:GetSecret()](../classes/HttpService.md). It cannot be printed or logged, but can be
modified using built-in functions:


**Code Samples:** ["Secret-Overview"]

## Methods

### Secret:AddPrefix

Prepends a string to the secret content.


Returns a secret formed by concatenating the supplied string to the secret
content, for example prepending `"Bearer"` to the API key.


**Parameters**

- prefix (`string`): The string to prepend to the secret content.


**Returns**

- result (`Secret`): A new Secret with the prefix prepended to the original secret value.


**Code Samples:** ["Secret-AddPrefix"]

### Secret:AddSuffix

Appends a string to the secret content.


Returns a secret formed by concatenating the original secret and the
supplied string parameter. Useful when creating a URL containing a key and
query parameters.


**Parameters**

- suffix (`string`): The string to append to the secret content.


**Returns**

- result (`Secret`): A new Secret with the suffix appended to the original secret value.


**Code Samples:** ["Secret-AddSuffix"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20datatypes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Datatypes.md#secret) — 2 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
