> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Experience Notification Limits

> [!success] Checked 2026-10-22
> [Experience notifications](https://create.roblox.com/docs/production/promotion/experience-notifications).

Personalized notifications go only to opted-in players age 13 or older. Players under 13 can still be counted as opted in for experience-update notices. They do not get these personalized messages.

Each user can receive one notification per day from one experience. There is also an aggregate daily cap across experiences. Hitting either cap, or the spam system, means the send does not arrive. Delivery is not guaranteed even when the call succeeds.

The experience needs at least 100 visits since launch, must not be under moderation, and you need permission to manage it.

The notification string is at most 99 characters. The title is the experience name. `{experienceName}` can appear in the body. `type` is only `"MOMENT"`. Launch data on the join button is at most 200 bytes and is read with `Player:GetJoinData()`.

The opt-in prompt does not show if the player is under 13, already opted in, or already saw the prompt for this experience in the last 30 days. The prompt text is not customizable. Do not require the opt-in to play.

A `{userId-friend}` mention is dropped unless the two users are friends and the mentioned user allows friends to be updated about their activity.

Analytics rows need at least 100 impressions. A `category` field replaces the string's name in that table.

## Links
[[Experience Notifications]] · [[Age Groups and Parental Controls]] · [[Analytics and Growth]]
