---
title: Engagement — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: production/analytics/engagement.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/production/analytics/engagement.md
license: CC-BY-4.0 prose; MIT code samples
---

# Engagement

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/production/analytics/engagement.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

**Engagement** measures how engaging your game is for users.

## View engagement metrics

To view your game's engagement analytics:

1. Navigate to your [Creations](https://create.roblox.com/dashboard/creations) page on **Creator Dashboard** and select your game.
1. In the **Analytics** menu on the left, select **Engagement**.

You can view analytics for individual or group-owned games. To view the latter, you need to have [group permissions for analytics](analytics-dashboard.md).

## Improve average session time

Average session time is the total time users spend in your game divided by the number of sessions. It's a key metric that's closely tied to retention. To ensure that users are having meaningful sessions, you need to focus on the efficiency and effectiveness of engaging your users.

### Get users into the fun immediately

Usually, the friction of joining and leaving a game is very low on Roblox, so first impressions are extremely important, and you want to get users into the fun part of your game as fast as possible with the following strategies:

1. **Ensure users have fun within the first five minutes of joining your game**: Think about what makes your game fun and what makes it stand out from other games. You should be able to communicate these to your users within the first five minutes of joining your game.

2. **Get users into the action as soon as possible and avoid long tutorials**: If you lock all the fun of your game behind a lengthy tutorial, users might get bored and move on to something else. Make learning contextual and action based, such as short, unobtrusive pop-up instructions when a user encounters a new feature and tooltips about the purpose of items in the shop. Also consider giving users some starter items and currency to help them enjoy the core loop as soon as possible.

3. **Remove unnecessary barriers to social interaction**: Many successful games on Roblox highlight socializing with friends and other users a core part of their design. Try to design your game to support group play and social interaction where possible.





### Give users a reason to keep coming back

Regardless of what type of games you are designing, you want to design for repeat visits. You can adopt the following strategies to motivate your users to continually use your game:

1. **Give users clear goals to work towards**: Think about what aspirational goals that your users might work for, such as completing a pet collection, getting the highest rank, and getting a rare item. Make sure users have clear short, mid, and long-term goals to work towards.
2. **Add a progression system to make content last**: Progression systems give users a clear path toward their goals and can make content last longer, so you have time to make more content before users unlock them.
3. **Balance the progression system to not gate off the fun**: If you add progression, make sure there is still enough content available upfront to ensure new users can still have fun in their first session.

### Monitor your game's performance

Performance is how well your game runs on different devices and platforms. To improve your game's performance:

1. **Test on various devices and platforms** to identify and fix performance issues.
2. **Limit excessive textures, meshes, and other variables** that might slow down your game.
3. **Set up a user community** that can help identify bugs and crashes.

You can grow your game faster if it's more engaging to both new and existing users. For more information on retaining your users for engagement, see [Retention](retention.md).

## Improve new user first session retention

The New User First Session Retention chart shows how many new users are still playing X minutes after joining your game for the first time. It compares the current period with the previous period. You can use it to generate insights and catch issues with your game's onboarding.

For instance, if your chart shows that the percentage of new users still playing after 5 minutes decreased significantly week-on-week, you could explore the following potential causes:

1. **Look into new user onboarding friction** from any recent updates. Did you add a new step, or change any introductory messaging?
2. **Check [error](error-report.md) and [performance](performance.md) reports** to see if there has been any change in performance or stability after a recent update.

Related: [Subject index](../../../Indexes/production.md) · [Reference home](../../../INDEX.md)
