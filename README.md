# rudraasthana.github.io

Personal website and plain-text archive built with Jekyll 4.4 and deployed to GitHub Pages via GitHub Actions.

---

## 1. Architecture & Repository Layout

```text
rudraasthana.github.io/
├── _config.yml                 # Site metadata, collections (works, books), Kramdown settings
├── _layouts/
│   ├── default.html            # Base HTML shell, nav bar, theme toggle, footer
│   ├── post.html               # Essays, guides, and typeset posts (Tufte margin layout)
│   ├── work.html               # Design, script, video, and typesetting case studies
│   └── book.html               # Dedicated reading page with linked essays & notes
├── _includes/
│   ├── marginnote.html         # Zero-JS Tufte-style margin note toggle
│   └── embed.html              # Unified embeds (Figma, R2 video, YouTube, terminal)
├── _posts/
│   ├── blog/                   # Essays, reflections, poetry (categories: [blog])
│   ├── guide/                  # Technical manuals & notes (categories: [guide])
│   └── typeset/                # Typeset documents & PDFs (categories: [typeset])
├── _works/                     # Showcase collection (/works/:name/)
├── _books/                     # Reading collection (/reading/:name/)
├── assets/
│   ├── fonts/                  # 7 self-hosted WOFF2 files (Inter, JetBrains Mono, Math)
│   ├── img/                    # Compressed .webp thumbnails & figures
│   └── pdf/                    # Small PDFs (< 5 MB)
├── index.html                  # 3-column front page (Writing, Works/About, Typeset/Reading/Links)
├── works.html                  # Filterable compact card catalog (/works/)
├── reading.html                # Filterable reading cards with inline links (/reading/)
├── styles.css                  # Complete monochrome Chalk/Graphite design system
├── favicon.svg                 # Site favicon
├── Gemfile / Gemfile.lock      # Ruby/Jekyll dependencies (includes x86_64-linux for CI)
└── .gitignore                  # Ignores _site/, .jekyll-cache/, vendor/
```

---

## 2. Design System & Typography

No external font CDNs are used. Every font is served locally from `assets/fonts/` (7 `.woff2` files total):

| Role                              | Font                                                 | Files in `assets/fonts/`                            |
| :-------------------------------- | :--------------------------------------------------- | :-------------------------------------------------- |
| Headings, body, UI, tables        | **Inter** (Variable, `cv02`, `cv03`, `cv04`, `cv11`) | `InterVariable.woff2`, `InterVariable-Italic.woff2` |
| Code, dates, specs, tags, indices | **JetBrains Mono**                                   | `JetBrainsMono-Regular/Medium/Bold/Italic.woff2`    |
| Native HTML `<math>` formulas     | **TeX Gyre Bonum Math**                              | `texgyrebonum-math.woff2`                           |

### Color Tokens (Chalk & Graphite)

Defined in `styles.css` under `:root` (light) and `[data-theme="dark"]` (dark):

- **Light (Chalk):** `--bg: #f5f5f2`, `--surface: #ecece7`, `--ink: #222220`, `--ink-muted: #5e5e59`
- **Dark (Graphite):** `--bg: #161615`, `--surface: #1e1e1c`, `--ink: #e2e2dc`, `--ink-muted: #999990`

---

## 3. Local Development Workflow (Windows / PowerShell)

### Start Local Preview Server

Always run inside `C:\Users\01cri\Projects\rudraasthana.github.io`:

```powershell
bundle exec jekyll serve --livereload --open-url
```

- Opens at `http://127.0.0.1:4000` with live reload.
- **Important:** Restart the server (`Ctrl + C`, then rerun) whenever you edit `_config.yml` or add a new collection.
- To preview unpublished drafts inside `_drafts/`, append `--drafts`.
- If LiveReload stops detecting file edits on Windows, append `--force_polling`.

### Check Strict Build Before Pushing

```powershell
$env:JEKYLL_ENV = "production"
bundle exec jekyll build --strict_front_matter
Remove-Item Env:JEKYLL_ENV
```

### Daily Git & GitHub CLI (`gh`) Cycle

```powershell
git pull origin main
# ... make edits ...
git status
git add -A
git commit -m "Describe your change"
git push origin main
gh run watch
```

If a GitHub Actions deployment fails:

```powershell
gh run list --limit 5
gh run view --log-failed
```

For large redesign experiments, work on a separate branch:

```powershell
git checkout -b feature/name
git add -A && git commit -m "Work in progress"
git push -u origin feature/name
gh pr create --fill
gh pr merge --squash --delete-branch
git pull origin main
```

---

## 4. Authoring Content (Copy-Paste Schemas)

### A. Essays, Guides & Typeset Posts (`_posts/<folder>/YYYY-MM-DD-slug.md`)

- Place in `_posts/blog/`, `_posts/guide/`, or `_posts/typeset/`.
- Add `book: <slug>` (or `books: [slug-one, slug-two]`) to automatically inject a backlink into that book's card on `/reading/` and its dedicated page at `/reading/<slug>/`.

```yaml
---
title: "Essay Title"
subtitle: "Optional short deck shown in sidebars and headers"
date: 2026-12-23
categories: [blog] # blog | guide | typeset
book: leviathan # optional: links to _books/leviathan.md
---
```

### B. Works Showcase (`_works/slug.md`)

