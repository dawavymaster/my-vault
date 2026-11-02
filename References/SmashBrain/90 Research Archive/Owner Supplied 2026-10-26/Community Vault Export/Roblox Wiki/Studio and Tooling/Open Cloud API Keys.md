> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Open Cloud API Keys

API keys authenticate scripts and services that call [[Open Cloud APIs]]. You create them in Creator Hub and scope them to exact experiences and permissions.

- **Create**: Creator Hub > Open Cloud > API Keys (create.roblox.com/dashboard/credentials). Choose owner: your user or a group (group keys need group permission).
- **Scopes**: add an API system (e.g. "universe-places", "universe-datastores", "universe-messaging-service"), pick the experience, then operations (read, write, publish...).
- **Security**:
  - Accepted IP addresses: restrict to your CI/server IPs, or `0.0.0.0/0` for any (riskier).
  - Expiration date: set one for keys used by people.
- **Use**:

```
curl -H "x-api-key: $ROBLOX_API_KEY" https://apis.roblox.com/...
```
- **Gotchas**:
  - The secret is shown once on creation; store it in a password manager or CI secret.
  - Keys auto-disable if unused for a long time or if the owner loses permission.
  - Never put keys in game scripts, [[Git Workflow for Roblox|Git]], or Discord bots' public code.
  - One key per tool so you can revoke without breaking everything.

## Links
[[Studio and Tooling]] | [[Roblox Wiki]] | [[Open Cloud APIs]] | [[Open Cloud Place Publishing]] | [[Open Cloud DataStore and Messaging APIs]] | [[CI for Roblox Projects]] | [[Creator Hub Dashboard]]
