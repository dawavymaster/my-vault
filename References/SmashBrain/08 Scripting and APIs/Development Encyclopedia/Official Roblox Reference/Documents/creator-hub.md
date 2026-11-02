---
title: Creator Hub — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: creator-hub.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/creator-hub.md
license: CC-BY-4.0 prose; MIT code samples
---

# Creator Hub

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/creator-hub.md) · [Attribution and licenses](../Attribution%20and%20licenses.md)

export const sections = [
  {
    description: "You'll often use Creator Hub and Studio together when you're creating, like managing your creations, tracking analytics, requesting monetization payouts, and a host of other creator actions, all on the web.",
    buttons: [
      {
        text: "Go to dashboard", href: "https://create.roblox.com/dashboard/creations"
      }
    ],
    content: [
      {
        title: "Manage games, avatar items, and assets",
        description: "The Creator Dashboard lets you manage and access all of your creations in one place.",
        image: "/assets/landing/hub-home.jpg",
        links: [
          { text: "Creations dashboard", href: "https://create.roblox.com/dashboard/creations" }
        ]
      },
      {
        title: "Analyze and scale your creations",
        description: "Access a variety of analytics features to help you chart your creations' growth, track user behavior and retention, and find opportunities for optimization. You can use analytics to understand what actions you can take to grow your game.",
        image: "./assets/analytics/overview/step3.png",
        links: [
          { text: "Guides", href: "./production/analytics" },
					{ text: "Analytics dashboard", href: "https://create.roblox.com/dashboard/analytics" },
        ]
      },
      {
        title: "Monetize your creations and track your finances",
        description: "You can request a developer exchange payment, track Creator Store transactions, create ad campaigns, sponsor ads, and more.",
        image: "./assets/promotion/search-ads/Ad-Set-Search.png",
        links: [
          { text: "Developer exchange", href: "https://create.roblox.com/dashboard/devex" },
          { text: "Creator transactions", href: "https://create.roblox.com/dashboard/devex" },
          { text: "Ads Manager", href: "https://advertise.roblox.com/landing" },
          { text: "Sponsored Ads", href: "https://www.roblox.com/sponsorships/list" }
        ]
      },
      {
        title: "Access other properties like the Creator Store, Forum, and the Creator Roadmap",
        description: "The Creator Hub gives you quick access to other creator-related properties such as the Creator Store where you can publish, share, and discover assets. In the Forum, you can interact with the rest of the community. Finally, the Creator Roadmap outlines new features that we plan on shipping.",
        image: "./assets/landing/store.jpg",
        links: [
          { text: "Creator Store", href: "https://create.roblox.com/store" },
          { text: "Forum", href: "https://devforum.roblox.com" },
          { text: "Roadmap", href: "https://create.roblox.com/roadmap" }
        ]
      }
    ]
  }
];

{sections.map((section, index) => (
  

    {section.title && (
      
{section.title}

    )}
  <div style={{ marginTop: 16, marginBottom: 48 }}>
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
      

        

          {section.stats.map((stat, index) => (
            

              

                

                  
{stat.header}

                  
{stat.description}

                

              

            

          ))}
        

      

    )}
    {section.content.map((section, index) => (
      

        

          <div>
            <h2>{section.title}</h2>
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
  

))}

Related: [Subject index](../Indexes/overview.md) · [Reference home](../INDEX.md)