Every file renders on `/works/` and gets its own page at `/works/slug/`. Set `featured: true` to display it in `Selected Works` on the front page.

```yaml
---
title: "Project Title"
subtitle: "Concise subtitle"
category: "Design" # Design | Typesetting | Scripts | Video | Web & Editorial
date: 2026-12-23
stack: "Figma / CSS"
featured: true
format: landscape # optional: landscape (default 16:10) | a4 | square
thumbnail: "/assets/img/example.webp"
summary: "One-sentence summary shown inside the compact card."
repo_url: "https://github.com/RudraAsthana/repo"
pdf_file: "/assets/pdf/example.pdf"
figma_url: "https://www.figma.com/file/..."
specs:
  - label: "Tool"
    value: "XeLaTeX"
  - label: "Output"
    value: "A4 PDF"
---
```

### C. Books & Reading Ledger (`_books/slug.md`)

Every file renders as a compact card on `/reading/`. A card's title automatically becomes clickable (and opens `/reading/slug/`) once you add **body notes**, a **`links:` list**, or a **blog post backlink** referencing its slug.

```yaml
---
title: "Leviathan"
author: "Thomas Hobbes"
year: 2026
category: "Political Philosophy"
status: "Read" # Read | In Progress | Reference
edition: "Oxford World's Classics"
note: "One-sentence summary shown on the card."
links:
  - label: "Essay on Substack"
    kind: "Substack" # Substack | PDF | Notes | Video | Link
    url: "https://rudraasthana.substack.com/p/example"
    note: "Optional context shown on the book page."
---
Optional Markdown notes, quotes, and margin annotations render below the linked material grid.
```

### D. Reusable Includes

**Tufte-Style Margin Note:**

```liquid
Main sentence.{% include marginnote.html id="1" text="Citation or aside. Supports *Markdown*." %}
```

**Figma Embed:**

```liquid
{% include embed.html type="figma" url="https://www.figma.com/file/..." fig="FIG. 01" caption="Interactive canvas." %}
```

**Self-Hosted Video (Cloudflare R2 MP4):**

```liquid
{% include embed.html type="video" url="https://your-r2-domain/demo.mp4" poster="/assets/img/demo.webp" fig="FIG. 02" caption="Screen recording." %}
```

**YouTube (Privacy-Enhanced):**

```liquid
{% include embed.html type="youtube" id="VIDEO_ID" fig="FIG. 02" caption="Video essay." %}
```

**Terminal Output Block:**

```liquid
{% capture term_out %}
DATE        TASK       TIME
2026-12-23  Typeset    60m
{% endcapture %}

{% include embed.html type="terminal" cmd="./log.sh" lang="BASH" output=term_out fig="FIG. 03" caption="Sample output." %}
```

---

## 5. External Media Hosting (Keep the Repo Fast)

GitHub Pages enforces a 100 MB per-file limit. Store heavy assets outside Git:

- **Thumbnails & Figures (`assets/img/`):** Export as `.webp` (max width `1600px`, quality `82`, aim for `< 200 KB` each).
- **Videos:** Host `.mp4` files on **Cloudflare R2** (10 GB free, zero egress fees) or use privacy-enhanced `youtube-nocookie.com` embeds.
- **Figma Designs:** Save a lightweight `.webp` crop locally for the `/works/` card thumbnail; embed the live Figma canvas inside the project page via `embed.html`.
- **PDFs:** Place files `< 5 MB` in `assets/pdf/`. Put larger PDFs on Cloudflare R2 and link the public URL.

---

## 6. Roadmap: From Test Data to Launch-Ready Website

### Step 1 — Replace Test Files Gradually

Keep the `test-*` files while building out real entries so you can compare formatting side by side. Prioritize in this order:

1. **3–4 real works** in `_works/` (with `.webp` thumbnails and `featured: true` on your strongest items).
2. **Your real reading entries** in `_books/` (link any Substack essays, PDFs, or notes you have already written).
3. **2–3 essays** in `_posts/blog/` (add `book: <slug>` front matter where applicable to trigger automatic backlinks).
4. **1–2 guides or typeset entries** in `_posts/guide/` and `_posts/typeset/`.

### Step 2 — Delete All `test-*` Placeholders in One Shot

Once your real entries are in place, remove every test file (leaves your real files untouched):

```powershell
Get-ChildItem _books, _works, _posts -Recurse -File -Filter "*test-*" | Remove-Item -Confirm
```

### Step 3 — Pre-Launch Audit

1. Update `_works/01-sample-specimen.md` (or remove it) so its summary matches the live Chalk/Graphite design.
2. Delete `_data/reading.yml` if it still exists (replaced by `_books/`).
3. Confirm `Gemfile.lock` includes `x86_64-linux` (`bundle lock --add-platform x86_64-linux`).
4. Run a strict production build locally (`bundle exec jekyll build --strict_front_matter`).
5. Push to `main` and watch `gh run watch` turn green.

### Step 4 — Live Verification Checklist

- Check `https://rudraasthana.github.io`, `/works/`, and `/reading/` in a private window (`Ctrl + Shift + R`).
- Open DevTools (`F12 > Network > Font`): confirm all 7 `.woff2` files load with HTTP `200` from `/assets/fonts/` and zero requests go to external font CDNs.
- Test Light/Dark theme persistence, category filters on `/works/` and `/reading/`, mobile layout (`390px`), Tufte margin note toggles, and external links.
