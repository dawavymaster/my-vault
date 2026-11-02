> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# MessagingService

> [!success] Checked 2026-10-22
> [MessagingService](https://create.roblox.com/docs/reference/engine/classes/MessagingService). The old "150 + 60 × players" publish budget in this note was wrong.

Servers in one experience send each other messages on a topic. Server only. Delivery is best effort, not ordered, and usually arrives in 1–2 seconds. A lost message must not matter. Currency and trades belong in DataStoreService or [[MemoryStoreService]].

- `PublishAsync(topic, message)` sends. `SubscribeAsync(topic, callback)` listens and returns a connection.
- The callback receives a table with `Data` and `Sent`.
- A topic is 1 to 80 characters.
- The message limit is 1 KiB. The Open Cloud usage guide calls that 1,024 characters.
- Open Cloud publishes into the same topics and spends the same budget. See [[MessagingService Limits]].
- Filter player text before you publish it. See [[Text Filtering]].
- Studio can publish to itself. A real cross-server test needs live servers.

```lua
local MS = game:GetService("MessagingService")
MS:SubscribeAsync("Announce", function(msg) print(msg.Data) end)
MS:PublishAsync("Announce", "Double coins for 10 minutes!")
```

## Links
[[MessagingService Limits]] · [[Open Cloud DataStore and Messaging APIs]] · [[MemoryStoreService]] · [[Text Filtering]] · [[Live Events and Updates]] · [[Engine Services]]
