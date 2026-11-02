---
title: Analytics insights — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: production/analytics/insights.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/production/analytics/insights.md
license: CC-BY-4.0 prose; MIT code samples
---

# Analytics insights

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/production/analytics/insights.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

Insights exist on your game's overview page to highlight major changes in key metrics and areas of improvement, and help you dive deeper into player feedback and your game's weekly and monthly performance.

The insight below, for example, shows that your revenue declined 21%, but the revenue of similar games increased by 15%. This is a sign that you might want to take action and look deeper into your monetization to diagnose potential issues. You can click **Explore this metric** to slice and dice your revenue by platform, country, and more. These insights are updated daily and are available for games with 100+ DAU.



    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/analytics/overview/Insights.png)



## Achievement panel

The achievement panel highlights key metric milestones that you've reached over the past 6 months. This insight is meant to help you celebrate progress when a metric has reached a six month high. Note that if a metric is at a six month high but below benchmark comparisons, you should still continue to improve it.



    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/analytics/overview/Achievements.png)



For more information on how analytics works, see the [Analytics dashboard](analytics-dashboard.md). For more information on how to use analytics to optimize your game's design, see [Analytics essentials](../game-design/analytics-essentials.md).

## Analytics reports

You can use AI-generated reports to dive deeper into your game's weekly and monthly analytics insights.



  To get analytics reports, your game must have 1000+ DAU. Monthly reports are available on the first week of every month, and weekly reports are available at the start of each of the remaining weeks.





   Analytics reports are built with [Gemini 2.5](https://ai.google.dev/gemini-api/terms).



To access the insights reports:

1. Go to Creations and select a game.
2. In the game's **Overview** page, click **See full report**.



    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/analytics/overview/AnalyticsInsights.png)
    
Click *See full report* to see your weekly and monthly reports




The report focuses on the following key metrics:

- **Top drivers for revenue and DAU changes**: Identify what's driving your revenue and DAU changes, whether it's a specific monetization product or acquisition channel. Learn what's working for your game, and where you can get the most value out of what you build.
- **Automatic outlier detection**: Automatically identify outlier segments instead of manually filtering by age, country, and platform. For example, if retention is your lowest benchmark and has declined over the past week, the report can tell you that retention has dropped significantly more on iOS or among 18+ users.
- **Player feedback summaries**: Understand top requests and takeaways from your actual users over the past week or month, and prioritize what to work on next.

You can also review personalized charts and recommendations in the generated report.



    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/analytics/overview/AnalyticsAssistantReport.png)
    
Click each section to see relevant charts




### Player feedback reports



  Player feedback reports are only available for games that have 20+ player feedback comments.





   Player feedback reports are built with [Meta Llama 3](https://www.llama.com/llama3/license/).



To get more specific insights about player feedback, including what users like about your game, suggestions for improvements, and feature requests, click **See feedback report** in the analytics report.

You can also access the player feedback report by clicking **See full report** on the AI summary insight in the [Feedback dashboard](feedback.md).



    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/analytics/feedback/AnalyticsFeedbackAssistant.png)
    
Click *See full report* to see your player feedback report






    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/analytics/feedback/AnalyticsAssistantFeedbackReport.png)





  Analytics and player feedback reports use AI and can make mistakes. Make sure to check responses and weigh player feedback against your judgment.

Related: [Subject index](../../../Indexes/production.md) · [Reference home](../../../INDEX.md)
