> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# DateTime

> [!success] Checked 2026-10-22
> [DateTime](https://create.roblox.com/docs/reference/engine/datatypes/DateTime).

A `DateTime` is a Unix timestamp. It does not store a timezone. Two values are equal only when `UnixTimestampMillis` matches. `now()` reads the device clock. A user can set that clock, so it is not a shared reward timer. For a client and server countdown, use [[GetServerTimeNow]]. For a benchmark, use `os.clock()`.

`fromUnixTimestamp` is whole seconds. Sub-second values need `fromUnixTimestampMillis`. Both ranges are about years 1400 through 9999. `fromIsoDate` returns nil when the string does not parse. An example that does parse is `2020-01-02T10:30:45Z`.

`fromUniversalTime` and `fromLocalTime` default the year to 1970 and the other fields to their lowest normal value. An impossible date, such as January 32, errors. A time unit outside its range rolls into the next unit. A non-integer is rounded down, so 2.5 hours is 2 hours.

`ToUniversalTime` and `ToLocalTime` return `Year`, `Month`, `Day`, `Hour`, `Minute`, `Second`, and `Millisecond`. Hour is 0–23. The `os.date` table describes hour as 1–24. Do not mix the tables. Format with `FormatUniversalTime` or `FormatLocalTime` and a locale such as `en-us`. Composite tokens such as `LL` follow that locale. See [[Luau os and Time Functions]].

## Links
[[Luau os and Time Functions]] · [[GetServerTimeNow]] · [[Luau Language]]
