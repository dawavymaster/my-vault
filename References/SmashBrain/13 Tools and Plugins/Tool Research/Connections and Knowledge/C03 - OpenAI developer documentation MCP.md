---
title: "OpenAI developer documentation MCP"
date: 2026-10-24
tags: [research, tools, integrations, studio-training]
evidence: primary-docs-and-local-audit
---

# OpenAI developer documentation MCP

Related: [Connection studies](INDEX.md) · [Integration plan](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md) · [Current connection audit](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/Current%20connection%20audit.md)

**Type:** Official remote read-only MCP. **Readiness:** Documented; not configured in inspected local files. **Cost basis:** Documentation connection; separate from paid API inference. Observed 2026-10-24 Pacific / 2026-10-25 UTC; recheck changing vendor terms before adoption.

## Verified scope

OpenAI documents a public Streamable HTTP documentation server at `https://developers.openai.com/mcp`. It searches and reads developer documentation; it does not execute OpenAI API calls for the user. [Official Docs MCP guide](https://developers.openai.com/learn/docs-mcp)

## Practical role

This connection is useful when maintaining Codex tooling, an AI-assisted asset pipeline or an actual OpenAI API integration. It adds little to a session focused only on hand-authoring Roblox animation. Keep its activation tied to an OpenAI question so the agent does not confuse provider setup with the game's design requirements.

The existing official-docs skill and web tools already provide a working route. The proposed value of the server is a narrower, more direct retrieval interface, not access to secret capabilities or a stronger model. A successful setup should reduce unrelated navigation and return an official page that answers a concrete integration question.

## First connection exercise

After choosing to connect it in the relevant client, list the tools and ask one current documentation question with a known answer. Record the returned page URL, the client used and the connection date. Repeat with an unrelated Roblox-only question: the agent should use Roblox's own sources rather than forcing this server into the answer. That negative case is part of routing quality.

Do not copy the user's entire conversation, game scripts or API credentials into a documentation lookup. A useful query can describe the public API or configuration issue without disclosing private project content. If the connection fails, keep the failure visible and use official web documentation; never report a successful setup from the presence of a config entry alone.

## Adoption decision

Recommended as an optional low-complexity documentation connection when OpenAI integration work becomes frequent. No custom wrapper is needed unless measured workflow evidence identifies a missing operation. Do not install both a duplicate standalone server and a plugin that already supplies the same documentation surface without checking for redundant tools. Local Codex and Claude configurations are distinct; success in one client is not evidence for the other.

Related tools: [Codex MCP transport and plugin scope](C08%20-%20Codex%20MCP%20transport%20and%20plugin%20scope.md)
