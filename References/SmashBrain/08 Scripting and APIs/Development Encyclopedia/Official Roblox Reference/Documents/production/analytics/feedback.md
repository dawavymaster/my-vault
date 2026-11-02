---
title: Feedback — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: production/analytics/feedback.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/production/analytics/feedback.md
license: CC-BY-4.0 prose; MIT code samples
---

# Feedback

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/production/analytics/feedback.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

Listening to feedback from players and the community is a great opportunity to improve your game&nbsp;— what they love, what they wish could be improved, etc. The **Feedback** dashboard is one tool that can help you disseminate player feedback.



This dashboard is new and only includes data from a limited time period. Game upvotes/downvotes are factored from February&nbsp;1,&nbsp;2025 and onward, while comments are logged from March&nbsp;17,&nbsp;2025 and onward.



To view your game's feedback analytics:

1. Navigate to your [Creations](https://create.roblox.com/dashboard/creations) page and select your game.
2. In the **Audience** menu on the left, select **Feedback**.



You can view feedback for both individual and [group](../../projects/groups.md)-owned games. To view the latter, you need to have the **<Translation keyName='Group.UniverseAnalyticsViewer.Label' />** permission within the group.



To dive deeper into player feedback, see the [feedback insight reports](insights.md#player-feedback-reports).

## Chart view

The **chart view** shows a detailed breakdown of ratings on your game, showing trends in sentiment over time. This view:

- Shows trends in player sentiment over time.
- Helps you identify issues like a new update causing a sudden spike in downvotes.
- Helps you make improvements and monitor how those changes influence player sentiment.

In the chart, you can adjust the range of total feedback using the **Date&nbsp;Range** selector, allowing you to view feedback within 7/30/60/90 days, or select a specific custom date range.

[Upstream media: Image showing the date range selector set to 30 days and the reflected 30-day data values in the chart below.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/analytics/feedback/Date-Range-Selector.png)

Above the chart is a summary of the feedback across the selected date range:

[Upstream media: Image showing total feedback and percent upvotes over selected period.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/analytics/feedback/Feedback-Breakdown.png)






	
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Box-Label-A.png)

	

	**Total feedback** — Total votes (upvotes and downvotes) for the date range.
	





	
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Box-Label-B.png)

	

	**Percent upvotes over selected period** — Percentage of upvotes vs. downvotes for the range.
	






Note that players can change their rating at any time. Also note that ratings update at the end of each day and may not reflect the current core rating on your game.



To the right of each core value is a **relative** percentage of improvement or regression based on the previous range. For example, a relative percentage for the last 30 days shows improvement/regression for those 30 days as compared to the 30 days before that. Hovering over a relative percentage reveals the exact date range used for calculation:

[Upstream media: Image showing relative percentage of improvement based on the previous range.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/analytics/feedback/Relative-Percentage.png)

## Detailed view

The detailed feedback table shows specific feedback submitted by players who have played and rated it from the game's detail screen.

[Upstream media: Image showing feedback widget on a game](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/analytics/feedback/Feedback-Widget.png)

Each row in the feedback table includes:

- **Rating** — Upvote (positive) or downvote (negative). This reflects the player's rating at the time they provided the feedback, although they may change their rating later.
- **Device Type** — Which device type the feedback was provided from: computer, phone, tablet.
- **Platform** — Which OS or platform related to the device, for example iOS or Windows.
- **Comment** — Specific player feedback related to the vote. For safety reasons, all comments are sent through a text filter and will not appear if they get filtered.

[Upstream media: Image showing example detailed feedback including the rating, device type, platform, and reviewer](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/analytics/feedback/Detailed-View.png)



Feedback comes in many shapes and sizes. Some players may leave a downvote but then provide useful suggestions in their comments. Make sure you read all the feedback!



Hovering over any row and clicking the options button (`⁝`) reveals the option to report feedback and hide it from your dashboard. Once reported, you will not be able to see the feedback again.

[Upstream media: Image showing options button for feedback.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/analytics/feedback/Feedback-Options-Button.png)

## Data export

To the upper-right of both the [chart](#chart-view) and [detailed](#detailed-view) views, the **export** button allows you to export feedback data in `.csv` format, useful for parsing or processing data in external applications.

[Upstream media: Image showing export button for chart data.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/analytics/feedback/Export-Chart-Data.png)

[Upstream media: Image showing export button for detailed data.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/analytics/feedback/Export-Detailed-Data.png)

Related: [Subject index](../../../Indexes/production.md) · [Reference home](../../../INDEX.md)
