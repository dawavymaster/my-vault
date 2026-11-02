> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Game Settings Security Options

The Security page of Game Settings (Home tab > Game Settings > Security) holds toggles that change what scripts are allowed to do, most importantly API services and HTTP requests.

- **Enable Studio Access to API Services**: lets Studio playtests use real DataStores, MemoryStores, etc. Without it, DataStore calls error in Studio. Studio uses live data, so test on a separate place or with a test key prefix.
- **Allow HTTP Requests**: required for [[HttpService]] `GetAsync`/`PostAsync`/`RequestAsync` to external sites. Off by default.
- **Allow Third Party Sales**: lets your game sell items made by others.
- **Allow Third Party Teleports**: lets players teleport to other creators' experiences.
- **LoadStringEnabled**: a property on ServerScriptService (not in this panel). Keep it off; it widens the attack surface.
- **Gotchas**:
  - Settings are per experience and only editors with permission can change them.
  - HTTP from the client is never allowed; only server scripts can call external URLs.
  - Turning on API access means a Studio bug can wipe real player data.
- See also [[Server Authority]] for why server-only access matters.

## Links
[[Studio and Tooling]] | [[Roblox Wiki]] | [[HttpService]] | DataStoreService | [[Publishing and Saving Places]] | [[Open Cloud APIs]] | [[Server Authority]]
