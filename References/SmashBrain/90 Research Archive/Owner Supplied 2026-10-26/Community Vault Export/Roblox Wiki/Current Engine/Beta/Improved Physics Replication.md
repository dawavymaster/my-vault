> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Improved Physics Replication

> [!warning] Opt-in, with a rollout date that has passed
> [Weekly recap, June 8–12 2026](https://devforum.roblox.com/t/weekly-recap-june-8-june-12-2026/4680190).

The recap says an improved physics replication system was ready for early testing. It aims for eventual consistency so a dropped packet does not lose a physics update forever. The opt-in was `Workspace.ImprovedPhysicsReplication`, and the global rollout was announced for 2026-06-15.

Today is 2026-10-22, which is after that date. This note does not claim the property is gone or that the new system is now unconditional. Open Workspace in Studio and see whether the property is still there and what experiences that were published before June do.

This is not [[Server Authority Model]]. Server authority is prediction and rollback for inputs. This announcement is about physics property replication surviving packet loss. You can need both in a driving game, and they are different switches.

## Links
[[Server Authority Model]] · [[Network Ownership of Parts]] · [[Physics Exploits]] · [[Replication Lag]] · [[Current Engine]]
