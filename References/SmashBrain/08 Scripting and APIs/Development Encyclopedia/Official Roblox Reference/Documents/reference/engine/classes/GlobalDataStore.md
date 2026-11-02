---
title: GlobalDataStore — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/GlobalDataStore.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GlobalDataStore.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# GlobalDataStore

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GlobalDataStore.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

An object that exposes methods to access a single data store.


A **GlobalDataStore** exposes functions for saving and loading data for the
[DataStoreService](DataStoreService.md).

See [Data stores](../../../cloud-services/data-stores/index.md) for an
in-depth guide on data structure, management, error handling, limits, and
more.

Ordered data stores do not support versioning and metadata, so
[DataStoreKeyInfo](DataStoreKeyInfo.md) is always `nil` for keys in an
[OrderedDataStore](OrderedDataStore.md). If you need versioning and metadata support, use a
[DataStore](DataStore.md).


**Inherits:** [Instance](Instance.md)

**Descendants:** [DataStore](DataStore.md), [OrderedDataStore](OrderedDataStore.md)

**Tags:** ["NotCreatable", "NotReplicated"]

**Memory Category:** Instances

## Methods

### GlobalDataStore:BatchGetAsync

Returns the values of multiple keys from the data store in a single
request.


This function retrieves the values of multiple keys in a single request.

This method is currently only supported on [OrderedDataStore](OrderedDataStore.md).
Calling it on a standard [GlobalDataStore](GlobalDataStore.md) or [DataStore](DataStore.md) will
throw an error.

Unlike [GlobalDataStore:GetAsync()](GlobalDataStore.md), this method does not return
[DataStoreKeyInfo](DataStoreKeyInfo.md) since ordered data stores do not support
versioning or metadata.

The returned dictionary maps each key to a table with a `value` field. For
example, if you request keys `{"coins", "gems"}`, the result might look
like:

```lua
{
    coins = { value = 100 },
    gems = { value = 50 }
}
```

Keys that do not exist in the data store or have empty values are omitted
from the result rather than returning nil values.

#### Limits

The `keys` array must contain at least one key and no more than the
server-configured maximum (default 100). Exceeding the limit will throw an
error. Each call counts against the ordered data store read budget based
on the number of keys requested.


**Code Samples:** ["GlobalDataStore-BatchGetAsync1"]

**Parameters**

- keys (`Array`): An array of key name strings to retrieve. The maximum number of keys
per request is determined by a server-side limit (default 100).


- options (`Dictionary`): **(Optional)** Unused; has no effect.


**Returns**

- result (`Dictionary`): A dictionary mapping each requested key (string) to a table containing
a `value` field with the key's current value. Keys that don't exist or
have no value are omitted from the result.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["DataStore"]

### GlobalDataStore:GetAsync

Returns the value of a key in a specified data store and a
[DataStoreKeyInfo](DataStoreKeyInfo.md) instance.


This function returns the latest value of the provided key and a
[DataStoreKeyInfo](DataStoreKeyInfo.md) instance. If the key does not exist or if the
latest version has been marked as deleted, both return values will be
`nil`.

Keys are cached locally for 4 seconds after the first read. A
[GlobalDataStore:GetAsync()](GlobalDataStore.md) call within these 4 seconds returns a
value from the cache. Modifications to the key by
[GlobalDataStore:SetAsync()](GlobalDataStore.md) or
[GlobalDataStore:UpdateAsync()](GlobalDataStore.md) apply to the cache immediately and
restart the 4 second timer.

To get a specific version, such as a version before the latest, use
[DataStore:GetVersionAsync()](DataStore.md).


**Parameters**

- key (`string`): The key name for which the value is requested. If
[DataStoreOptions.AllScopes](DataStoreOptions.md) was set to true when accessing the
data store through [DataStoreService:GetDataStore()](DataStoreService.md), this key
name must be prepended with the original scope as in "scope/key".


- options (`DataStoreGetOptions`): **(Optional)** A [DataStoreGetOptions](DataStoreGetOptions.md) instance that controls
aspects of the read, such as whether to bypass the locally cached
value via its [DataStoreGetOptions.UseCache](DataStoreGetOptions.md) property.


**Returns**

- result (`Tuple`): The value of the entry in the data store with the given key and a
[DataStoreKeyInfo](DataStoreKeyInfo.md) instance that includes the version number,
date and time the version was created, and functions to retrieve
[UserIds](Player.md) and metadata.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["DataStore"]

### GlobalDataStore:IncrementAsync

Increments the value of a key by the provided amount (both must be
integers).


This function increments the value of a key by the provided amount (both
must be integers).

