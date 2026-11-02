---
title: Advertising for creators — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: production/promotion/advertise.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/production/promotion/advertise.md
license: CC-BY-4.0 prose; MIT code samples
---

# Advertising for creators

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/production/promotion/advertise.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

export const sections = [
  {
    description: "Advertising on Roblox gives you powerful ways to grow your audience, boost engagement, and increase your earning potential. Built with creator growth and earnings in mind, Roblox's ad system helps you reach players at the right moments, turn discovery into real gameplay, and support long-term monetization as your game grows. Whether you're launching something new or expanding an established game, ads are designed to help you connect with the players who are more likely to engage, return, and invest in what you build.",
    column: true
  },
  {
    title: "Grow with ads",
    stats: [
      { header: "150%", description: "lift in impressions for games that run ads" },
      { header: "24%", description: "increase in plays" },
      { header: "16%", description: "increase in playtime" }
    ],
    description: "Ads Manager is Roblox's self-service advertising platform, designed to support creators of all sizes as they grow on the platform. By advertising on the Home page and in Search results, you can reach and retain players who are interested in playing your game.",
    row: true,
    video: "https://www.youtube-nocookie.com/embed/5HcH-9E7USc?si=IDla-YBxiO_E-O0q",
    content: [
      {
        title: "Get your game discovered",
        description: "Whether you've just published a game or you're ready to take an existing one to the next level, Ads Manager helps you drive awareness, highlight new content, and find new audiences."
      },
      {
        title: "Improved your retention efforts",
        description: "Ads Manager audiences make it easier to reach specific groups of players, including new, recent, and lapsed players. Re-engage players who have already shown interest in your game and give them a reason to come back and play again."
      },
      {
        title: "Control your growth",
        description: "Unlike organic discovery, you're in control of the ads you run. With Ads Manager, you can ramp traffic up or down to test new features, support live updates, or scale quickly when you're ready to grow. You can also run always-on campaigns to continuously optimize your user funnel. This flexibility helps you experiment, iterate, and respond to player behavior in real time."
      },
      {
        links: [
          { text: "Ads Manager", href: "./production/promotion/ads-manager" }
        ]
      }
    ]
  },
  {
    title: "Success story",
    description: "Creators across the platform are using Ads Manager to grow, sustain, and scale their audiences. Here's how one top-100 game turned advertising into a core discovery channel.",
    successStory: true,
    storyTitle: "Precision control: How Hypershot sustains top-tier rankings",
    paragraphs: [
      "Creating a great game will naturally help drive organic plays, but organic reach is just one piece of the puzzle. Hypershot, a top 100 game on Roblox, is a clear example of how creators can use Ads Manager to help drive consistent growth and visibility, even at the highest levels of success.",
      "Beyond mere volume, ads provide a way to quickly test and scale winning creatives to capture more plays. By scaling from 10 to 25 unique creatives, the Hypershot team identified and validated high-performing visual concepts that optimized their clickthrough rate for maximized impressions, while simultaneously pausing weaker-performing assets. This proactive strategy helped ensure a steady flow of players into the game, leveraging their strong monetization funnel.",
      <>Today, Sponsored Ads are a key discovery channel for Hypershot, <strong>accounting for up to 10% of plays</strong>. By strategically deploying "Plays" campaigns targeting All Players and Recent Players, Hypershot demonstrates that Ads Manager is a vital tool for sustaining and protecting a game's position at the top of the charts.</>
    ],
    images: [
      { src: "../../assets/promotion/ads-manager/Hypershot1.webp", alt: "Hypershot creative featuring a sniper character" },
      { src: "../../assets/promotion/ads-manager/Kawaii.webp", alt: "Hypershot pink Kawaii-style weapon skin creative" },
      { src: "../../assets/promotion/ads-manager/ShotAt.webp", alt: "Hypershot creative showing a first-person sniper exchange" },
      { src: "../../assets/promotion/ads-manager/DragonNew.webp" , alt: "Hypershot creative featuring a flaming dragon weapon skin" }
    ],
    testimonial: {
      quote: "I love that the Ads Manager's algorithm automatically targets relevant players, which drives meaningful engagement. On top of that, the ability to customize a specific audience gives me the precision I need to reach exactly who I want, making every ad dollar go further.",
      author: "PhoenixSigns",
      role: "CEO, Frosted Studio"
    }
  },
  {
    title: "Start earning with ads",
    row: true,
    video: "https://www.youtube-nocookie.com/embed/-HYByqvW2uc",
    content: [
      {
        title: "Deploy in-game ads",
        description: "Placing ads inside your game can help increase earnings and diversify monetization by letting you earn from both paying and non-paying players. Simply deploy ads in your game and let Roblox handle delivery and earnings.",
      },
      {
        description: "Choose between ad formats like Rewarded Videos, which let you offer in-game rewards to incentivize players to watch click-to-play video ads, Billboards, which display image or video ads, and Portals, which combine an image and an interactive door that teleports players to an advertised game."
      },
      {
        links: [
          { text: "Rewarded Video", href: "./production/promotion/rewarded-video-ads" },
          { text: "Billboards", href: "./production/monetization/immersive-ads#billboards" },
          { text: "Portals", href: "./production/monetization/immersive-ads#portal-ads" }
        ]
      }
    ]
  }
];

  {sections.map((section, index) => (
    

      {section.title && (
        
{section.title}

      )}
    <div style={{ marginTop: 16, marginBottom: 36 }}>
      {section.description && (
        <p>{section.description}</p>
      )}
      {section.buttons && section.buttons.map((button, btnIndex) => (
        <Button
          key={btnIndex}
          style={{ marginTop: 8, marginRight: 24 }}
          variant="contained"
          color="secondary"
          size="large"
          href={button.href}
        >
          {button.text}
        </Button>
      ))}
    </div>
    {section.stats && (
      

        

          {section.stats.map((stat, statIndex) => (
            

              

                

                  
{stat.header}

                  
{stat.description}

                

              

            

          ))}
        

      

      )}
      { section.row && section.content && (
      

        

          { section.content.map((section, index) => (
          <div>
            <h3>{section.title}</h3>
            <p>{section.description}</p>
            <div style={{ marginTop: 24, marginBottom: 48 }}>
              {section.links && section.links.map((link, linkIndex) => (
                <a href={link.href} key={linkIndex}>
                  
{link.text}


                </a>
              ))}
              {section.buttons &&  section.buttons.map((button, btnIndex) => (
                <Button
                  key={btnIndex}
                  style={{ marginRight: 24, marginBottom:24 }}
                  variant="contained"
                  color="primary"
                  size="large"
                  href={button.href}
                >
                  {button.text}
                </Button>
              ))}
            </div>
          </div>
          ))}
        

        

          

          

        

      

      )}
      { section.successStory && (
      

        

          <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 12 }}>
            {section.images.map((image, imgIndex) => (
              
            ))}
          </div>
        

        

          <h3 style={{ marginTop: 0 }}>{section.storyTitle}</h3>
          {section.paragraphs && section.paragraphs.map((paragraph, pIndex) => (
            <p key={pIndex}>{paragraph}</p>
          ))}
          {section.testimonial && (
            

              

                

                  {section.testimonial.quote}
                

                

                  &mdash; {section.testimonial.author}, {section.testimonial.role}
                

              

            

          )}
        

      

      )}
    

  ))}

Related: [Subject index](../../../Indexes/production.md) · [Reference home](../../../INDEX.md)
