---
name: visual-explainer
description: Turn any idea, framework, process or system into a polished, self-contained HTML page or social infographic built around one real-world analogy. Use when the user asks to explain something visually, make an infographic, build a concept page or visual explainer, visualize a framework or process, or create a LinkedIn or Instagram graphic that makes a hard idea click. Outputs one .html file (or a Claude.ai artifact) plus sizing guidance for social images.
license: MIT
metadata:
  author: Watson Saintsulne
  version: "1.0.0"
---

# Visual Explainer

Build a beautiful single-file HTML page or infographic that explains one idea through one real-world analogy. The secret: find the analogy FIRST, map every part of the idea onto it, then design around that map.

## When to use this skill

Use it when the user wants a concept, framework, process, system or comparison explained visually. Typical asks: "explain this visually", "make an infographic about X", "turn this framework into a graphic", "build a concept page", "visual explainer for my newsletter".

Do not use it for data charts with real numbers (build a proper chart instead), for slide decks, or for full multi-page websites.

## Two formats, one method

| Format | What it is | Best for |
|---|---|---|
| **Graphic** | One fixed-size canvas, under 50 words of text, screenshot-ready | Social posts, carousels, thumbnails |
| **Page** | A scrolling page with 3 to 6 sections, still one file | Newsletters, lead magnets, concept breakdowns, landing pages |

Ask which one the user wants. If they do not know: a social post means Graphic, anything to read or share as a link means Page.

## Step 1: Get the raw material

Ask the user, in one short message, for:
1. The idea, framework or process (or paste notes, a transcript or a document and extract it yourself).
2. Who will see it (audience) and where it will live (LinkedIn, Instagram, a website, an email).
3. Their brand colors and fonts, if they have any. If not, you will offer three built-in looks in Step 4.

Do not ask more than these three things up front. Make a reasonable guess for anything else and say what you assumed.

## Step 2: Find the analogy

The analogy makes or breaks the page. Search these families for the best fit:

| Family | Examples | Good for |
|---|---|---|
| Everyday life | Kitchen, closet, mailbox, filing cabinet, remote control | Organization, storage, interfaces |
| Jobs and roles | Receptionist, translator, librarian, air traffic controller | Routing, filtering, managing |
| Construction | Blueprint, foundation, scaffolding, plumbing | Architecture, infrastructure |
| Cooking | Recipe, ingredients, oven, mise en place | Processes, combining inputs |
| Sports | Playbook, coach, referee, relay race | Strategy, teamwork, handoffs |
| Gaming | Skill tree, inventory, quest log, power-ups | Progression, upgrades |
| Nature | Root system, beehive, food chain, seasons | Networks, cycles, hierarchies |
| Travel | Airport, GPS, road trip, train map | Routes, journeys, connections |

Pick the analogy by these tests:
- It clicks in under 3 seconds.
- A 10-year-old would get it.
- It maps to at least 3 parts of the idea.
- It is fresh. Avoid "it's like a brain" for AI and "it's like a tree" for everything.
- It is universal. No references only some people know.

### Analogy discipline

- **One analogy per concept.** Never mix a kitchen with a sports field on the same canvas.
- **The analogy explains, then the real names return.** Introduce the idea through the analogy, then label each part with its real name so the viewer leaves knowing the actual vocabulary. Never let the metaphor replace the noun. "The conductor keeps the orchestra in time" is the bridge; "the scheduler runs each job at its set time" is the destination. Show both.
- If a part of the idea does not map cleanly, the analogy is wrong. Pick another one. Do not stretch.
- If the idea is too big for one analogy, split it into several graphics, each with its own.

## Step 3: Map it, then show the plan

Fill this table before writing any code:

| Real concept | Analogy equivalent | What to draw | Why it fits |
|---|---|---|---|
| Part 1 | ... | ... | ... |
| Part 2 | ... | ... | ... |
| Part 3 | ... | ... | ... |

Then pick a layout:

| Layout | Structure | Best for |
|---|---|---|
| Split panel | Two halves | Real thing vs analogy, comparisons |
| Circular flow | Elements around a circle | Cycles, feedback loops |
| Stacked steps | Vertical stack | Sequences, funnels, hierarchies |
| Grid | 2x2 or 3x3 cards | Categories, feature breakdowns |
| Before and after | Old left, new right | Transformations |
| Pyramid | Layers from a base | Priorities, foundations |
| Hub and spoke | Center with branches | One-to-many, ecosystems |
| Timeline | Left to right | Evolution, step-by-step |

For a Page, also write the section plan in one line each, for example:
`Section 1: "What it is" -> analogy hero + 3 key points`
`Section 2: "How it works" -> 4-step flow with arrows`
Show the map and plan to the user and get a yes (or an edit) before building. If the user said "just make it", build first and show the map afterwards.

## Step 4: Pick the look

If the user gave brand colors or fonts, use them exactly. Check contrast (see the checklist below) and adjust only text colors if something fails.

If not, offer these three built-in looks and recommend one. Each is defined here in full.

### Look A: Editorial
Warm, thoughtful, magazine feel. One accent.
- Background `#FBF8F2`, surface `#FFFFFF`, border `#E6DFD2`
- Ink (text) `#1C2733`, secondary text `#566170`
- Accent `#1F6F6A` (deep teal), accent soft `#DCEDEB`
- Headings: Fraunces (600). Body: Inter (400, 500). Labels: Inter 600 uppercase, small.
- `<link href="https://fonts.googleapis.com/css2?family=Fraunces:wght@500;600;700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">`

