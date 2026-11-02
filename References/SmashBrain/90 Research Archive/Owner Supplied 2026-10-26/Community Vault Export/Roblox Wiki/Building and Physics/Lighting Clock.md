> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Lighting Clock

> [!success] Checked 2026-10-22
> Source: [Lighting](https://create.roblox.com/docs/reference/engine/classes/Lighting). The page publishes no numeric range for `ClockTime`, `TimeOfDay`, or `GeographicLatitude`.

`ClockTime` and `TimeOfDay` are the same lighting time in two forms. Neither one follows the real clock, and neither one advances during play unless a script changes it.

- `ClockTime` is a number of hours. It does not save (`can_save` false) and it does load. `TimeOfDay` is a 24-hour string, such as `"11:00"` or `"21:30"`, and it does save. Writing either property writes the other.
- `SetMinutesAfterMidnight` writes both. It accepts a value past 24 hours and treats that as a time on the next day. `GetMinutesAfterMidnight` returns minutes after midnight in the current day, nearly `ClockTime` times 60, so it does not always echo the value that was set. The lowercase `getMinutesAfterMidnight` and `setMinutesAfterMidnight` are deprecated.
- `GeographicLatitude` is degrees. It saves. It changes where the sun and moon sit at every `TimeOfDay`. The sun calculation also includes the earth's tilt. The page does not say that latitude alone drives the sun, and it does not say that time alone does.
- `GetSunDirection` returns the sun's direction from `(0, 0, 0)`. After the sun has set, that vector still points at the sun below the horizon. `GetMoonDirection` does the same for the moon.

## Links
[[Global Lighting]] · [[Lighting Technologies]] · [[Sky Object and Skyboxes]] · [[Atmosphere Object]] · [[Light Objects PointLight SpotLight SurfaceLight]] · [[Lighting Service]] · [[Building and Physics]] · [[Roblox Wiki]]
