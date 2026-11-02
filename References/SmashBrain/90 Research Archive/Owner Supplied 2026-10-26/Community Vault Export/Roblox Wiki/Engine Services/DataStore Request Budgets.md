> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# DataStore Request Budgets

> [!success] Checked 2026-10-22
> [Error codes and limits](https://create.roblox.com/docs/cloud-services/data-stores/error-codes-and-limits). The old "60 + players × 10" line in this note was wrong.

Each server has a default budget per minute. `n` is players in that server. A new server also gets a one-time startup burst. Read the live number with `GetRequestBudgetForRequestType`. The request types on the current page are `StandardRead`, `StandardWrite`, `StandardList`, `StandardRemove`, and the `Ordered*` matches. `SetRateLimitForRequestType` can set a server's own cap.

Standard stores, requests per minute:

| Budget | Calls | Default |
|---|---|---|
| `StandardRead` | `GetAsync`, `GetVersionAsync`, `GetVersionAtTimeAsync`, and the read half of `UpdateAsync` | 60 + n × 40 |
| `StandardWrite` | `SetAsync`, `IncrementAsync`, and the write half of `UpdateAsync` | 60 + n × 40 |
| `StandardList` | `ListDataStoresAsync`, `ListKeysAsync`, `ListVersionsAsync` | 5 + n × 2 |
| `StandardRemove` | `RemoveAsync` | 60 + n × 40 |

`UpdateAsync` spends one read and one write.

Ordered stores: read is also 60 + n × 40. Write and remove are 30 + n × 5. `GetSortedAsync` is 5 + n × 2.

The whole experience has a second cap shared with Open Cloud. See [[DataStore Experience Limits]].

Each of the set, ordered-set, get, and ordered-get queues holds 30 requests. Past that, the call is dropped. The dropped-request codes are 301 through 306. See [[DataStore Error Codes]].

Studio Run mode uses a separate, often lower, static budget. The limits page says to test budgets in Team Create, not Run mode.

The current limits page does not list a 6-second cooldown on one key. It limits a key by megabytes per minute. See [[DataStore Limits]]. Do not hammer one key anyway.

## Links
[[DataStore Limits]] · [[DataStore Experience Limits]] · [[DataStore Error Codes]] · [[DataStore UpdateAsync]] · DataStoreService · [[Engine Services]]
