> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# HttpService GUID

> [!success] Checked 2026-10-22
> [HttpService:GenerateGUID](https://create.roblox.com/docs/reference/engine/classes/HttpService#GenerateGUID).

`GenerateGUID` returns a string. The method line does not say it yields. Security is `None`. Thread safety is `Safe`. It works whether or not HTTP requests are enabled.

The string is a version 4 UUID, variant 1. The page calls that version random. Sixteen octets are written as 32 hexadecimal digits in five hyphenated groups, `8-4-4-4-12`, 36 characters. The page's example of that form is `123e4567-e89b-12d3-a456-426655440000`. The class description calls these random 128-bit labels that can be treated as probabilistically unique. The method says there are over 5.3×10^36 version 4 UUIDs, and that the chance of a duplicate within 103 trillion of them is one in a billion. It does not call that a guarantee. This version does not encode a timestamp or a MAC address, and the page says it does not sort by time the way UUIDv7 or ULID does.

`wrapInCurlyBraces` is optional and defaults to `true`. `true` wraps the 36-character string in curly braces, for example `{94b717b2-d54f-4340-a504-bd809ef5bf5c}`. `false` leaves the braces off, for example `db454790-7563-44ed-ab4b-397ff5df737b`. The sample passes `true` and prints `{4c50eba2-d2ed-4d79-bec1-02a967f49c58}`. That print is an example.

Request and GET behavior stays on [[HttpService Request]].

## Links

[[HttpService]] · [[HttpService Request]] · [[Engine Services]]