Values in [GlobalDataStores](GlobalDataStore.md) are **versioned** as
outlined in
[versioning](../../../cloud-services/data-stores/versioning-listing-and-caching.md#versioning).
[OrderedDataStores](OrderedDataStore.md) do not support versioning, so
calling this method on an ordered data store key will overwrite the
current value with the incremented value and make previous versions
inaccessible.


**Parameters**

- key (`string`): Key name for which the value should be updated. If
[DataStoreOptions.AllScopes](DataStoreOptions.md) was set to true when accessing the
data store through [DataStoreService:GetDataStore()](DataStoreService.md), this key
name must be prepended with the original scope as in "scope/key".


- delta (`int`): Amount to increment the current value by.


- userIds (`Array`): **(Optional)** A table of [UserIds](Player.md) to associate
with the key.


- options (`DataStoreIncrementOptions`): **(Optional)** [DataStoreIncrementOptions](DataStoreIncrementOptions.md) instance that
combines multiple additional parameters as custom metadata and allows
for future extensibility.


**Returns**

- result (`Variant`): The updated value of the entry in the data store with the given key.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["DataStore"]

### GlobalDataStore:OnUpdate

Sets a callback function to be executed any time the value associated with
a key is changed.


This function sets `callback` as the function to be run any time the value
associated with the `key` changes. Once every minute, OnUpdate polls for
changes by other servers. Changes made on the same server will run the
function immediately. In other words, functions like
[IncrementAsync()](GlobalDataStore.md),
[SetAsync()](GlobalDataStore.md), and
[UpdateAsync()](GlobalDataStore.md) change the key's value
in the data store and will cause the function to run.

It's recommended that you **disconnect** the connection when the
subscription to the key is no longer needed.


**Code Samples:** ["GlobalDataStore-OnUpdate1"]

**Parameters**

- key (`string`): The key identifying the entry being retrieved from the data store.


- callback (`Function`): The function to be executed any time the value associated with **key**
is changed.


**Returns**

- result (`RBXScriptConnection`): The connection to the key being tracked for updates.


**Tags:** ["Deprecated"]

**Deprecation Message:** This function has been deprecated and should not be used in new work. You
can use the `Class.MessagingService|Cross Server Messaging Service` to
publish and subscribe to topics to receive near real-time updates,
completely replacing the need for this function.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["DataStore"]

### GlobalDataStore:RemoveAsync

Removes the specified key while also retaining an accessible version.


This function marks the specified key as deleted by creating a new
"tombstone" version of the key. Prior to this, it returns the latest
version prior to the remove call.

After a key is removed via this function,
[GlobalDataStore:GetAsync()](GlobalDataStore.md) calls for the key will return `nil`.
Older versions of the key remain accessible through
[DataStore:ListVersionsAsync()](DataStore.md) and
[DataStore:GetVersionAsync()](DataStore.md), assuming they have not expired.

[OrderedDataStore](OrderedDataStore.md) does not support versioning, so calling
[RemoveAsync()](GlobalDataStore.md) on an
[OrderedDataStore](OrderedDataStore.md) key will permanently delete it.

Removed objects will be deleted permanently after 30 days.

If the previous values were already deleted via
[GlobalDataStore:RemoveAsync()](GlobalDataStore.md) or
[DataStore:RemoveVersionAsync()](DataStore.md), the function will return `nil`,
`nil` for value and [DataStoreKeyInfo](DataStoreKeyInfo.md) respectively.


**Parameters**

- key (`string`): Key name to be removed. If [DataStoreOptions.AllScopes](DataStoreOptions.md) was set
to true when accessing the data store through
[DataStoreService:GetDataStore()](DataStoreService.md), this key name must be
prepended with the original scope as in "scope/key".


**Returns**

- result (`Tuple`): The value of the data store prior to deletion and a
[DataStoreKeyInfo](DataStoreKeyInfo.md) instance that includes the version number,
date and time the version was created, and functions to retrieve
[UserIds](Player.md) and metadata.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["DataStore"]

### GlobalDataStore:SetAsync

Sets the value of the data store for the given key.


This function sets the latest value, [UserIds](Player.md), and
metadata for the given key.

Values in [GlobalDataStores](GlobalDataStore.md) are **versioned** as
outlined in
[versioning](../../../cloud-services/data-stores/versioning-listing-and-caching.md#versioning).
[OrderedDataStores](OrderedDataStore.md) do not support versioning, so
calling this method on an ordered data store key will overwrite the
current value and make previous versions inaccessible.

Metadata definitions must always be updated with a value, even if there
are no changes to the current value; otherwise the current value will be
lost.

Any string being stored in a data store must be valid
[UTF-8](../libraries/utf8.md). In UTF-8, values greater than 127 are used
exclusively for encoding multi-byte codepoints, so a single byte greater
than 127 will not be valid UTF-8 and the
[GlobalDataStore:SetAsync()](GlobalDataStore.md) attempt will fail.

#### Set vs. Update

[GlobalDataStore:SetAsync()](GlobalDataStore.md) is best for a quick update of a
specific key, and it only counts against the write limit. However, it may
cause data inconsistency if two servers attempt to set the same key at the
same time. [GlobalDataStore:UpdateAsync()](GlobalDataStore.md) is safer for handling
multi-server attempts because it reads the current key value (from
whatever server last updated it) before making any changes. However, it's
somewhat slower because it reads before it writes, and it also counts
against both the read and write limit.


**Parameters**

- key (`string`): Key name for which the value should be set. If
[DataStoreOptions.AllScopes](DataStoreOptions.md) was set to true when accessing the
data store through [DataStoreService:GetDataStore()](DataStoreService.md), this key
name must be prepended with the original scope as in "scope/key".


- value (`Variant`): The value that the data store key will be set to.


- userIds (`Array`): Table of [UserIds](Player.md), highly recommended to assist
with GDPR tracking/removal.


- options (`DataStoreSetOptions`): **(Optional)** [DataStoreSetOptions](DataStoreSetOptions.md) instance that allows for
metadata specification on the key.


**Returns**

- result (`Variant`): The version identifier of the newly created version. It can be used to
retrieve key info using
[GetVersionAsync()](DataStore.md) or to remove it
using [RemoveVersionAsync()](DataStore.md).


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["DataStore"]

### GlobalDataStore:UpdateAsync

Updates a key's value with a new value from the specified callback
function.


This function retrieves the value and metadata of a key from the data
store and updates it with a new value determined by the callback function
specified through the second parameter. If the callback returns `nil`, the
write operation is cancelled and the value remains unchanged.

Values in [GlobalDataStores](GlobalDataStore.md) are **versioned** as
outlined in
[versioning](../../../cloud-services/data-stores/versioning-listing-and-caching.md#versioning).
[OrderedDataStores](OrderedDataStore.md) do not support versioning, so
calling this method on an ordered data store key will overwrite the
current value and make previous versions inaccessible.

In cases where another game server updated the key in the short timespan
between retrieving the key's current value and setting the key's value,
[GlobalDataStore:UpdateAsync()](GlobalDataStore.md) will call the function again,
discarding the result of the previous call. The function will be called as
many times as needed until the data is saved **or** until the callback
function returns `nil`. This can be used to ensure that no data is
overwritten.

Any string being stored in a data store must be valid
[UTF-8](../libraries/utf8.md). In UTF-8, values greater than 127 are used
exclusively for encoding multi-byte codepoints, so a single byte greater
than 127 will not be valid UTF-8 and the
[GlobalDataStore:UpdateAsync()](GlobalDataStore.md) attempt will fail.

#### Set vs. Update

[GlobalDataStore:SetAsync()](GlobalDataStore.md) is best for a quick update of a
specific key, and it only counts against the write limit. However, it may
cause data inconsistency if two servers attempt to set the same key at the
same time. [GlobalDataStore:UpdateAsync()](GlobalDataStore.md) is safer for handling
multi-server attempts because it reads the current key value (from
whatever server last updated it) before making any changes. However, it's
somewhat slower because it reads before it writes, and it also counts
against both the read and write limit.

#### Callback Function

The callback function accepts two arguments:

- Current value of the key prior to the update.
- [DataStoreKeyInfo](DataStoreKeyInfo.md) instance that contains the latest version
  information (this argument can be ignored if metadata is not being
  used).

In turn, the callback function returns up to three values:

- The new value to set for the key.
- An array of [UserIds](Player.md) to associate with the key.
  [DataStoreKeyInfo:GetUserIds()](DataStoreKeyInfo.md) should be returned unless the
  existing IDs are being changed; otherwise all existing IDs will be
  cleared.
- A Luau table containing metadata to associate with the key.
  [DataStoreKeyInfo:GetMetadata()](DataStoreKeyInfo.md) should be returned unless the
  existing metadata is being changed; otherwise all existing metadata will
  be cleared.

If the callback returns `nil` instead, the current server will stop
attempting to update the key.

The callback function cannot yield, so do **not** include calls like
[task.wait()](../libraries/task.md).


**Parameters**

- key (`string`): Key name for which the value should be updated. If
[DataStoreOptions.AllScopes](DataStoreOptions.md) was set to true when accessing the
data store through [DataStoreService:GetDataStore()](DataStoreService.md), this key
name must be prepended with the original scope as in "scope/key".


- transformFunction (`Function`): Transform function that takes the current value and
[DataStoreKeyInfo](DataStoreKeyInfo.md) as parameters and returns the new value along
with optional [UserIds](Player.md) and metadata.


**Returns**

- result (`Tuple`): The updated value of the entry in the data store with the given key
and a [DataStoreKeyInfo](DataStoreKeyInfo.md) instance that includes the version
number, date and time the version was created, and functions to
retrieve [UserIds](Player.md) and metadata.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["DataStore"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20G-I.md#globaldatastore) — 7 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
