---
title: Rate limits — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: cloud/reference/rate-limits.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/cloud/reference/rate-limits.md
license: CC-BY-4.0 prose; MIT code samples
---

# Rate limits

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/cloud/reference/rate-limits.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

Rate limits control the number of requests you can make to endpoints within a specific time window. These limits help ensure service stability and protect Roblox resources from abuse.

## Discovery

There are two ways to determine rate limits: the reference documentation and response headers.

### Documentation pages

Public rate limits can be found under the **Limits** section for each endpoint on their documentation pages. View these sections to understand the rate limits that apply before making requests.



We strive to be as transparent as possible about rate limits, but additional, undocumented limits may apply, including for DDoS protection and service stability. Always ensure your application handles HTTP 429 rate limit responses. See [Handling rate limits](#handling-rate-limits) for guidance.

If you hit an undocumented rate limit that blocks your use case (or you would like higher limits for an endpoint), please leave feedback explaining your needs in the [Developer Forum](https://devforum.roblox.com/).



### Response headers

Many API responses include headers that provide information about your current rate limit status.

| Header                  | Description                                                                                                                           |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------- |
| `x-ratelimit-limit`     | The total number of requests allowed within the rate limit window. This may include multiple limit values for different time windows. |
| `x-ratelimit-remaining` | The number of requests you can still make with your current authentication. When this reaches 0, you receive HTTP 429 responses.   |
| `x-ratelimit-reset`     | The number of seconds remaining until your rate limit quota resets to the full limit.                                                 |

Here's an example of rate limit headers in an API response:

```text
x-ratelimit-limit: 1000, 1000;w=60, 1000;w=60
x-ratelimit-remaining: 998
x-ratelimit-reset: 20
```

In this example:

- You have 998 requests remaining out of your total limit.
- Your quota will reset in 20 seconds.

## Behavior

Rate limit behavior differs by authentication method and request origin, including whether you make requests from within a Roblox game.

### API key

Rate limits for API keys are applied across all API keys per owner, which can be either a user or a group. These limits are enforced consistently regardless of where the requests originate—whether from [HttpService](../../reference/engine/classes/HttpService.md), web applications, or other sources.

#### In-game with HttpService

When calling endpoints in-game using [HttpService](../../reference/engine/classes/HttpService.md), requests also contribute to the fixed limit of 500 HTTP requests per minute per Roblox game server. See [In-game HTTP requests](../../cloud-services/http-service.md) for more details.

### OAuth 2.0

OAuth 2.0 rate limits are applied per access token. Since each access token represents a unique combination of user and application, every user using your app receives their own independent rate limit quota.

## Handling rate limits

Write your code to expect and handle HTTP 429 (Too Many Requests) responses due to documented limits, abuse prevention, or high-load scenarios. When rate limited, check the `retry-after` response header as a guideline for when to retry. If there is no `retry-after` response header present, implement an exponential backoff retry strategy.

Related: [Subject index](../../../Indexes/cloud.md) · [Reference home](../../../INDEX.md)
