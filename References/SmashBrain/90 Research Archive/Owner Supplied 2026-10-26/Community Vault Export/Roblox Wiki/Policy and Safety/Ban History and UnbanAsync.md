> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Ban History and UnbanAsync

The ban API comes with tools to lift bans and look up past ones, so you can run an appeal process.

- **Unban:** `Players:UnbanAsync({ UserIds = {id}, ApplyToUniverse = true })`.
- **History:** `Players:GetBanHistoryAsync(userId)` returns a `BanHistoryPages` object with each ban's duration, reasons and start time.
- **Open Cloud:** the User Restrictions API lets you ban/unban from outside the game (e.g. a Discord bot).
- **Creator Hub:** bans can also be managed in the experience's moderation page.
- **Gotcha:** bans with `ApplyToUniverse = false` only cover one place; unban with the same scope.

```lua
local pages = Players:GetBanHistoryAsync(userId)
for _, entry in pages:GetCurrentPage() do
	print(entry.Ban, entry.DisplayReason, entry.Duration)
end
```

## Links
[[Policy and Safety]] · [[Players BanAsync]] · [[Moderation Appeals]] · [[User Restriction Systems]] · [[Players Service]] · [[Roblox Wiki]]
