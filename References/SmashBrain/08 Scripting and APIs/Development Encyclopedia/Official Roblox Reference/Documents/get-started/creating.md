---
title: Get started creating on Roblox — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: get-started/creating.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/get-started/creating.md
license: CC-BY-4.0 prose; MIT code samples
---

# Get started creating on Roblox

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/get-started/creating.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

export const sections = [

{
title: "",
description: "Getting started on Roblox is easy, and learning about the ecosystem only takes a few minutes. Better yet, you can start creating and sharing your creations in less than an hour with these resources.",
content: [
{
title: "1. Learn about what you can do",
description: "This video goes over some of the things you can build on Roblox and the tools you need to do it.",
video: "https://www.youtube-nocookie.com/embed/vIiVbFiDbBE",
links: [
{text: "Watch overview", href: "https://www.youtube.com/watch?v=vIiVbFiDbBE" },
]
},
{
title: "2. Get a Roblox account and the app",
description: "The same Roblox account works for playing and creating. Sign up at roblox.com and download the app for your preferred device.",
image: "../assets/landing/app.jpg",
links: [
{text: "Go to roblox.com", href: "https://www.roblox.com" },
]
},
{
title: "3. Customize your avatar and play something",
description: "The best way to understand Roblox is to use it! Customize your avatar with free or paid items and play a few of the millions of games.",
image: "../assets/landing/avatar-play.jpg",
links: [
{text: "Browse avatar items", href: "https://www.roblox.com/catalog" },
{text: "Browse games", href: "https://www.roblox.com/charts" },
]
},
{
title: "4. Get Studio and take the tour",
description: "Roblox Studio is your main creation tool and is supported on Windows and Mac. The onboarding tour gets you acclimated to basic workflows.",
image: "../assets/landing/get-started/studio.png",
links: [
{text: "Roblox Studio setup", href: "../studio/setup" },
]
}
]
},
{
title: "Games",
description: "Making a game can seem intimidating, but we promise it's not too bad! Walk through the tutorial or watch the following videos to understand a bit more about how games work.",
buttons: [
{ text: "See all docs", href: "../experiences" }
],
content: [
{
title: "Create your first game",
description: "Create a simple 3D platformer while learning important Roblox building and scripting concepts.",
image: ".../assets/landing/core-experience.png",
links: [
{ text: "Start creating", href: "../tutorials/curriculums/core/" },
]
},
{
title: "Intro to world building",
description: "Sit back and watch one of our 3D artists show you how to construct 3D worlds in Studio.",
video: "https://www.youtube-nocookie.com/embed/SgPU84AqpkY",
links: [
{ text: "Watch livestream", href: "https://youtu.be/SgPU84AqpkY" }

        ]
      },
      {
        title: "Intro to physics",
        description: "The Roblox engine simulates real-life materials, physics, collisions and more. Join one of our product managers for a overview of how the physics simulation works.",
        video: "https://www.youtube-nocookie.com/embed/9mXvhYSv7fc",
        links: [
          { text: "Watch livestream", href: "https://youtu.be/9mXvhYSv7fc" },

        ]
      },
    ]

},
{
title: "Avatar items",
description: "Making avatar items can sometimes be easier than making a game. You can make a simple 2D t-shirt with an image editor without having to open Studio at all. If you're interested in 3D modeling, use Blender and Studio together to make a basic 3D accessory.",
buttons: [
{ text: "See all docs", href: "../avatar" }
],
content: [
{
title: "Avatar items overview",
description: "Learn about all the different things you can create and allow users to equip for their avatars.",
video: "https://www.youtube-nocookie.com/embed/EUDSIUmLjxA",
links: [{ text: "Watch overview", href: "https://youtu.be/EUDSIUmLjxA" }]
},
{
title: "Create a t-shirt",
description: "A simple t-shirt is the easiest example of how to create an avatar item.",
video: "https://www.youtube-nocookie.com/embed/r_unfGZT5Ps",
links: [
{ text: "Watch how to do it", href: "https://youtu.be/r_unfGZT5Ps" },
{ text: "Guides", href: "../avatar/classic-clothing" }
]
},
{
title: "Create a backpack accessory",
description: "Learn how to create a backpack, which is an example of a 3D accessory. These accessories are simple, non-animated items that attach to a single point on an avatar's body.",
video: "https://www.youtube-nocookie.com/embed/Eed29gV0hLA",
links: [
{ text: "Watch how to do it", href: "https://youtu.be/Eed29gV0hLA" },
{ text: "Guides", href: "../art/accessories" }
]
}
]
},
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
href={button.href} >
{button.text}
</Button>
))}
</div>
{section.content && (


{section.content.map((content, contentIndex) => {
const mdValue = 12 / section.content.length;
return (


<div style={{ marginBottom: 48 }}>
{content.image && (

)}
{content.video && (



)}
<h3>{content.title}</h3>
<p>{content.description}</p>
{content.links && content.links.map((link, linkIndex) => (
<a href={link.href} key={linkIndex}>

{link.text}


</a>
))}
{content.buttons && content.buttons.map((button, btnIndex) => (
!button.useStudioButton && (
<Button
key={btnIndex}
style={{ marginTop: 16, marginRight: 24 }}
variant="contained"
color="secondary"
size="large"
href={button.href} >
{button.text}
</Button>
)

                ))}
              </div>
            

          );
        })}
      

    )}

  

))}

Related: [Subject index](../../Indexes/get-started.md) · [Reference home](../../INDEX.md)
