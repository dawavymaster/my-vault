> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# DataStore Error Codes

> [!success] Checked 2026-10-22
> [Error codes and limits](https://create.roblox.com/docs/cloud-services/data-stores/error-codes-and-limits).

Wrap every call in `pcall`. A failed write means the server did not get a success response. It does not prove the write never landed. Read the key back, without cache, before you assume it is unchanged.

Codes you will actually see:

| Code | Meaning |
|---|---|
| 101 | Empty key. |
| 102 | Key longer than 50 characters. |
| 103, 104 | The value cannot be stored. |
| 105 | Serialized value too big. |
| 301–306 | The matching queue was full, so the request was dropped. Get, Set, Increment, Update, GetSorted, Remove. |
| 401, 402 | The server is shutting down. `BindToClose` can still be running. See [[BindToClose and Server Shutdown]]. |
| 403 | Studio API access is off. |
| 509 | Writes are blocked on a personal RCC. |
| 511 | Metadata too big. |
| 512, 513 | User ids or metadata are the wrong shape. |

`KeyNotFound` is a missing key, not a corrupt store. `DatastoreThrottled` is the store. `KeyThrottled` is one key. Names ending in `ExperienceThrottled` are the universe cap. Names ending in `GameServerThrottled` are this server's cap.

Ordered `GetSortedAsync` page size is 1 to 100, and min/max have to be integers with max at least min.

`Pages:AdvanceToNextPageAsync` on the last page errors with "No pages to advance to." That is the end, not a failure of the store.

## Links
[[DataStore Request Budgets]] · [[DataStore Limits]] · [[DataStore Experience Limits]] · [[BindToClose and Server Shutdown]] · DataStoreService · [[Engine Services]]
