> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# DataStore Experience Limits

> [!success] Checked 2026-10-22
> [Error codes and limits](https://create.roblox.com/docs/cloud-services/data-stores/error-codes-and-limits).

On top of each server's budget, the whole experience has a shared budget. Game servers and Open Cloud spend the same pool. `C` is concurrent users in the experience, not players in one server.

Standard and ordered stores use the same experience formulas. Requests per minute:

| Kind | Formula | What spends it |
|---|---|---|
| Read | 300 + C × 40 | Gets, version reads, and the read half of `UpdateAsync` |
| Write | 300 + C × 20 | Sets, increments, and the write half of `UpdateAsync` |
| List | 300 + C × 2 | List and `GetSortedAsync` |
| Remove | 300 + C × 40 | `RemoveAsync` |

A quiet game with a busy Open Cloud script can throttle live servers, and the reverse. Cap each server with `SetRateLimitForRequestType`. Cap Open Cloud yourself. The docs' simple version is to wait `60 / requests-you-want-per-minute` seconds between calls. That cannot burst. A leaky bucket can.

Errors look like `StandardReadExperienceThrottled` or `StandardWriteGameServerThrottled`. The word Experience versus GameServer tells you which cap you hit. See [[DataStore Error Codes]].

## Links
[[DataStore Request Budgets]] · [[DataStore Limits]] · [[Open Cloud DataStore and Messaging APIs]] · [[Engine Services]]
