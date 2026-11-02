> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Player Account

> [!success] Checked 2026-10-22
> [Player](https://create.roblox.com/docs/reference/engine/classes/Player). `AccountAge`, `FollowUserId`, `HasVerifiedBadge`, and `MembershipType`. The enum is [MembershipType](https://create.roblox.com/docs/reference/engine/enums/MembershipType).

None of these four properties is marked deprecated. `HasRobloxSubscription` is a different check from `MembershipType.Premium`.

- `AccountAge` is how many days ago the account was registered. The page publishes no age threshold. `SetAccountAge` is the setter, and that method is `PluginSecurity`. The property text says scripts cannot access it. The property does not load or save.
- `FollowUserId` is the `UserId` of the player this player followed into the experience, or `0` when they did not follow anyone. `Players:GetNameFromUserIdAsync()` can turn that id into a name. The property can save and it cannot load.
- `HasVerifiedBadge` is whether that player has a Verified badge. The sentence does not say what the badge requires. The property does not load or save.
- `MembershipType` holds a `MembershipType` value. The enum defaults to `None` and says the server sets it when the player joins. `None` is no active paid membership. `BuildersClub`, `TurboBuildersClub`, and `OutrageousBuildersClub` are legacy tiers that are no longer sold and stay for compatibility. `Premium` is the enum item the page still describes as an active Premium membership. The property text says it can only be read. It does not load or save.

`HasRobloxSubscription` is the boolean for an active Roblox subscription. The property text says to use that boolean instead of `MembershipType` when checking for the subscription. The enum still says every active paid membership is `MembershipType.Premium`. Those stay separate. See [[Roblox Plus]].

Left flagged:

- The `AccountAge` dump says ReadWrite, and its write security is None. The same page says scripts cannot call `SetAccountAge`, and that method is `PluginSecurity`.
- The `MembershipType` dump says ReadWrite, and its write security is None. The property text says it cannot be set.
- The `HasVerifiedBadge` dump says ReadWrite, and its write security is None. The sentence only says the property indicates the badge.

## Links

[[Players Service]] · [[Roblox Plus]] · [[Premium Payouts]] · [[Engine Services]]
