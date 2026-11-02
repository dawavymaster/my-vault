> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Streaming Assemblies

> [!success] Checked 2026-10-22
> [Instance streaming](https://create.roblox.com/docs/workspace/streaming).

An unanchored assembly streams in as one unit, including its constraints and attachments. An anchored assembly does not. Only the parts inside the streaming radius come in, with the constraints and attachments on those parts.

An assembly does not stream out until every one of its parts is eligible to stream out.

A moving assembly with a huge part count streams all of those instances at once and can spike network and CPU. Split it.

Client physics, including prediction under server authority, runs only in streamed areas. That includes locally created instances and Persistent instances. A mechanism that must keep simulating while the character is far away needs its own replication focus. See [[Multiple Replication Foci]].

## Links
StreamingEnabled · [[Physics Assemblies]] · [[Multiple Replication Foci]] · [[Networking and Security]]
