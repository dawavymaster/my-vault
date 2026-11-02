> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Open Cloud Request Budgets

> [!warning] Checked 2026-10-22
> [Rate limits](https://create.roblox.com/docs/cloud/reference/rate-limits), [asset usage](https://create.roblox.com/docs/cloud/guides/usage-assets), [messaging usage](https://create.roblox.com/docs/cloud/guides/usage-messaging), [place publishing usage](https://create.roblox.com/docs/cloud/guides/usage-place-publishing), and the [assets](https://create.roblox.com/docs/cloud/reference/features/assets), [universes](https://create.roblox.com/docs/cloud/reference/features/universes), and [places](https://create.roblox.com/docs/cloud/reference/features/places) references. The asset usage guide says its API contains beta endpoints.

An API-key limit is shared by every key of that owner, user or group, whether the call comes from `HttpService` or from the web. An OAuth limit is per access token. The sample `x-ratelimit-limit: 1000` on the rate-limits page is an example, not a budget. Undocumented limits can still return 429. Use `retry-after` when it is present. Otherwise back off.

[[HttpService Limits]] says the Open Cloud pool is 2,500 per minute and does not spend the 500 external requests. The rate-limits page says an in-game `HttpService` call also counts toward that 500 per server. Both sentences stay. DataStore budgets shared with Open Cloud stay on [[DataStore Experience Limits]].

## Assets

Create or update of asset content is one asset per call, and the usage guide caps that file at 20 MB. A metadata-only update is not under the type limits below. The same page says a video may be up to 3.75 GB. Those two size sentences stay.

- Audio: up to 7 minutes. 100 uploads per month if ID-verified, 10 per month if not. Content cannot be updated.
- Image or decal: smaller than 8000 by 8000. Content cannot be updated.
- Video: up to 5 minutes, up to 4096 by 2160, and up to 20 uploads per day if the account is 13+ and ID-verified. The page states no cap for anyone else. Content cannot be updated.
- A mesh upload accepts only content that came from the asset delivery API. A model upload becomes a package.

The usage guide says endpoints that do not create an asset or change its content have no restrictions. The assets reference still publishes per-minute limits on those reads. Both stay.

| Call | Per API-key owner | Per OAuth token |
|---|---|---|
| Create, get, or patch `assets/v1/assets` | 120 / minute | 120 / minute |
| List or get versions, roll back, archive, restore | 100 / minute | 100 / minute |
| Get the upload operation | 300 / minute | 300 / minute |
| Asset delivery reads | 1,000 / minute | 1,000 / minute |
| List asset quotas | 60 / minute | 60 / minute |
| Patch asset permissions | 100 / minute | not listed |
| `generateSpeechAsset` | 4 / second | 4 / second |

Create, update, versions, and quota reads are marked beta on the reference.

## Messaging and places

Open Cloud publish uses the same budgets as in-game `MessagingService`. See [[MessagingService Limits]]. Do not add a second copy of that table. On top of it, both publish endpoints allow 5,000 requests per minute per API-key owner and per OAuth token. The v2 page says the usage-guide throttle still applies. v2 publish is stable. The v1 topic publish is beta.

The place publishing guide states no per-minute budget. It only accepts HTTPS, and it does not update `EditableImage`, `EditableMesh`, `PartOperation`, `SurfaceAppearance`, or `BaseWrap`. The reference for `POST .../versions` is 30 per minute per API-key owner and lists no OAuth figure. That endpoint is beta. Get or patch a place is 100 per minute for either auth type.

Reading or writing one instance, listing its children, or reading that operation is 45 per minute per API-key owner. The page lists no OAuth figure. A get or a child list fails the operation with 422 past 500,000 bytes. A script source update allows 200,000 bytes after UTF-8 encoding. These instance calls are beta.

Restarting a universe's servers is 30 per minute per API-key owner and per OAuth token.

## Links
[[Networking and Security]] · [[HTTP Request Security]] · [[HttpService Limits]] · [[MessagingService Limits]] · [[DataStore Experience Limits]] · [[Open Cloud API Keys]] · [[Open Cloud DataStore and Messaging APIs]]
