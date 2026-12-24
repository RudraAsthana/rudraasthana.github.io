---
title: "The Broadsheet Redesign"
subtitle: "Turning a minimalist digital garden into a printed monograph and specimen press"
catalog_id: "SPEC-001"
date: 2026-12-23
category: "Web & Editorial"
status: "In Production"
summary: "A ground-up aesthetic overhaul of rudraasthana.github.io built around archival paper physics, zero-bloat SVG grain textures, halftone press plates, and structured process dossiers."
repo_url: "https://github.com/RudraAsthana/rudraasthana.github.io"
specs:
  - label: "Engine"
    value: "Jekyll 4.4 + Liquid"
  - label: "Typography"
    value: "Playfair Display, EB Garamond, JetBrains Mono"
  - label: "Textures"
    value: "Inline SVG feTurbulence + CSS Halftone"
  - label: "Themes"
    value: "First Edition (Paper) & Microfilm (Dark)"
---

## I. Premise & Constraints

Most personal websites default to clean SaaS minimalism. The goal for this redesign was to make every essay, typeset PDF, and code build feel like an archival broadsheet or printed monograph, while keeping the page weight tiny and avoiding heavy raster texture images.

## II. Typographic & Material Decisions

Instead of pure white (`#FFFFFF`), the light edition uses warm rag paper (`#F3EDE2`) paired with charcoal ink (`#1A1816`) and oxblood rubrication (`#8B2620`). The dark edition shifts to a deep microfilm charcoal (`#141311`) so night reading stays gentle on the eyes.

> When you add a real screenshot to `assets/img/example.jpg`, you can embed it anywhere using the plate include below:
> `{% raw %}{% include plate.html src="/assets/img/example.jpg" fig="FIG. 01" caption="Grid anatomy." tech="Captured at 1440px" %}{% endraw %}`

## III. Build Pipeline & Next Iterations

Every future design, LaTeX background guide, or script gets its own file inside `_works/` with a `catalog_id`, spec table, and making-of post-mortem.
