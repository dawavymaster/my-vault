> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Open Cloud DataStore and Messaging APIs

These Open Cloud endpoints let outside tools read and edit player data and broadcast messages to live game servers.

- **DataStores (v2)**: `GET/PATCH/DELETE https://apis.roblox.com/cloud/v2/universes/{universeId}/data-stores/{dataStore}/entries/{entryId}`. List entries, read, update, delete, and list revisions. Older v1 paths (`/datastores/v1/universes/{id}/standard-datastores/datastore/entries/entry?datastoreName=..&entryKey=..`) still exist.
- **Ordered DataStores** and **MemoryStores** (sorted maps, queues) also have Open Cloud endpoints.
- **Messaging**: publish to a MessagingService topic that live servers subscribe to:

```
POST https://apis.roblox.com/messaging-service/v1/universes/{universeId}/topics/{topic}
x-api-key: <key>
{"message": "Double coins starts now!"}
```
  Newer v2 form: `POST /cloud/v2/universes/{universeId}:publishMessage` with `topic` and `message`.
- **Uses**: support tools to fix a player's save, GDPR data deletion ([[Right to Be Forgotten]]), Discord bot announcements, timed [[Live Events and Updates]].
- **Gotchas**:
  - Writing a key a live server is also writing can be overwritten by that server's next save. Use session locking or kick the player first.
  - Messages are 1 KiB and best-effort. Open Cloud spends the same send and receive budget as in-game `PublishAsync`. See [[MessagingService Limits]].
  - Scope keys tightly ([[Open Cloud API Keys]]).

## Links
[[Studio and Tooling]] | [[Roblox Wiki]] | [[Open Cloud APIs]] | DataStoreService | MessagingService | [[MemoryStoreService]] | [[Right to Be Forgotten]]
