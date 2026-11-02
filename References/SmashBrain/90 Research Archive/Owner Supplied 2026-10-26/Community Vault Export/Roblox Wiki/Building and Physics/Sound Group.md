> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Sound Group

> [!success] Checked 2026-10-22
> [SoundGroup.Volume](https://create.roblox.com/docs/reference/engine/classes/SoundGroup#Volume). The multiplier ranges from 0 to 10. The page does not publish a default.

`Volume` is the multiplier applied to each `Sound` that belongs to the group. It is a float from 0 to 10. A script can read and write it. Read and write security are both `None`. It loads and it saves. The page does not publish a default, and it does not publish a cap on how many sounds or groups you can have.

The class description says the group volume acts as a multiplier. A `Sound` at `0.5` in a group at `0.5` has an effective volume of `0.25`. That pair is the page's example. The group's volume does not replace the sound's own volume. [[Sound Playback Speed]]

A sound joins the group by setting `Sound.SoundGroup`. Parenting the sound under the group does not do that. A sound belongs to one group at a time. The page says groups can be nested, and it does not give the nested volume formula on this page.

The sample sets the group volume to `0.1`, then sets it to `0.5`. The comment on `0.5` calls that returning the volume. Those are example writes, not a stated default. The same sample sets `Looped`. Loop and `TimePosition` stay on [[Sound Loop]].

If the group has `SoundEffect` children, those effects apply to the sounds in the group.

## Links

[[Sound Playback Speed]] · [[Sound Loop]] · [[Building and Physics]]