### Look B: Bold
High contrast, loud, built to stop a scroll.
- Background `#FFFFFF`, ink `#0B0B0B`, dark panels `#0B0B0B`
- Accent `#2B4BFF` (electric blue), highlight `#FFD60A` (used for one callout only)
- Headings: Archivo Black. Body: Archivo (400, 600).
- Thick 3px ink borders, hard offset shadows (`4px 4px 0 #0B0B0B`), square corners.
- `<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;600&family=Archivo+Black&display=swap" rel="stylesheet">`

### Look C: Calm
Soft, quiet, spacious. Good for wellness, coaching and education.
- Background `#F3F5F1`, surface `#FFFFFF`, border `#DCE3DC`
- Ink `#2C3A39`, secondary text `#5F6F6C`
- Accent `#5E8C7A` (sage), second accent `#9DB4CC` (soft blue, fills only)
- Headings: Lora (600). Body: Nunito Sans (400, 600).
- Large radius (16px), generous padding, no hard shadows.
- `<link href="https://fonts.googleapis.com/css2?family=Lora:wght@500;600;700&family=Nunito+Sans:wght@400;600&display=swap" rel="stylesheet">`

Always set a system-font fallback stack (`Georgia, serif` for headings, `system-ui, sans-serif` for body) so the page still looks right offline.

## Step 5: Build the HTML

Write ONE self-contained file. Name it `<topic-slug>-visual.html`.

Rules for the file:
- All CSS inline in a `<style>` block. Google Fonts is the only allowed external request.
- No frameworks, no build step. It must work when double-clicked.
- No JavaScript needed to read the content. JS only for optional touches (fade-in, smooth scroll).
- Define colors as CSS variables on `:root` so the user can retheme in seconds.
- Responsive: grids collapse to one column under 700px, text never clips.
- Semantic HTML (`header`, `main`, `section`), real `<title>`, alt text on any image.
- Keep the file under 500 KB.

### Components you can use
Stat cards (big number plus label), section cards (icon, title, one line), comparison grid, numbered flow steps with connecting lines, callout box with an accent left border, quote block, timeline, simple progress bars, pill badges, tables with striped rows.

Draw analogy visuals with inline SVG or CSS shapes. Be specific: "a kitchen counter with three bowls", not "cooking stuff". Use simple geometric shapes, not clip art. Use emoji only as sparing accents, never as the main visual.

### The key insight callout
Every explainer gets ONE highlighted box that states the takeaway in a single sentence. This is the line people screenshot.

## Rules for the content

- One concept per graphic. Too big means split it.
- Graphic: maximum 50 words of text on the whole canvas. Less is better.
- Page: maximum 50 words of intro before each visual. Let the visual carry the story.
- Every section needs a visual element, not only text.
- The graphic should still make sense if the viewer reads no text.
- Real names return: each analogy part is labeled with its real name too.

## Social image sizes

| Where | Size (pixels) |
|---|---|
| LinkedIn post or carousel slide | 1080 x 1350 |
| Instagram feed post or carousel slide | 1080 x 1350 |
| Square post (any platform) | 1080 x 1080 |
| YouTube thumbnail or 16:9 slide | 1280 x 720 |
| Tall infographic | 1080 x 1920 |

For a Graphic, set the page body to the exact pixel size with `overflow: hidden` so a screenshot crops cleanly. Keep important content 60px away from every edge (platforms crop and overlay buttons).

To get an image out of the HTML:
- **In Claude Code or Cowork** with a browser tool or Playwright available: open the file at the exact size and take a screenshot. Offer this, and install nothing without asking first.
- **In Claude.ai**: publish the HTML as an artifact, then tell the user to open it and take a screenshot (Cmd+Shift+4 on a Mac, Windows+Shift+S on Windows). Give them the exact pixel size so they can set their browser window or crop correctly.

## Delivering

- **Claude.ai:** create the page as an artifact so the user sees it right away.
- **Claude Cowork or Claude Code:** save the .html to the user's working folder and give a clickable link or the full path in plain words.

Then ask: "How does it look? I can switch the look, swap an element, add a section or change any wording." Common tweaks: change accent color, switch between the three looks, cut words, swap the layout, resize for another platform.

## Quality checklist (run before delivering)

- [ ] One analogy only, and every part of the idea maps to it.
- [ ] Real names appear next to the analogy parts.
- [ ] Text meets contrast: body text at least 4.5:1 against its background, large text at least 3:1. Never light gray on cream, never accent-colored small text on a tinted fill.
- [ ] Nothing looks like generic AI output: no purple-to-blue gradients, no wall of emoji, no identical cards with a glowing border, no stock "lightbulb and rocket" icons.
- [ ] Word count is within the limit.
- [ ] The file opens by double-click with no server.
- [ ] It reads correctly at phone width (375px).
- [ ] The key insight callout is present and is one sentence.
- [ ] Fonts have fallbacks.

## Example asks

- "Explain how an email newsletter funnel works, visually."
- "Make a LinkedIn infographic about why small teams need written processes."
- "Visual explainer for my 5-step onboarding framework, Calm look."
- "Turn these notes into a concept page I can send clients."
