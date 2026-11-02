> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Trail Lifetime

> [!warning] Checked 2026-10-22
> [Trail](https://create.roblox.com/docs/reference/engine/classes/Trail) for `Lifetime` and `MinLength`. `MaxLength` says `MinLength` is how long the trail must be before it is drawn. `MinLength` says a short move creates no new segment and moves the current segment's endpoints.

`Lifetime` is a float, in seconds. It is how long each trail segment lasts before it disappears. It defaults to 2. The page says it can be set anywhere between 0.01 and 20. It does not say what a value outside that range does. A script can read and write it, and it saves. Read and write security are both `None`.

`Color` and `Transparency` are sequences. They define values at keypoints in a segment's lifetime and interpolate as the segment ages. If `Lifetime` changes, existing segments immediately behave as if they always had the new lifetime. A segment that has already existed longer than the new lifetime is removed at once. With `Enabled` false, no new segments are drawn, and existing segments still disappear when they reach the end of their lifetime. The page publishes no segment cap.

`MinLength` is a float, in studs. If neither attachment has moved at least that far, no new segment is created, and the endpoints of the current segment move to the attachments' current positions. Changing it affects only segments drawn after the change. Segments already drawn keep their length. A script can read and write it, and it saves. Read and write security are both `None`. The page publishes no default and no clamp.

`MaxLength` says `MinLength` is the minimum length a trail must be before it is drawn. The `MinLength` text says a move shorter than that value creates no new segment and moves the current segment's endpoints. Both stay. `MaxLength` itself defaults to 0, which means there is no maximum length and segments expire by `Lifetime`.

## Links

[[Trails]] · [[Building and Physics]]
