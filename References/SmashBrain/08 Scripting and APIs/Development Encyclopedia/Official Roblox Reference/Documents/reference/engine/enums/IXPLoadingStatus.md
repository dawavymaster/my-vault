---
title: IXPLoadingStatus — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/IXPLoadingStatus.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/IXPLoadingStatus.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# IXPLoadingStatus

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/IXPLoadingStatus.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Describes the loading state of an IXP (in-experience experiment) layer fetch
operation.


[IXPLoadingStatus](IXPLoadingStatus.md) represents the lifecycle state of an HTTP request made
by `IXPService` to fetch IXP layer assignments for a subject (user, browser
tracker, or creator). Methods such as `GetUserLayerLoadingStatus()` and events
such as `OnUserLayerLoadingStatusChanged` return or pass this enum. Callers
should wait for [IXPLoadingStatus.Initialized](IXPLoadingStatus.md) before reading layer
variables; any error value indicates the fetch did not succeed and layer
variables will not be populated.


## Items

### None

The default status when the IXP controller is first constructed or after
layers have been cleared.


**Value:** 0

### Pending

An HTTP request to fetch layer assignments has been sent and a response is
awaited.


**Value:** 1

### Initialized

The HTTP request completed successfully and layer variable values have
been populated from the response.


**Value:** 2

### ErrorInvalidUser

The fetch failed because the requested subject (user) was invalid at the
time of the request.


**Value:** 3

### ErrorConnection

The HTTP request to fetch layer assignments failed due to a connection
error.


**Value:** 4

### ErrorJsonParse

The HTTP request succeeded but the response body could not be parsed as
valid JSON.


**Value:** 5

### ErrorTimedOut

The HTTP request to fetch layer assignments timed out before a response
was received.


**Value:** 6

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
