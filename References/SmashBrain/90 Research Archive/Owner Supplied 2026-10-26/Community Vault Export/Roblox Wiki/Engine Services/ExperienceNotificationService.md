> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# ExperienceNotificationService

> [!warning] Checked 2026-10-22
> [ExperienceNotificationService](https://create.roblox.com/docs/reference/engine/classes/ExperienceNotificationService). Sending is documented on the [experience notifications](https://create.roblox.com/docs/production/promotion/experience-notifications) guide, not on this class.

This service prompts the local player to opt in. The class page publishes no method that sends a notification.

- `CanPromptOptInAsync` yields and returns a boolean. True means the local player can be prompted. It always uses `Players.LocalPlayer`. Call it from a `LocalScript`, or from a `Script` whose `RunContext` is Client. It is a network call that can fail, so wrap it in `pcall`. The page does not name the error.
- Call that check before `PromptOptIn`. The class page says the result depends on age and on whether notifications are already enabled. The rest of those rules stay on [[Experience Notification Limits]].
- `PromptOptIn` returns nothing. It is the same client-only call, and it opens the modal.
- `OptInPromptClosed` fires when that player closes the prompt. It passes no arguments, and it does not say whether they accepted.

The guide sends from a server script with `createUserNotification(userId, userNotification)` on the Open Cloud `UserNotification` module. That is not a method of this service. The result table has `statusCode`, an `error` table with `code` and `message`, and a `response` table with `id` and `path`. A status other than 200 is the failure the guide prints. See [[Experience Notification Limits]].

The `PromptOptIn` sample wraps the call in `pcall` and reads an error message. The method text does not say the call can fail.

## Links

[[Experience Notification Limits]] · [[Experience Notifications]]
