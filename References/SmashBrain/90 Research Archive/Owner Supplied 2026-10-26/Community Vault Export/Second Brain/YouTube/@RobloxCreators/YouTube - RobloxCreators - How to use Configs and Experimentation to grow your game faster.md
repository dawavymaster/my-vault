> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "How to use Configs and Experimentation to grow your game faster"
tags: [source/youtube, type/analytics, lesson/video, guide, business-growth, topic-analytics, topic-monetization, topic-scripting-luau, topic-roblox-api]
creator: "Roblox Creators"
channel: "@RobloxCreators"
platform: youtube
url: https://www.youtube.com/watch?v=-CdXP025MvU
video_id: "-CdXP025MvU"
original_title: "How to use Configs and Experimentation to grow your game faster"
date: 2025-12-01
duration: "22:13"
duration_seconds: 1333
views: 4662
likes: 102
comments: 16
chapters: 5
quality: keep
quality_score: 37.4
stale_risk: true
transcript_source: youtube auto-captions
api_checked: 2026-10-24
reviewed: 2026-10-24
---

# How to use Configs and Experimentation to grow your game faster

From [[@RobloxCreators Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=-CdXP025MvU) · 2025-12-01 · 22:13 · 4,662 views · 102 likes

> [!warning] Staleness check
> This video is 327 days old (older than 6 months). APIs and menus were re-checked against the Creator Docs on 2026-10-24; see **API check** below for anything that has changed.

![[robloxcreators--CdXP025MvU-02_00071s_in-game-shop-tutorial.jpg|480]]

## Summary

Peter and Andrew (Roblox) present **Configs** and **Experiments**, a recorded live session.

**Configs** are live key/value settings you change without restarting servers. Use them for feature flags, tuning values and live events.

**Experiments** are in-game or matchmaking A/B tests built on configs. During the alpha, creators saw playtime lifts of up to 21%.

Andrew live-codes a **data-driven shop UI**:
1. The server gets a per-player `ConfigSnapshot` and copies values onto **player attributes** (tables JSON-encoded), then sets a "ready" flag to avoid a race condition.
2. The client listens to attribute changes.
3. The server listens for `UpdateAvailable` → `Refresh()` → re-sets the attributes.

The Config editor in Studio shows staged values and has a JSON editor. You publish to production from Creator Hub.

Then come real experiment readouts:
- a tutorial-rewards test was stat-sig positive, +21% revenue, so ramp it;
- a tutorial redesign was stat-sig negative on playtime, so don't ramp;
- a third was flat after 21 days, so "go with your gut".

Monetization metrics are much noisier than playtime, so run longer and check the **minimum detectable effect (MDE)**.

## Key steps

1. Make the feature data-driven: UI functions read values (button text and colour, catalog) instead of hard-coding them.
2. On the server: `ConfigService:GetConfigForPlayerAsync(player)` → read keys → set them as player attributes (JSON-encode tables) → set a ready attribute last.
3. On the client: wait for the ready flag, apply the values, and listen to `GetAttributeChangedSignal` for live updates.
4. Server: `snapshot.UpdateAvailable` → `snapshot:Refresh()` → re-apply. **Snapshots don't update by themselves.**
5. Edit values in the Studio Config editor (staged values apply in Studio), test, then **publish**.
6. Experiment: Creator Hub → create experiment → choose the goal metric (e.g. ARPU), check the **MDE** for your audience, pick the config key and variant values, and schedule.
7. Read results. Only **stat-sig** (shaded) metrics count. A 95% CI above zero means positive. Wait out the planned duration; peeking at 24 h is skewed by novelty.
8. Use few, widely spaced variants (e.g. 0.5×, 2×, 3×), then refine with a follow-up test.
9. Keep keys composable and namespaced (`shop.openButton.text`, `shop.buyButton.color`).

## Code and settings

```lua
-- Server (ServerScriptService): mirror per-player config values onto attributes
local ConfigService = game:GetService("ConfigService")
local HttpService = game:GetService("HttpService")
local Players = game:GetService("Players")
local KEYS = { "shop.openButton.text", "shop.buyButton.color", "shop.catalog" }

local function apply(player, snap)
	for _, key in KEYS do
		local v = snap:GetValue(key)
		if type(v) == "table" then v = HttpService:JSONEncode(v) end
		player:SetAttribute(key, v)
	end
	player:SetAttribute("ConfigReady", true)
end

Players.PlayerAdded:Connect(function(player)
	local snap = ConfigService:GetConfigForPlayerAsync(player)
	apply(player, snap)
	snap.UpdateAvailable:Connect(function()
		snap:Refresh()
		apply(player, snap)
	end)
end)
```

| Limit / rule | Value |
|---|---|
| String / JSON config value | 100,000 characters |
| Experiment duration | 14-60 days |
| Variants | Up to 2 variants + control |
| Snapshot updates | Manual `Refresh()` (often on `UpdateAvailable`) |

## API check (Creator Docs, 2026-10-24)

- `ConfigService:GetConfigAsync` (global, no targeting), `GetConfigForPlayerAsync` (targeted), `SetTestingValue` and `ClearTestingValue` are current.
- `ConfigSnapshot:GetValue`, `GetValueChangedSignal` and `Refresh`, the `UpdateAvailable` event and the `Outdated`/`Error` properties are current.
- Limits: the docs confirm 100k characters for strings and JSON, experiments of **14-60 days**, and **up to two variants**.
- The video's "no Open Cloud API yet" and "custom metrics coming" were roadmap statements at recording time. Check the current docs.

## Chapters

- [0:00](https://www.youtube.com/watch?v=-CdXP025MvU&t=0s) Intro
- [1:03](https://www.youtube.com/watch?v=-CdXP025MvU&t=63s) In Game Shop Tutorial
- [9:46](https://www.youtube.com/watch?v=-CdXP025MvU&t=586s) Reading Experiment Results
- [13:50](https://www.youtube.com/watch?v=-CdXP025MvU&t=830s) Best Practices
- [15:23](https://www.youtube.com/watch?v=-CdXP025MvU&t=923s) Q&A

## Keyframes

![[robloxcreators--CdXP025MvU-02_00071s_in-game-shop-tutorial.jpg|360]]
[1:11](https://www.youtube.com/watch?v=-CdXP025MvU&t=71s)

![[robloxcreators--CdXP025MvU-03_00222s.jpg|360]]
[3:42](https://www.youtube.com/watch?v=-CdXP025MvU&t=222s)

![[robloxcreators--CdXP025MvU-04_00370s.jpg|360]]
[6:10](https://www.youtube.com/watch?v=-CdXP025MvU&t=370s)

![[robloxcreators--CdXP025MvU-06_00594s_reading-experiment-results.jpg|360]]
[9:54](https://www.youtube.com/watch?v=-CdXP025MvU&t=594s)

![[robloxcreators--CdXP025MvU-07_00666s.jpg|360]]
[11:06](https://www.youtube.com/watch?v=-CdXP025MvU&t=666s)

![[robloxcreators--CdXP025MvU-08_00838s_best-practices.jpg|360]]
[13:58](https://www.youtube.com/watch?v=-CdXP025MvU&t=838s)

## Related

- Channel: [[@RobloxCreators Profile]]
- Analytics and Retention Metrics
- LiveOps and Events
- TizzyRBLX12 - Stats Algorithm and Iteration Loop
- Guide - Game Passes and Developer Products Shop
- [[YouTube - RobloxCreators - How Home Recommendations & Ads Actually Work]]
- Skill - Scripting (Luau)

> [!note]- Full transcript
> _YouTube auto-captions, lightly cleaned (repeated caption lines and [music] or speaker markers removed). Expect mis-hearings, e.g. "Lewis"/"Lua" for Luau and "roll.com" for roblox.com._
>
> **[0:00](https://www.youtube.com/watch?v=-CdXP025MvU&t=0s) Intro**
>
> Hey everyone, I'm Peter and I'm Andrew and today we're really excited to talk to you about how you can use configs and experimentation to grow your game faster. All right, so here's a quick overview of each feature. First, configs let you make realtime changes to your game without having to restart your servers. So with Config, you can ship safely, iterate quickly, and d-risk launches without having to redeploy your code. And you can use Config to turn features on and off, update in-game values, and launch live events, all in real time. Okay, so next experiments let you run in-game and matchmaking AB tests so that you can measure if your update actually move your key metrics. And during our alpha, creators saw playtime lifts of up to 21% from running experiments. And you can use this feature to test your onboarding flow, to test your daily reward system, to test your shop user experience, starter pack items, and so much more.
>
> Okay, so that
>
> **[1:03](https://www.youtube.com/watch?v=-CdXP025MvU&t=63s) In Game Shop Tutorial**
>
> was a super quick overview, and now I want to hand it over to Andrew to give you a live tutorial of setting up configs and experiments for an in-game shop. All right. Now, we're going to walk through a demo of a live coding demo of taking this shop user interface and both adding configs and then setting up some experiments. So, this is a really basic interface right now. Everything is in the data model. I've got this product template, little shop button. Um, the first thing we're going to do is look at our shop updater script. So, this is actually inside of that UI which is in starter guey. Um, I'm going to kind of go through this pretty quickly, but we're going to set up some functions that will set the values of different things in our UI. So, we've got set open button text, set open button color, and update shop catalog, which updates both uh the catalog, and then we can also change the buy button color, which is part of this template.
>
> So, we've got those already in place. Um, and then the first things we're going to do is call these. Um, so you'll see this is going to be pretty much the same values that I have in the data model. So, we should see about no change when I open it up. And as you can see, it's pretty similar. Actually, the the button color was different. And you're probably saying, well, where did these uh item values come from? Uh, let me stop. They come from this catalog service which I've got in replicated storage. So this defines both a complex luau type and then it's called catalog and we've got a few items in here. Okay. So now we've got a sort of datadriven UI and then the next step is actually hooking it up to configs. But before we can do that, because this is all running client side, we need a way for RCC, the server, to send the data to the client. So, we're going to use uh attributes on the player.
>
> And so, I've already got a method here called update shop catalog from player attribute. Um, and it will take these different values. And, uh, we've got shop.openbutton.ext color, shop.catalog, catalog and shopbyutton.color. Um, and because there's kind of a race condition, I'm going to set this child on player so that we know these attributes are going to be available. And then we'll call the method when they are. Um, so I've already got this other script that runs in our workspace called replicate player attributes. Um, and as you can see, it's just going to set these attributes directly down here. Um, and we've got, you know, one issue with our shop right now is we've got this open shop. It doesn't fit. So, I'm going to try changing that and change a couple of the colors as well. Okay, that didn't open. So, what are we doing wrong? We've got no errors. Oh, we're still waiting for Oh, I know what it is.
>
> We need to set We need to set this inside of here. It's the same race condition that I was seeing earlier. Okay, here we go. All right, so now we've got the button showing up with the dollar signs. We open it up. We've got our catalog um still the same, but we're still not using the new configs product. This is all just statically coded coming from the server. Um, which you know may be useful but not what we're aiming for. So the next step is we actually want to connect this to the config tool. So I'm going to get rid of that. Uncomment this. Um, so here, let me walk through this code. We're going to use the config service to get a config for the player. Um, and it's going to be called a snapshot. Then we're going to set the player attributes for this snapshot. And as you can see, what we do, I've already hardcoded the keys that we're using. And we're going to grab all those values, um, JSON encode them if it's a table, and then set the attribute.
>
> And I can show you where those configs are set up in file. Oh, I'm in run mode still. Open configs. And here we've got shop.by button, lime green, uh, wooden shield. So, if we hit play now, you'll see that shop text. We open it up and let's make some changes just to validate that this is working the way we think it is. In our shop updator, we also need to listen to attribute change signals. So, um, when our config updates here, we're going to listen to the update available, call refresh, then set the player attributes again. And here's I mentioned we're going to set that config attribute set instance. Um, and then on the client side, we also need to listen to the attribute changes. So, you have to listen in both places. And then let me open up config editor. Let's change from lime green to dark green. We'll add a dollar sign for fun. And I think this is a bug where you have to click outside and then hit play.
>
> Yeah, there we go. Okay, so now I've got dark green. Um, a couple other things about the config editor which I think are nice to know is we've got uh a nice JSON editor built in. Um, also what's really nice is in Studio whatever changes you have staged will automatically show up in your configs. Um, and then you can publish and those will go to production. So now we've got our configs all set up. Um, and let's talk about how we're going to actually set up an experiment. So, let me go over to my browser. Um, you can see we've already got some config stage. I'm going to go ahead and publish them just so they're there. Um, then I'm going to go to the experiment editor. Create an experiment. We're going to do an experience. We'll call it uh open button text. Goal metric will be let's say arpu. Now over here we've got this little tool called minimum detectable effect. Um you can see my game's not launched.
>
> So the estimated audience is zero and the MDE is not available. What this means if you have zero users you're not going to be able to run a successful experiment. But if I had a lot of users, it would estimate the audience that would run in a typical time period. And if you change this, it will estimate how many users we likely think you'll have in that time frame. And then it'll give you uh an estimate on how much of a change that experiment will need to cause to be able to see a statistically significant result. Um, and so this is a really good tool for making sure the experiment is likely to succeed or fail. Um, I'll go ahead and say next. Even though I don't have enough users, we can pick open button text. And in this case, we've got shop. And then we'll just do buy now. Click next. And it takes a minute for the experiment to roll out, but it's usually pretty quick. Um, in this case, I'm not going to go through actually showing off how the experiment would work, but you get the idea.
>
> Um, and again, you can always test using this little config tool in Studio. So, yeah, hopefully this is a useful uh demonstration of kind of how to set things up, how to replicate from server to player, and how to use those config values to configure anything inside of your game. All right, Andrew, that was a awesome tutorial. Um so let's look at some like
>
> **[9:46](https://www.youtube.com/watch?v=-CdXP025MvU&t=586s) Reading Experiment Results**
>
> real experiment results and uh you know Angel and I got permission from a real creator to share some real experiment results. So let's look at uh some uh the positive static results one first. Sounds good. All right. So here's experiment. It looks like it's experiment for tutorial rewards and everything looks green, man. Things are looking good. How should I read this? Yeah. So you can see that we've got positive stats sig positive for all the monetization stats. Um D1 retention and playtime and D7 retention. We don't have statig but let's click in on the confidence intervals. Yeah. Let's look at average revenue per Yeah. So this one you can see what this interval means is we've got 95% confidence that if we ran this test again the result would land somewhere in that range. So since it's above zero, that's what stats means. So we're pretty positive that this one, if we ran the test again, it would be positive.
>
> Now let's look at something like D1 retention right here. Okay. Yeah. So here you can see the range is really wide. It might be worse. It might be better. We just don't have conclusive results. So there might be a chance that Dorentens is actually negative. Could be. Yeah. We just don't know. All right. But based on these results, do you think we should uh ramp the experiment? I would definitely ramp it. Yeah. 21% increasing revenue is a lot. That's huge. Yeah. All right. Cool. All right. So, let's look at another experiment. Let's look at a less positive experiment. And this one is improved tutorial design. And the new design. It looks like the only thing that's static is play play time. Play time is down. Yeah. So, but it's pretty close to the zero, but I mean it is still static negative. Mhm. So unless you really had confidence that this is a better design decision, I would probably not ramp it.
>
> Got it. Okay. Okay. So let's not ramp this one. Actually, let's take a moment and just like I'll give you a sidebar, a curveball. So let's look at this this real quick. So we also want to make sure again that your experiment is running for enough time because like you know if this thing is like down uh 3% but you only ran it for like two two days, then it could not be static again you know after a couple more days. But in this case, it looks like the experiment actually ran for 18 days, right? So that that's probably enough time. What do you think? Yeah, two and a half weeks is pretty good. Okay, great. All right, let's look at our last experiment. Okay, so this one, it doesn't look like anything is static, man. Like, how long did we run this experiment for? 21 days. That's a long time. So, what should we do about this? Yeah, so this one's tough. I mean, nothing's static, so we don't know for sure that it's necessarily better or worse.
>
> So when you have experiments like this, I usually say go with your gut. Um your intuition is the reason you are trying this in the first place. If you think this is better for users, even if it's not proven, I would go for it. Got it. I see. And uh let me give you another curveball. So let's talk about what metrics are more likely to be static. So I think all these metrics I feel like playtime is probably one of the most likely to be static. That's a great question. Let's actually click in on our play time here. Okay. Okay. So, this one it's a pretty wide range. It could be somewhere between a couple percent positive to 4% negative. Um, and then click out of here and let's go look at uh Arpoo for instance. Okay. So, look at this range. So, anywhere from plus 10% to minus 15%. That range is much much larger. And the reason we see that is that the monetization metrics are much noisier. Um, so the bands are are much wider.
>
> Yeah, because like you know not everyone who joins your game would actually buy something, right? So it's much wider. Similarly, D1 retention is probably a little bit wider, too, because D1 retention is based on new users. There's a bunch of returning users coming to your game, too. So just kind of keep that in mind. If you're trying to run experiment on monetization, you should run experiment for longer or check the minimum detectable effect to make sure that you actually have enough sample to run the experiment.
>
> **[13:50](https://www.youtube.com/watch?v=-CdXP025MvU&t=830s) Best Practices**
>
> Okay, so let's cover some best practices for configs. A couple things you want to do are test stage configs in Studio first. You always want to dog food before you publish so that you don't miss something. Be sure to listen to updates. The snapshots by the default do not change. You need to reload them manually. And keep your keys composable. This is going to keep your configs organized once you add a lot of them. And for experiments, uh, when you're clean your experiment, be sure to check your minimum detectable effect. If the effect is too high, then chances are you're not going to be able to measure any results from your experiment. Uh, and number two, don't make decisions too early. You know, it can be very enticing to peak at the results, you know, 24 hours after your experiment goes live, but there's like a lot of novelty effect potentially, and you can be making the wrong decisions.
>
> So, try to wait until your uh plan experiment duration is met uh before you start making choices. And last but not least, uh make sure you review your statistically significant results, right? The stat the static results are the results that are the shaded metrics in your results scorecard. And for for like numbers are not static, you know, they might be up a lot, but like uh they basically can be both positive or negative if you check the commerce intervals. So definitely look for and try to make decisions based on your static results. And I'm not sure you can see this, but we try to include some links to documentation with a lot more detail about configs and experiments. Uh just just search for configs or experiments in uh our developer documentation and you can find a lot more detail.
>
> **[15:23](https://www.youtube.com/watch?v=-CdXP025MvU&t=923s) Q&A**
>
> Um two, what is the max JSON size character size that can be used in a config? Uh, it's in the docs. I'm pretty sure it's a 100,000 characters, but you should double check. Um, but I'm I'm it's I'm pretty sure that's it. And then rate limits for updating creating configs that I do not know. I'm guessing it's fairly high. Um, but yeah, typically uh I I don't think you'll be updating them in rapid succession. Um, yeah. Uh, oh, and then a number four. When will configs be added to OpenCloud? That's a great question. I don't have a date, but um I hope it's not too long. Mhm. Is it possible to get granular updates to the config? Wouldn't want to observe multiple changes despite there only being a single change that is relevant. So, I'm not quite sure what this means, but I think it's maybe about having how an experiment actually does remove some of the external factors. So you can imagine if you run if you release something on the weekend um you're going to see more users because typical experiences have more users on the weekend.
>
> Um or there could be outside factors like a holiday or different things. So experiments really help you remove that noise from your data. Um, and then if you're running multiple experiments at the same time, they can interact with each other. So, you want to keep that in mind, but in general, it it doesn't have too big of an impact. Okay. Are there any plans to create experiments with more tests like having a progression multiplier from 0.5 to three? When you say more tests, you mean like more more variants? I think so. Yeah. So you can do multiple variants um but you wouldn't want to do that many the the increment of 0.1 because you'd be splitting your user population into too small of buckets. So what you might want to do is start with say three like 0.5 two and three. Um see how that works if you have a winner. um or you know maybe you see two of them are stronger and then you do another experiment where you go a little bit smaller but yeah if if you split it into that small of or that many segments it would be really hard to get statistically significant results.
>
> Yep. Okay, we got some more coming in. What monetization related configs and experiments have y'all found the most impactful? Um well, you know, we're just building the platform, so it's a little hard to answer, but um you know, some of the ones we've seen so far are like adding your shop button more prominently in the user interface. Um I think some of our like uh starter packs like uh you know, one of the metrics is payer conversion rate. So testing starter pack prices, the items you include starter packs, the presentation of starter packs could have a big impact. Yeah. Yep. Um yeah, stuff like that. By web endpoint, I mean the endpoint which we can call Okay. So yeah, we don't have a public API yet. Um and this kind of follows with the open cloud. Um it's something we'll want to answer, but we don't have it available yet right now. you you need to use either the studio editor or the creator hub editor.
>
> Um I think I think that's it. Uh is there anything else in chat? Okay. Doesn't look like it. Okay. All right, guys. Well, uh you know, yeah, thank thanks for joining us. Um I think um just to kind of reinforce some of this stuff, right? I I think uh you want to try to wrap some game updates in your configs, uh it just makes it easier to change stuff in real time without have to redeploy a bunch of stuff. And uh we build experiments on top of configs. Uh so you can kind of like measure the actual impact of your update on your game metrics. Um I I think it's really I I think it's really useful. I mean, I'm I'm kind of biased, but like if if you don't run experiments and let's say you make a you know, you update the onboarding flow or like the shop UX or something and then your metrics go up or down, like you have no clue is it because of the update you made or is it because the weekend happened or something else happened, right?
>
> And with experiments, you you can tell exactly uh what led led to what. So, so yeah, but but like one thing to watch out for with experiments is is just to um like run it long enough like don't try to pick up the results too early and and just check the minimum detectable effect which you can see in the create experiment flow to make sure you have enough sample size to actually run the experiment because like you don't want to run experiment and like not see any you know conclusive results. Yeah. Oh new question. Do you have any plans for oh two new experiments that directly affect pricing of a specific product or game pass directly? So there there already is um price optimization for at least is it dev products or game passes? I'm not sure. Um but that that's a feature that exists specifically for those things. Um, these configs are more for in-game configurations, but um, so it would be more like your in-game items.
>
> Um, but yeah, you should be able to do both. And then I missed the talk, but is there a potential way to log our own metrics? Want to test the clickthrough rate? Yeah. So, um, for measuring the impact on your own custom metrics or funnels or anything like that, we don't support that right now. We only support a handful of metrics out of the box that are sort of the standard KPIs, retention, engagement, monetization, but we will be adding shortly, probably early next year, uh the ability to measure anything, click-through rate, um you know, purchase and a purchase flow. So, yeah, that that'll be coming soon. Okay. All right. So go out there and run some experiments, guys. Yeah, it's going to be fun. All right, thanks everybody.
