---
title: "MessagingService publish for live ops"
tags: [tools, open-cloud, messaging, liveops, recipe, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# MessagingService publish for live ops

## Purpose
Send a message from outside the game to every live SMASH server: an announcement banner, an event start, or a "server restarting soon" warning, without publishing an update. This note covers both the Open Cloud call and the in-game subscriber it needs.

## Mechanism
- **Open Cloud:** `POST https://apis.roblox.com/cloud/v2/universes/{universeId}:publishMessage`
  - body `{"topic": "...", "message": "..."}`;
  - scope `universe-messaging-service:publish` (STABLE);
  - returns 200 with an empty body.
- **Topics exist only where servers subscribe.** Servers subscribe with `MessagingService:SubscribeAsync(topic, callback)`. Open Cloud can't define topics.
- **Limits are shared with the engine API:**
  - topic up to 80 characters;
  - message up to 1 KiB;
  - received per topic: (40 + 80 × servers) per minute;
  - for the whole game: (400 + 200 × servers) per minute;
  - subscriptions per server: 20 + 8 × players.
- **Only live game servers receive messages.** Studio test sessions don't count as live.

## Recipe
In-game subscriber (server, once per server, not per player):
```lua
local MessagingService = game:GetService("MessagingService")
local HttpService = game:GetService("HttpService")
local ok, err = pcall(function()
    MessagingService:SubscribeAsync("smash_liveops", function(msg)
        local okDecode, data = pcall(HttpService.JSONDecode, HttpService, msg.Data)
        if not okDecode or type(data) ~= "table" then return end
        if data.kind == "banner" and type(data.text) == "string" and #data.text <= 120 then
            workspace:SetAttribute("LiveOpsBanner", data.text) -- a client UI reads this attribute
        end
    end)
end)
if not ok then warn("[liveops] subscribe failed", err) end
```
The official guide's example subscribes once per player and disconnects on leave. For a whole-server banner, one subscription per server is enough and saves subscription budget.

Publisher (owner-run):
```powershell
curl.exe -X POST "https://apis.roblox.com/cloud/v2/universes/10766419677:publishMessage" `
  -H "x-api-key: $env:ROBLOX_OC_KEY" -H "Content-Type: application/json" `
  --data '{"topic":"smash_liveops","message":"{\"kind\":\"banner\",\"text\":\"Double XP weekend starts now\"}"}'
```

## Applying it to SMASH
- **Validate every field in the subscriber.** The message is untrusted input, even from your own tool.
- **Banner text** must follow the moderation rules (no links or hashtags). Display it with Roblox text filtering where required.
- **Pair it with Experiments and analytics** (track C note 46) when an event changes rewards, so the effect can be measured.
- **Adding the subscriber is a live-code change.** It needs an installer and owner approval. This note doesn't authorise it.

## Failure checklist
- No subscriber deployed, so messages vanish silently.
- Subscribing per player and exhausting the subscription budget in full servers.
- Messages over 1 KiB.
- Trusting message contents without validation.
- Testing in Studio and concluding the publish failed (Studio isn't a live server).
- Spamming publishes. The per-topic receive limit scales with server count.

## Sources
- [Messaging usage guide](https://create.roblox.com/docs/cloud/guides/usage-messaging): raw read in full 2026-10-25. Covers the use cases, the limits table, subscription setup, the v2 publish example and HttpService support.
- OpenAPI: v2 `:publishMessage` is STABLE, 5000 per minute per owner; legacy v1 topics is BETA.

## Evidence limits
Nothing was published or deployed. The subscriber snippet is untested.

## Next exercise
Design the client banner UI (Theme089/Inked Steel, no AI-look borders) in Figma first. Then plan the installer for the subscriber.

Related: [Track P index](INDEX.md) · [32 endpoints](32%20Open%20Cloud%20endpoint%20and%20scope%20table.md) · [Track L live ops](../../../07%20Game%20Design%20and%20Combat/Claude%20Research/Design%20Balance%20LiveOps/INDEX.md) · [C46 analytics](../Tools%20Plugins%20Integrations/46%20Roblox%20analytics%202026%20-%20custom%20events%20Experiments%20and%20custom%20dashboards.md)
