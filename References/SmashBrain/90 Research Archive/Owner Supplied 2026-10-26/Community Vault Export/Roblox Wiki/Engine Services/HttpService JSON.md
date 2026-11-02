> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# HttpService JSON

> [!success] Checked 2026-10-22
> [HttpService:JSONEncode](https://create.roblox.com/docs/reference/engine/classes/HttpService#JSONEncode) and [HttpService:JSONDecode](https://create.roblox.com/docs/reference/engine/classes/HttpService#JSONDecode).

Both methods run whether or not HTTP requests are enabled. Security is None. Thread safety is Safe. The page publishes no depth limit and no byte cap for the JSON string.

`JSONEncode` turns a Luau table into a JSON object or array.

- Keys must be strings or numbers. If a table has both, an array takes priority and the string keys are ignored.
- An empty table `{}` becomes an empty JSON array, `[]`.
- Avoid `nil` at any index, whether the table is a dictionary or a numeric array. The page does not say a hole turns that array into an object.
- A cyclic table reference errors.
- `inf` and `nan` are written even though they are not valid JSON. The page says that can cause problems if something else reads the string.
- A buffer is accepted up to 50 MiB. It is encoded as base64, and often compressed, then placed in a JSON object.

`JSONDecode` turns a JSON object or array into a Luau table.

- Keys are strings or numbers, not both. If a JSON object contains both, the string keys are ignored.
- An empty JSON object becomes an empty Luau table.
- A string that is not a valid JSON object throws.

> [!warning] Two sentences disagree
> The decode intro says the input is a JSON object or array. The error sentence says the string must be a valid JSON object. Encode turns an empty Luau table into `[]`. Decode turns an empty JSON object into `{}`. The page does not say what decoding `[]` returns.

## Links

[[HttpService]] · [[HttpService Limits]] · [[Engine Services]]
