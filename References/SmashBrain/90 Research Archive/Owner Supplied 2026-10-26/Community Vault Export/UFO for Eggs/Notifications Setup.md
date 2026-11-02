> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# UFO for Eggs: Notifications setup (owner steps)

Game: UFO for Eggs (place 119930753740257, universe 10771133692). Code: `UfoNotifyServer.luau`, `UfoNotify.luau`, `C.NOTIFY` in `UfoConfig.luau`.
Claude does not create keys, accounts or notification strings. These steps are yours. Never paste the API key into chat or a file.

## What the players get
- **Opt-in prompt:** after the first hatch, Roblox's own "get notifications" prompt shows once (in the Lobby, never during a run). The prompt text is Roblox's, not ours.
- **"Your free spin is ready"** when the daily wheel spin comes back, if the player is offline.
- **"Your eggs finished hatching"** when a growing egg finishes while the player is offline.

## Limits (read before you test)
- Open Cloud has no delay field. A notification is sent only while a server is running at the due time, to a player who is still offline. If the last server shuts down before that, it is lost.
- At most **1 notification per player per day in total** (both types together), matching Roblox's limit of one per user per day per experience. If both are due the same day, the hatched-eggs one goes first and the free spin waits until the next day (if the player is still offline then).
- Studio never sends: Studio has HttpEnabled off and no GameId. The code warns once and skips.
- Roblox may refuse delivery: the game needs 100+ visits since launch, the player must be 13+ and opted in, and the text must pass moderation.

## Step 1: create the 2 notification strings (Creator Hub)
1. Creator Dashboard, click the UFO for Eggs thumbnail.
2. Left column, under **Engagement**, click **Notifications**.
3. Click **Create a Notification String**. Create these two, with the text exactly as written:

| Identifier (you see it, players don't) | Notification string (exact text) |
|---|---|
| UFO free spin | `Your free spin is ready` |
| UFO eggs hatched | `Your eggs finished hatching` |

4. In each row's **Actions** column, click **⋯** then **Copy Asset ID**. Keep both numbers.

## Step 2: create the API key (minimum scope)
Source: https://create.roblox.com/docs/en-us/cloud/auth/api-keys.md (VERIFIED)
1. Creator Dashboard, go to the **API Keys** page. Click **Create API Key**.
2. Name it, e.g. `UFO_NOTIFY_KEY`.
3. Under **Access Permissions**, choose **Select API System**, pick the system for user notifications, then in **Select Operations** pick ONLY the scope **`user.user-notification:write`** (VERIFIED: https://create.roblox.com/docs/cloud/reference/features/notifications.md). The exact menu label of the API system is UNVERIFIED; the operation name is what matters.
4. Turn on **Restrict by Experience** and select UFO for Eggs (universe 10771133692). Optional: set an expiry.
5. Click **Save & Generate key**, copy the key once. Do not paste it in chat.

## Step 3: add the key as an experience secret
Source for the in-game side: https://create.roblox.com/docs/en-us/cloud/guides/secrets-store.md (VERIFIED that experience secrets exist and are read in game; the Creator Hub menu path is UNVERIFIED).
1. In Creator Hub, open the UFO for Eggs experience and find its **Secrets** settings (look for "Secrets" in the experience settings; the page name is not confirmed).
2. Add a secret named exactly `UfoNotifyKey`. Value = the API key from Step 2.
3. The code reads it only with `HttpService:GetSecret("UfoNotifyKey")` inside a pcall. Never print it.

## Step 4: paste the two ids
Open `C:\Users\<user>\Notes\Roblox\.tools\UFOForEggs\UfoConfig.luau`, find `C.NOTIFY`, and set:

```lua
MSG = {FreeSpin = <id from "UFO free spin">, Hatched = <id from "UFO eggs hatched">},
```

Use the plain numbers. Tell Claude when done; Claude runs the checks and installs it into Studio. Publishing is still your call.

## How to tell it works (after publish, by you)
- Missing key or ids: the server log shows one `[Game] Notify:` warning and nothing is sent. That is expected until steps 1-4 are done.
- A send that fails shows `[Game] Notify <type> not sent (<status code>)`. Send the code to Claude.
- Test: play, hatch once, leave with a growing egg, wait for the time, check your phone or the notification bell.

## Verification (source URLs)
- VERIFIED: endpoint `POST https://apis.roblox.com/cloud/v2/users/{user_id}/notifications`, header `x-api-key`, body `source.universe` ("universes/<id>"), `payload.type` ("MOMENT"), `payload.messageId`. Source: https://create.roblox.com/docs/cloud/reference/features/notifications.md and https://create.roblox.com/docs/en-us/cloud/guides/experience-notifications.md
- VERIFIED: scope `user.user-notification:write`. Source: https://create.roblox.com/docs/cloud/reference/features/notifications.md
- VERIFIED: limit "one notification per day from a given experience" per user. Source: https://create.roblox.com/docs/en-us/cloud/guides/experience-notifications.md
- VERIFIED: notification string creation (Engagement > Notifications > Create a Notification String, Copy Asset ID, 99 char limit). Source: https://create.roblox.com/docs/en-us/production/promotion/experience-notifications.md
- VERIFIED: opt-in prompt is `CanPromptOptInAsync` then `PromptOptIn`, wrapped in pcall, 13+ only, not repeated within 30 days. Source: https://create.roblox.com/docs/en-us/production/promotion/experience-notifications.md (the client-side use is from the class page, https://create.roblox.com/docs/reference/engine/classes/ExperienceNotificationService)
- UNVERIFIED: the Creator Hub menu path for experience Secrets, and the exact label of the API system dropdown.
- UNVERIFIED: the code has not been run against the live API (Studio has HttpEnabled off; a live test needs a published place).
