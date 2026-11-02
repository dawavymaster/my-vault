> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Config Limits

> [!success] Released
> Checked 2026-10-22. [Experience configs](https://create.roblox.com/docs/production/configs).

| Limit | Value |
|---|---|
| Active configs | 1,000 |
| String value | 100,000 characters |
| JSON value | 100,000 characters |
| Number | the Luau float range; exact integers only to 2^53 |
| Conditions per experience | 100 |
| Conditions per key | 20 |

- History on the Configs page stores who changed what, the publish message, and the before and after values. Search matches keys only, not descriptions.
- Restore stages the old value and drops any other staged edits. You still have to publish.
- Group related knobs into one JSON key when you would otherwise burn hundreds of keys. One `tuning` object is easier to reason about than 40 loose numbers, and the script editor understands nested JSON.
- Config is not a DataStore. It is not per-player save data. Player progress stays in DataStoreService.
- Config is not a secret. Treat every value as readable by anyone who can open the client.

## Links
[[ConfigService]] · [[Config Snapshots]] · [[Conditional Configs]] · [[Luau Numbers and Integer Precision]] · [[Current Engine]]
