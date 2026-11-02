---
title: Assistant — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: assistant/overview.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assistant/overview.md
license: CC-BY-4.0 prose; MIT code samples
---

# Assistant

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assistant/overview.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

export const sections = [
  {
    description: "Assistant is an AI helper that accelerates content creation by helping you get started, supplementing your skills, and assisting with ongoing development.",
    content: [
      {
        title: "Assistant for Studio",
        description: "In Roblox Studio, Assistant can act directly on the data model to write scripts, insert and modify objects, and automate repetitive tasks so that you can focus on creation.",
        image: "/assets/assistant/AssistantStudioExample.png",
        buttons: [
          { text: "Assistant for Studio guide", href: "assistant/guide"}
        ]
      },
      {
        title: "Assistant in the documentation",
        description: "Assistant is available directly from the documentation. Ask it to clarify concepts, provide sample code for a use case, or compare and contrast approaches to a problem.",
        image: "/assets/assistant/AssistantDocumentationSite.png"
      },
    ]
  }
];

{sections.map((section, index) => (
  

  <div style={{ marginTop: 16, marginBottom: 48 }}>
    {section.description && (
      <p>{section.description}</p>
    )}
  </div>
    {section.content.map((section, index) => (
      

        

          <div>
            <h2>{section.title}</h2>
            <p>{section.description}</p>
            <div style={{ marginTop: 24, marginBottom: 48 }}>
              {section.buttons &&  section.buttons.map((button, btnIndex) => (
                <Button
                  key={btnIndex}
                  variant="contained"
                  color="secondary"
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

Related: [Subject index](../../Indexes/assistant.md) · [Reference home](../../INDEX.md)
