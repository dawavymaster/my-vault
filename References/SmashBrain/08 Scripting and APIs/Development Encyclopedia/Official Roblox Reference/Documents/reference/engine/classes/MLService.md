---
title: MLService — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/MLService.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MLService.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# MLService

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MLService.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A service that runs in-engine machine learning inference by loading model
bundles and creating inference sessions.


`MLService` loads machine learning model bundles and produces
[MLSession](MLSession.md) objects used to run inference on the client. It fetches a
model asset and constructs a neural network session from the downloaded
bundle, which the returned [MLSession](MLSession.md) then executes.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service", "NotReplicated"]

**Memory Category:** Instances

## Methods

### MLService:CreateSessionAsync

Creates an [MLSession](MLSession.md) for the model bundle identified by the given
asset ID.


Fetches the model bundle identified by `assetId`, constructs a neural
network session from it, and resolves with a [MLSession](MLSession.md) wrapping
that session. As a yield function, it returns only once the model has been
downloaded and the session created; if the asset cannot be fetched or the
bundle is invalid, it raises an error instead of returning a session.


**Parameters**

- assetId (`string`): The asset ID of the model bundle to load.


**Returns**

- result (`MLSession`): An [MLSession](MLSession.md) created from the loaded model bundle.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20J-M.md#mlservice) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
