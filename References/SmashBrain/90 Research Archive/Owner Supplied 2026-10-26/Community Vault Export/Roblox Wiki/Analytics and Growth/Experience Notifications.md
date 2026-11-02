> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Experience Notifications

Experience notifications are Roblox-native messages that bring opted-in players back ("Your eggs finished hatching!"). Players must opt in; you send through Open Cloud.

- **Opt-in prompt** (client):

```lua
local ExperienceNotificationService = game:GetService("ExperienceNotificationService")
local ok, can = pcall(ExperienceNotificationService.CanPromptOptInAsync, ExperienceNotificationService)
if ok and can then ExperienceNotificationService:PromptOptIn() end
```

- **Sending:** create the string in Creator Hub under Engagement > Notifications, then send from the server with the Open Cloud user-notification package or the Open Cloud API. The body is at most 99 characters and `type` must be `"MOMENT"`. See [[Experience Notification Limits]].
- **Opt-in:** `CanPromptOptInAsync` then `PromptOptIn` on the client. The prompt is hidden for under-13 players, players who already opted in, and players who saw it in the last 30 days.
- **Throttle:** one personalized notification per user per experience per day, plus a shared daily cap. Delivery is not guaranteed.
- **Rules:** do not require notifications to play. A 17+ experience still has to follow the platform-wide community standards in the notification text.

## Links
[[Analytics and Growth]] | [[Experience Notification Limits]] | [[Retention Levers Checklist]] | [[Live Events and Updates]] | [[Retention Metrics]] | [[Daily Login Rewards]] | [[Roblox Wiki]]
