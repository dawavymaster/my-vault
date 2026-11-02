> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Right to Be Forgotten

When a user asks Roblox to delete their data (a GDPR "right to erasure" request), Roblox tells affected creators, and you must delete that user's data from your experience storage.

- **How you hear about it:** a Creator Hub notification / message listing the user ID and affected experience(s).
- **Deadline:** act quickly, about within 30 days of the notice.
- **What to delete:** data store keys for that user ID, ordered data store entries, any copies in your own external databases.
- **Tooling:** delete via `DataStore:RemoveAsync`, or Open Cloud data store APIs. See [[RTBF Data Store Cleanup]].
- **Help yourself:** pass user IDs in the `userIds` argument of `SetAsync`/`UpdateAsync` so data is tagged to a user.
- **Gotcha:** leaderboards and backup keys are often forgotten.

## Links
[[Policy and Safety]] · [[RTBF Data Store Cleanup]] · [[GDPR Basics for Roblox Devs]] · [[Player Privacy and PII]] · DataStoreService · [[Roblox Wiki]]
