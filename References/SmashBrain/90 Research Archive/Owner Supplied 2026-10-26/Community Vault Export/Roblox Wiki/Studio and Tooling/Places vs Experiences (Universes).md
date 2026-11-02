> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Places vs Experiences (Universes)

An experience (called a "universe" in APIs) is the game players see; it contains one start place and any number of extra places. Each place is its own map file with its own place ID.

- **IDs**: `game.PlaceId` is the current place; `game.GameId` is the universe ID. Open Cloud mostly uses universe IDs.
- **Shared across places**: DataStores, MessagingService, game passes, developer products, badges, Game Settings.
- **Per place**: the map, scripts, max players, server size, [[Version History]].
- **Teleporting**: `TeleportService:TeleportAsync(placeId, players)` moves players between places in the same experience.
- **Gotchas**:
  - The start place URL is the one people share; other places can't be joined directly unless allowed.
  - Shared code must be copied into each place; use [[Packages and PackageLink]] or [[Rojo]] with one project per place.
  - Publishing one place doesn't update the others. See [[Publishing and Saving Places]].
- **Find IDs**: Creator Hub > experience > Places, or [[Asset Manager]] > Places.

## Links
[[Studio and Tooling]] | [[Roblox Wiki]] | [[Publishing and Saving Places]] | [[Asset Manager]] | [[Open Cloud APIs]] | DataStoreService | [[Creator Hub Dashboard]]
