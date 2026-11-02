---
title: DataStore — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/DataStore.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DataStore.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# DataStore

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DataStore.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A [GlobalDataStore](GlobalDataStore.md) that also supports versioning, key metadata, and
enumerating keys.


See [Data stores](../../../cloud-services/data-stores/index.md) for an
in-depth guide on data structure, management, error handling, limits, and
more.


**Inherits:** [GlobalDataStore](GlobalDataStore.md)

**Tags:** ["NotCreatable", "NotReplicated"]

**Memory Category:** Instances

## Methods

### DataStore:GetVersionAsync

Retrieves the specified key version.


This function retrieves the specified key version as well as a
[DataStoreKeyInfo](DataStoreKeyInfo.md) instance. A version identifier can be found
through [DataStore:ListVersionsAsync()](DataStore.md) or alternatively be the
identifier returned by [GlobalDataStore:SetAsync()](GlobalDataStore.md).


**Parameters**

- key (`string`): Key name for which the version info is requested. If
[DataStoreOptions.AllScopes](DataStoreOptions.md) was set to true when accessing the
data store through [DataStoreService:GetDataStore()](DataStoreService.md), this key
name must be prepended with the original scope as in "scope/key".


- version (`string`): Version number of the key for which the version info is requested.


**Returns**

- result (`Tuple`): The value of the key at the specified version and a
[DataStoreKeyInfo](DataStoreKeyInfo.md) instance that includes the version number,
date and time the version was created, and functions to retrieve
[UserIds](Player.md) and metadata.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["DataStore"]

### DataStore:GetVersionAtTimeAsync

Retrieves the key version that was current at a given time.


This function retrieves the key version that was current at a given time
as well as a [DataStoreKeyInfo](DataStoreKeyInfo.md) instance.


**Code Samples:** ["retrieving-datastore-versions-by-time"]

**Parameters**

- key (`string`): Key name for which the version info is requested. If
[DataStoreOptions.AllScopes](DataStoreOptions.md) was set to true when accessing the
data store through [DataStoreService:GetDataStore()](DataStoreService.md), this key
name must be prepended with the original scope as in "scope/key".


- timestamp (`int64`): Unix timestamp in milliseconds for which the requested version was
current. Must be greater than zero. Must not be more than ten minutes
in the future.


**Returns**

- result (`Tuple`): The value of the key that was current at the specified time and a
[DataStoreKeyInfo](DataStoreKeyInfo.md) instance that includes the version number,
date and time the version was created, and functions to retrieve
[UserIds](Player.md) and metadata. `nil` if no available
version was current at the requested time.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["DataStore"]

### DataStore:ListKeysAsync

Returns a [DataStoreKeyPages](DataStoreKeyPages.md) object for enumerating through keys of
a data store.


This function returns a [DataStoreKeyPages](DataStoreKeyPages.md) object for enumerating
through keys of a data store. It accepts an optional `prefix` parameter to
only locate keys whose names start with the provided prefix.

If [DataStoreOptions.AllScopes](DataStoreOptions.md) was set to true when accessing the
data store through [DataStoreService:GetDataStore()](DataStoreService.md), keys will be
returned with all scopes as prefixes.


**Parameters**

- prefix (`string`): **(Optional)** Prefix to use for locating keys.


- pageSize (`int`): **(Optional)** Number of items to be returned in each page. If no
value is given, the engine sends a default value of 0 to the data
store web service, which in turn defaults to 50 items per page.


- cursor (`string`): **(Optional)** Cursor to continue iteration.


- excludeDeleted (`boolean`): **(Optional)** Exclude deleted keys from being returned.

When enabled ListKeys will check up to 512 keys. If all checked keys
are deleted then it will return an empty list with a cursor to
continue iteration.


**Returns**

- result (`DataStoreKeyPages`): A [DataStoreKeyPages](DataStoreKeyPages.md) instance that enumerates the keys as
[DataStoreKey](DataStoreKey.md) instances.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["DataStore"]

### DataStore:ListVersionsAsync

Enumerates all versions of a key.


This function enumerates versions of the specified key in either ascending
or descending order specified by a [SortDirection](../enums/SortDirection.md) parameter. It can
optionally filter the returned versions by minimum and maximum timestamp.


**Code Samples:** ["retrieving-datastore-versions-with-a-date-filter"]

**Parameters**

- key (`string`): Key name for the versions to list. If
[DataStoreOptions.AllScopes](DataStoreOptions.md) was set to true when accessing the
data store through [DataStoreService:GetDataStore()](DataStoreService.md), this key
name must be prepended with the original scope as in "scope/key".


- sortDirection (`SortDirection`): **(Optional)** Enum specifying ascending or descending sort order.


- minDate (`int64`): **(Optional)** Unix timestamp in milliseconds after which the versions
should be listed.


- maxDate (`int64`): **(Optional)** Unix timestamp in milliseconds up to which the versions
should be listed.


- pageSize (`int`): **(Optional)** Number of items to be returned in each page. If no
value is given, the engine sends a default value of 0 to the data
store web service, which in turn defaults to 1024 items per page.


**Returns**

- result (`DataStoreVersionPages`): A [DataStoreVersionPages](DataStoreVersionPages.md) instance that enumerates all the
versions of the key as [DataStoreObjectVersionInfo](DataStoreObjectVersionInfo.md) instances.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["DataStore"]

### DataStore:RemoveVersionAsync

Permanently deletes the specified version of a key.


This function permanently deletes the specified version of a key. Version
identifiers can be found through [DataStore:ListVersionsAsync()](DataStore.md).

Unlike [GlobalDataStore:RemoveAsync()](GlobalDataStore.md), this function does not
create a new "tombstone" version and the removed value cannot be retrieved
later.


**Parameters**

- key (`string`): Key name for which a version is to be removed. If
[DataStoreOptions.AllScopes](DataStoreOptions.md) was set to true when accessing the
data store through [DataStoreService:GetDataStore()](DataStoreService.md), this key
name must be prepended with the original scope as in "scope/key".


- version (`string`): Version number of the key to remove.


**Returns**

- result (`()`): 

**Tags:** ["Yields", "Deprecated"]

**Deprecation Message:** This method is deprecated. Do not use it for new work.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["DataStore"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20D-F.md#datastore) — 5 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
