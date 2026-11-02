> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# HttpService Request

> [!success] Checked 2026-10-22
> [HttpService:RequestAsync](https://create.roblox.com/docs/reference/engine/classes/HttpService#RequestAsync) and [HttpService:GetAsync](https://create.roblox.com/docs/reference/engine/classes/HttpService#GetAsync).

`RequestAsync` yields. Security is None, thread safety is Unsafe, and the capability is Network. It takes one dictionary and returns a dictionary.

The response dictionary has:

- `Success`, true only when `StatusCode` is 200 through 299.
- `StatusCode`, the HTTP response code.
- `StatusMessage`, the status message sent back.
- `Headers`, a dictionary of response headers.
- `Body`, the content received in the response.

The request dictionary has:

- `Url`, required. It must use `http` or `https`.
- `Method`, optional. The page says it is most often `GET` or `POST`, and it does not name the default when the field is left off.
- `Headers`, optional. Most headers are accepted. Not all are. `Content-Length` comes from the body. `User-Agent` and `Roblox-Id` are locked. `Accept` and `Cache-Control` use defaults that can be overridden. The page does not publish those default values.
- `Body`, optional. Any string, including binary data. It must be left off for `GET` and `HEAD`. The method does not detect the body format. Set `Content-Type` to `text/plain`, `text/xml`, `application/xml`, `application/json`, or `application/x-www-form-urlencoded`.
- `Compress`, optional. `HttpCompression.None` or `HttpCompression.Gzip`. The page names no default.
- `Timeout`, optional, in seconds. It must be greater than zero and no greater than the default request timeout. The page does not publish that default.

Listed methods are `GET`, `HEAD`, `POST`, `PUT`, `DELETE`, `OPTIONS`, `TRACE`, and `PATCH`. `GET` and `HEAD` do not support `Body`. The page marks `GET`, `HEAD`, `OPTIONS`, and `TRACE` safe, and `POST`, `PUT`, `DELETE`, and `PATCH` not safe.

`GetAsync` also yields, with the same security, thread safety, and capability. It sends only a `GET`. The arguments are `url`, `nocache` (default `false`), and `headers`, not one dictionary. It returns only the response body as a string. The page calls it a shorthand and says `RequestAsync` should be used in most cases. `nocache` true skips the cache for that same `url`. `url` can be a `Secret` built with `GetSecret`, `AddPrefix`, and `AddSuffix`. The `RequestAsync` `Url` field is described as a string. That page does not say `Url` accepts a `Secret`. Its Open Cloud sample puts the secret in the `x-api-key` header. The `GetAsync` sample says `HttpService` cannot be used by a `LocalScript`, and that HTTP requests must be enabled. The `RequestAsync` sample says to enable HTTP requests. `GetAsync` does not mention `Timeout`.

JSON encode rules stay on [[HttpService JSON]]. The request budgets stay on [[HttpService Limits]].

> [!warning] Two sentences disagree
> The error section says `RequestAsync` raises if the response times out, or if the target server rejects the request. `Success` is false when the status is outside 200–299, and the sample prints that status from the returned dictionary. `HEAD` says the response has no `Body` element. The response table still lists `Body` and calls it the request body received in the response. This page says `Url` may use `http` or `https`, and that most headers are accepted. [[HttpService Limits]] says HTTPS only, and that the only headers you may set are `x-api-key` and `content-type`.

## Links

[[HttpService]] · [[HttpService JSON]] · [[HttpService Limits]] · [[HTTP Request Security]] · [[Engine Services]]
