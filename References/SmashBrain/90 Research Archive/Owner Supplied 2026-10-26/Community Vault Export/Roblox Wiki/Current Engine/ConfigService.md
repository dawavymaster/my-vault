> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# ConfigService

> [!success] Released
> Checked 2026-10-22. [Experience configs](https://create.roblox.com/docs/production/configs).

`ConfigService` reads live key-value config for the experience. Change a boss's health, a price, or a feature flag on Creator Hub or in Studio, and running servers can pick it up without a publish.

- Server scripts only. A client call errors.
- `GetConfigAsync()` is the global snapshot. It does not apply per-player targeting.
- `GetConfigForPlayerAsync(player)` is the per-player snapshot. Required for [[Conditional Configs]] and experiments.
- `GetValue(key)` returns the value, or nil if the key does not exist.
- Types: string, number, boolean, JSON.
- Up to 1,000 active configs.
- Create them on the Creator Hub Configs page or in Studio via File > Open Configs.
- New configs start staged. Staged values show up in Studio play for the team, not for live players. Publish now (about 15 seconds to 1 minute) or publish over 15 minutes. Clients can lag a few minutes more.
- Studio can Publish As onto another experience. That overwrites the target's configs. Use it to copy a staging place onto live, and do not point it at the wrong universe.
- Script Editor autocomplete offers your key names. Under `--!strict`, the type checker can see the config's type, including nested JSON.

Odds and receipt rewards should stay in code or in a config the server reads, and the odds panel must read that same value. See [[Config Snapshots]] for refresh rules.

## Links
[[Config Snapshots]] · [[Conditional Configs]] · [[Config Limits]] · [[Experience Experiments AB Testing]] · [[Current Engine]]
