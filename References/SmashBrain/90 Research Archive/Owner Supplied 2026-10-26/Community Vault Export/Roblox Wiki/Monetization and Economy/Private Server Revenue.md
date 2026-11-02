> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Private Server Revenue

> [!success] Checked 2026-10-22
> [Private servers](https://create.roblox.com/docs/production/monetization/private-servers). [DataModel](https://create.roblox.com/docs/reference/engine/classes/DataModel).

A private server is a subscription. The owner decides who can play with them. It can be free, or a monthly Robux price. The private-servers page does not publish a minimum or a maximum. Do not invent one.

- The experience must already be public.
- It cannot be on at the same time as [[Paid Access in Robux]] or [[Paid Access in Local Currency]].
- Players under 13 may be unable to join, depending on their privacy and parental controls.
- Requires Robux on is the monthly price. Off makes private servers free.
- Changing the price cancels every active subscription. Those players get a private message in their inbox.

What the subscriber receives is that server and the choice of who plays in it. A paid server is the monthly Robux subscription. A Roblox Plus subscriber can create a paid one at no cost. This page says you still earn up to 100 Robux per subscriber each month from their time. The 60-minute and top-five rules are on [[Roblox Plus Private Servers]]. This page does not publish the revenue share for a normal, non-Plus sale. Do not copy the Plus 70% onto that sale.

A purchased private server is not every non-empty `PrivateServerId`. From the DataModel page:

- An empty `PrivateServerId` is a normal server.
- A purchased private server has a non-empty id, and `PrivateServerOwnerId` is the owner's user id.
- A reserved server also has a non-empty id, and its owner id is 0. See [[Reserved Servers]].

## Links
[[Paid Access in Robux]] · [[Paid Access in Local Currency]] · [[Roblox Plus Private Servers]] · [[Reserved Servers]] · [[Monetization and Economy]]
