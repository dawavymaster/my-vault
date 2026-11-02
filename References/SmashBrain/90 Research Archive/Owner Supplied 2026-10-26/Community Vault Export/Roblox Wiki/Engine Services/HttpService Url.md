> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# HttpService Url

> [!success] Checked 2026-10-22
> [HttpService:UrlEncode](https://create.roblox.com/docs/reference/engine/classes/HttpService#UrlEncode).

`UrlEncode` percent-encodes a string. Reserved characters are written as `%` plus two hexadecimal characters. The signature is `UrlEncode(input: string): string`. The method line does not say it yields. Security is `None`. Thread safety is `Safe`. The capability is `Network`.

`input` is the string to encode. The parameter table calls it a URL and lists no default. The return is the encoded string.

The page names this for a URL passed to `GetAsync` or `PostAsync`, and for `POST` data of type `application/x-www-form-urlencoded` (`HttpContentType.ApplicationUrlEncoded`). Encoding `https://www.roblox.com/discover#/` returns `https%3A%2F%2Fwww%2Eroblox%2Ecom%2Fdiscover%23%2F`.

The sample prose does not name a space. Its printed result uses `%20` for each space in `Je suis allé au cinéma.`

GUID format stays on [[HttpService GUID]].

> [!warning] Two sentences disagree
> The sample says only unreserved characters are left as themselves: letters, numbers, and `-_.~`. Both examples still encode `.` as `%2E`. The same sample says `é` is transformed into `%C3`. The printed result shows `%C3%A9`.

## Links

[[HttpService]] · [[HttpService GUID]] · [[HttpService Request]] · [[Engine Services]]
