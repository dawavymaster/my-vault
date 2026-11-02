> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Player Data Session Pattern

> [!success] Checked 2026-10-22
> [Player data and purchasing](https://create.roblox.com/docs/cloud-services/data-stores/player-data-purchasing). The sample on that page is reference only. The docs say not to ship it without a long test.

Keep the profile in memory on the server.

- Read once on join. Write on a timer, on leave, and when a purchase must be recorded. Do not write on every coin.
- One table per player. One `UpdateAsync` updates coins and inventory together. Two keys can save one and fail the other.
- The client gets a copy for UI. The server copy is the one that saves. Do not replicate fields the client can abuse. See [[Secure Currency Handling]].
- If the load fails, retry. A fallback profile must not be written over a real one you have not loaded. Tell the player the save failed.
- Retries need a queue per key. A naive backoff can let an older retry land after a newer write. The docs' example is a failed set of `1` overwriting a later set of `2`.
- `UpdateAsync` still has to run in order. The transform can run more than once, so it cannot yield and it cannot grant items.
- Two servers with the same profile dupe items. That is [[DataStore Session Locking]].
- A receipt, the grant, and the "this receipt is done" flag belong in one transform. See [[ProcessReceipt Idempotency]].

## Links
[[DataStore Session Locking]] · [[DataStore UpdateAsync]] · [[ProcessReceipt Idempotency]] · [[Secure Currency Handling]] · Data and Saving · [[Engine Services]]
