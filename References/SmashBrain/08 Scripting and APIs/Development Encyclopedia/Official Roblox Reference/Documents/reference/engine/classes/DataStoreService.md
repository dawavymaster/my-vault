---
title: DataStoreService — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/DataStoreService.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DataStoreService.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# DataStoreService

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DataStoreService.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A game service that gives access to persistent data storage across places in a
game.


**DataStoreService** exposes methods for getting [GlobalDataStore](GlobalDataStore.md) and
[OrderedDataStore](OrderedDataStore.md) objects. Data stores can only be accessed by game
servers, so you can only use [DataStoreService](DataStoreService.md) within a [Script](Script.md)
or a [ModuleScript](ModuleScript.md) that is used by a [Script](Script.md).

See [Data stores](../../../cloud-services/data-stores/index.md) for an
in-depth guide on data structure, management, error handling, limits, and
more.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service", "NotReplicated"]

**Memory Category:** Instances

**Code Samples:** ["DataStore-Budget"]

## Methods

### DataStoreService:GetDataStore

Creates a [DataStore](DataStore.md) instance with the provided name and scope.


This function creates a [DataStore](DataStore.md) instance with the provided name
and scope. Subsequent calls to this method with the same name/scope will
return the same object.

Using the `scope` parameter will restrict operations to that scope by
automatically prepending the scope to keys in all operations done on the
data store. This function also accepts an optional
[DataStoreOptions](DataStoreOptions.md) instance which includes options for enabling
[AllScopes](DataStoreOptions.md). See
[Versioning, listing, and caching](../../../cloud-services/data-stores/versioning-listing-and-caching.md#scopes)
for details on scope.


**Parameters**

- name (`string`): Name of the data store.


- scope (`string`): **(Optional)** A string specifying the scope.


- options (`Instance`): **(Optional)** A [DataStoreOptions](DataStoreOptions.md) instance to enable
experimental features and v2 API features.


**Returns**

- result (`DataStore`): A [DataStore](DataStore.md) instance with provided name and optional scope.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["DataStore"]

### DataStoreService:GetGlobalDataStore

Returns the default data store.


This function returns the default [GlobalDataStore](GlobalDataStore.md). If you want to
access a specific **named** data store instead, you should use the
[GetDataStore()](DataStoreService.md) function.

Note that the [DataStore](DataStore.md) returned by this function always uses the
scope `u`. See [Data stores](../../../cloud-services/data-stores/index.md)
for details on scope.


**Code Samples:** ["get-a-globaldatastore-instance"]

**Returns**

- result (`DataStore`): The default [GlobalDataStore](GlobalDataStore.md) instance.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["DataStore"]

### DataStoreService:GetOrderedDataStore

Get an [OrderedDataStore](OrderedDataStore.md) given a name and optional scope.


This method returns an [OrderedDataStore](OrderedDataStore.md), similar to the way
[GetDataStore()](DataStoreService.md) does with
[GlobalDataStores](GlobalDataStore.md). Subsequent calls to this method
with the same name/scope will return the same object.


**Code Samples:** ["OrderedDataStore-Basics"]

**Parameters**

- name (`string`): Name of the ordered data store.


- scope (`string`): **(Optional)** A string specifying the scope. Default is "global".


**Returns**

- result (`OrderedDataStore`): An [OrderedDataStore](OrderedDataStore.md) instance with the provided name and scope.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["DataStore"]

### DataStoreService:GetRequestBudgetForRequestType

Returns the number of requests that can be made by the given request type.


This function returns the number of data store requests that the current
place can make based on the given [DataStoreRequestType](../enums/DataStoreRequestType.md). Any
requests made that exceed this budget are subject to throttling.
Monitoring and adjusting the frequency of data store requests using this
function is recommended.


**Code Samples:** ["DataStoreService-GetRequestBudgetForRequestType1"]

**Parameters**

- requestType (`DataStoreRequestType`): The [DataStoreRequestType](../enums/DataStoreRequestType.md) to check the budget for.


**Returns**

- result (`int`): The number of data store requests that can currently be made for the
specified request type.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["DataStore"]

### DataStoreService:ListDataStoresAsync

Returns a [DataStoreListingPages](DataStoreListingPages.md) object for enumerating through all
of the experience's data stores.


Returns a [DataStoreListingPages](DataStoreListingPages.md) object for enumerating through all
of the experience's data stores. It accepts an optional `prefix` parameter
to only locate data stores whose names start with the provided prefix.

Only data stores containing at least one object will be listed via this
function.


**Parameters**

- prefix (`string`): **(Optional)** Prefix to enumerate data stores that start with the
given prefix.


- pageSize (`int`): **(Optional)** Number of items to be returned in each page. If no
value is given, the engine sends a default value of 0 to the data
store web service, which in turn defaults to 32 items per page.


- cursor (`string`): **(Optional)** Cursor to continue iteration.


**Returns**

- result (`DataStoreListingPages`): [DataStoreListingPages](DataStoreListingPages.md) instance containing
[DataStoreInfo](DataStoreInfo.md) instances that provide details such as name,
creation time, and time last updated.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["DataStore"]

### DataStoreService:SetRateLimitForRequestType

Sets the rate limit for a given request type per minute.


Sets the per-server rate limit (requests per minute) for a given Data
Store request type. The configured limit overrides the default rate limit
for that request type on the current server. The rate limit is calculated
as `rateLimit = baseLimit + (perPlayerLimit * numPlayers)`, where
`numPlayers` is the current number of active players on the server.
[DataStoreRequestType.OnUpdate](../enums/DataStoreRequestType.md) and
[DataStoreRequestType.UpdateAsync](../enums/DataStoreRequestType.md)
cannot be configured with this function. Calling this API with those
request types will result in an error.

You should call this API **once per request type during server
initialization**. We don't recommend calling this API during active
experience logic. If called multiple times, the new limit definitions will
immediately overwrite the previous ones.

The `baseLimit` and `perPlayerLimit` have different constraints depending
on the request type. See the table below for more information.

##### Constraints by Request Type

| Request Type            | baseLimit constraints | perPlayerLimit constraints |
| :---------------------- | :-------------------- | :------------------------- |
| GetAsync                | [0, 60]               | [0, 40]                    |
| SetIncrementAsync       | [0, 60]               | [0, 40]                    |
| UpdateAsync             | N/A                   | N/A                        |
| GetSortedAsync          | [0, 5]                | [0, 2]                     |
| SetIncrementSortedAsync | [0, 30]               | [0, 5]                     |
| OnUpdate                | N/A                   | N/A                        |
| ListAsync               | [0, 5]                | [0, 2]                     |
| GetVersionAsync         | [0, 5]                | [0, 2]                     |
| RemoveVersionAsync      | [0, 5]                | [0, 2]                     |
| StandardRead            | [0, 10000]            | [0, 200]                   |
| StandardWrite           | [0, 10000]            | [0, 200]                   |
| StandardList            | [0, 10000]            | [0, 200]                   |
| StandardRemove          | [0, 10000]            | [0, 200]                   |
| OrderedRead             | [0, 10000]            | [0, 200]                   |
| OrderedWrite            | [0, 10000]            | [0, 200]                   |
| OrderedList             | [0, 10000]            | [0, 200]                   |
| OrderedRemove           | [0, 10000]            | [0, 200]                   |


**Code Samples:** ["DataStoreService-SetRateLimitForRequestType1"]

**Parameters**

- requestType (`DataStoreRequestType`): The [DataStoreRequestType](../enums/DataStoreRequestType.md) to configure the rate limit for.


- baseLimit (`int`): The base number of requests allowed per minute regardless of player
count.


- perPlayerLimit (`int`): The additional number of requests per minute granted for each
connected player.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["DataStore"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20D-F.md#datastoreservice) — 6 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
