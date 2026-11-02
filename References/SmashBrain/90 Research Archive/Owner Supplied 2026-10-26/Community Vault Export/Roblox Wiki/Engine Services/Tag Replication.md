> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Tag Replication

> [!success] Checked 2026-10-22
> [CollectionService](https://create.roblox.com/docs/reference/engine/classes/CollectionService).

Tags replicate from the server to the client as one set. They are saved with the place.

If a LocalScript puts a tag on an instance, and the server later adds or removes any tag on that same instance, the client's tags are replaced by the server's set. One server change wipes every local tag on that instance.

With StreamingEnabled, an instance that leaves the streamed area and comes back is resynced from the server. Local tag changes are removed again.

`GetTagged` only returns instances that are in the DataModel. A tagged instance whose parent is nil is left out. The array has no order.

`GetInstanceRemovedSignal` fires when the tag is removed, when the instance is reparented out of the DataModel, or when it is destroyed. That is the cleanup point for connections you made in the added handler. See [[Script Memory Leaks]].

## Links
CollectionService · StreamingEnabled · [[Script Memory Leaks]] · [[What Replicates to Clients]] · [[Engine Services]]
