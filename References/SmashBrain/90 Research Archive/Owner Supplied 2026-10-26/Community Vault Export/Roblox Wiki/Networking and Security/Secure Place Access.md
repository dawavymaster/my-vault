> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Secure Place Access

> [!success] Checked 2026-10-22
> [Access control and confidentiality](https://create.roblox.com/docs/scripting/security/access-control).

A client that can join one place in a universe can teleport to any other place in it. Turning off Direct Access only hides the Join button on the website. It does not block the teleport.

Kicking them after they arrive does not hide the place. Replication starts when they join, before the kick script runs. Anything that replicated can be pulled out, including a disabled LocalScript, a client RunContext script, and a ModuleScript that never ran.

The dashboard setting that blocks this is Access Control for Places set to **Secure within universe only**. Non-start places then accept only server-started teleports. The player never joins, so nothing replicates. Use it for gated areas and for test places that live in the same universe. The configuration steps are on the teleport-between-places page.

If you cannot use that setting:

- Put unreleased places in a private universe. That is the only method the page calls reliable for content that must stay secret.
- Do not ship an event's assets into production early and hide them with a script.
- Streaming limits how much of a place a new player receives. See StreamingEnabled.
- Check group role, badge, and progression on the server. If the check errors, deny the join. Do not fail open.
- [[Players BanAsync]] stops the same account from retrying.

Avoid obvious names on remotes, scripts, and models. A predictable tree is easier to script against.

A ModuleScript that branches on `IsServer` and holds a password still replicates the server branch. Keep that code in ServerScriptService or ServerStorage.

## Links
TeleportService · [[Places vs Experiences (Universes)]] · [[What Replicates to Clients]] · StreamingEnabled · [[Players BanAsync]] · [[Secrets in ServerStorage]] · [[Networking and Security]]
