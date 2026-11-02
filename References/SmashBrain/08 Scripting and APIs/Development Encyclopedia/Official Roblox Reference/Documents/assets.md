---
title: Create and access millions of assets — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: assets.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets.md
license: CC-BY-4.0 prose; MIT code samples
---

# Create and access millions of assets

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets.md) · [Attribution and licenses](../Attribution%20and%20licenses.md)

export const sections = [
  {
    description: "Assets are anything you publish to the Roblox cloud, like 3D models with scripts, textures, multimedia files, Studio plugins, and much more. You can reuse assets across all of your creations and share them with the community.",
    buttons: [
      { text: "Learn more about assets", href: "./projects/assets" },
    ],
    content: [
      {
        title: "Create in Studio, other third-party tools, or in games",
        description: "Roblox Studio provides drag-and-drop tools and programmatic access to building and modeling with engine primitives such as parts and constraints. You can also import industry standard asset types for 3D modeling, audio, and more directly into Studio. Lastly, you can allow users to create assets directly in your games and save them to their own accounts.",
        image: "/assets/getting-started/platform-overview/Everything-You-Need.jpg",
        links: [
          { text: "Roblox Studio", href: "./art/overview-studio" },
          { text: "Third-party", href: "./art/overview-dcc" },
          { text: "In-game", href: "./projects/assets/in-experience-asset-creation" }
        ]
      },
      {
        title: "Reuse and update with packages",
        description: "Packages are reusable sets of assets that can contain models, scripts, multimedia files, and more. They let you bundle, share, maintain, and update them across everywhere they're used in your projects, automatically.",
        video: "https://www.youtube-nocookie.com/embed/AzKZy2BqIh8?si=psaB0UlA8UvaT8qv",
        links: [
          { text: "Learn more", href: "./projects/assets/packages" },
        ]
      },
      {
        title: "Publish with privacy and moderation included ",
        description: "You can create assets for exclusive use in your projects or share them with the community. Our moderation policies protect your creations from unapproved usage and our users from assets that violate Roblox policies.",
        image: "./assets/landing/assets.png",
        links: [
          { text: "Privacy", href: "./projects/assets/privacy" },
          { text: "Moderation", href: "./projects/assets#asset-moderation" },
          { text: "Manage and publish", href: "/projects/assets/manager" },
        ]
      },
      {
        title: "Sell on the Creator Store",
        description: "The Creator Store is full of assets made by the community for people to use within their games. You can become a seller on the Creator Store to monetize any models or plugins that you create for United States Dollars (USD). Creator Store's real-world pricing model allows us to give 100% of net proceeds on transactions to creators, bypassing platform fees and DevEx rates.",
        image: "./assets/landing/creator-store.png",
        links: [
          { text: "Creator Store", href: "./production/creator-store" },
          { text: "Monetize models and plugins", href: "./production/creator-store#distribute-and-sell-assets" },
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
        

        

          {section.image && (
            
          )}
          {section.video && (
            


          )}
        

      

    ))}
  

))}

Related: [Subject index](../Indexes/overview.md) · [Reference home](../INDEX.md)
