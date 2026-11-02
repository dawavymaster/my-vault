> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# GDPR Basics for Roblox Devs

GDPR is the EU data protection law. For most Roblox devs it boils down to: store as little as possible, tie it to user IDs, and delete on request.

- **Data minimisation:** keep only game progress and stats keyed by user ID.
- **Erasure:** handle [[Right to Be Forgotten]] notices promptly.
- **External storage:** if you mirror data to your own server or analytics tool, you must be able to delete it there too.
- **No tracking outside Roblox:** don't fingerprint devices or send IPs anywhere.
- **Gotcha:** "anonymous" logs with usernames are still personal data.

## Links
[[Policy and Safety]] · [[Right to Be Forgotten]] · [[RTBF Data Store Cleanup]] · [[Player Privacy and PII]] · [[COPPA and Child Privacy]] · DataStoreService · [[Roblox Wiki]]
