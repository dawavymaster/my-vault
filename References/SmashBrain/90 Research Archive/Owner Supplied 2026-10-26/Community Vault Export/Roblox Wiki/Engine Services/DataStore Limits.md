> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# DataStore Limits

> [!success] Checked 2026-10-22
> [Error codes and limits](https://create.roblox.com/docs/cloud-services/data-stores/error-codes-and-limits).

| Piece | Max |
|---|---|
| Data store name, scope, key | 50 characters each. Measure with `string.len`. |
| Value | 4,194,304 characters after it is stored as a string. Check with `#HttpService:JSONEncode(data)`. |
| Metadata key | 50 characters |
| Metadata value | 250 characters |
| All metadata together | 300 characters. The page also lists key-value pairs at 300. |

Throughput is per key, across every server, over the last 60 seconds. Reads (`GetAsync`, versions, list versions, and the read in `UpdateAsync`) share **25 MB per minute**. Writes (`SetAsync`, `IncrementAsync`, `UpdateAsync`, `RemoveAsync`) share **4 MB per minute**. Each request is rounded up to the next kilobyte, so 800 bytes counts as 1 KB. Going over is `KeyThrottled`. A hot data store name, not just one key, is `DatastoreThrottled`.

Storage for the latest version of every key is `500 MB + 1 MB × lifetime users`. A lifetime user is anyone who joined once. Roblox compresses for you. Do not pre-compress. Only the latest version counts. A data store deleted through Open Cloud still counts for the 30 days until it is actually gone.

The [Extended Services](https://create.roblox.com/docs/cloud-services/extended-services) price table, checked the same day, still lists a default of `100 MB + 1 MB × lifetime players`, and lower request defaults (Get 250, Set 250, List 10, Remove 100, plus the CCU terms). The error-codes page lists 500 MB and 300 for those four. Use the error-codes page for the live free quota. Confirm a real universe in Creator Hub before you plan around either table.

Values have to be JSON-safe. No `NaN`, no Instances, no mixed tables. See [[HttpService JSON]].

Request rates are [[DataStore Request Budgets]] and [[DataStore Experience Limits]].

## Links
[[DataStore Request Budgets]] · [[DataStore Experience Limits]] · [[DataStore Error Codes]] · DataStoreService · [[HttpService JSON]] · [[Engine Services]]
