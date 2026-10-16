# Portfolio — zainmhaq.com

Personal portfolio site for Zain Haq, technical writer. Built with Astro, deployed to GitHub Pages.

Writing samples are Markdown files rendered as native HTML pages (docs-as-code), with PDF downloads and machine-readable twins for AI agents (`/llms.txt`, `/llms-full.txt`, and a raw `.md` route per sample).

## Add or update a writing sample

1. Create or edit a Markdown file in `src/content/samples/`. The frontmatter drives everything:

   ```yaml
   ---
   title: Your sample title
   summary: One-sentence description shown in the sample list and in llms.txt.
   docType: API documentation
   audience: Developers
   purpose: What the document does, shown as the page lede.
   note: Disclosure note (e.g., fictional product names).
   highlights:
     - What a reviewer should look for in this sample
   pdf: your-filename.pdf          # must exist in public/samples/
   order: 1                        # sort position
   ---

   Your Markdown content here...
   ```

2. Drop the matching PDF into `public/samples/`.
3. Commit and push. The GitHub Action handles the rest.

Each sample automatically gets: an HTML page at `/work/<filename>/`, a raw Markdown route at `/work/<filename>.md`, a row in the home page sample list, and entries in `llms.txt`, `llms-full.txt`, and `sitemap.xml`.

## Local development

```bash
npm install
npm run dev
```

## Regenerate the favicon and link-preview image

Two Python scripts build the site's generated images from the Atkinson Hyperlegible Next outlines in `node_modules`. They're for local development only; the deploy doesn't run them, so commit their output.

- `scripts/favicon/build.py` writes `public/favicon.svg`, `public/favicon.ico` (16, 32, and 48 px), and `public/apple-touch-icon.png` (180 px). Its fit and hints are reviewed design decisions, so a normal run reproduces the same files. Run it with `--search` to re-fit the mark after a font update; it stops with an error if its hints no longer match the outlines.
- `scripts/og-image/build.py` writes `public/og-image.png`, the 1200 x 630 px image LinkedIn, Slack, and other apps show when someone shares a link to the site. Rerun it if your name or role changes.

```bash
python3 -m venv .venv-scripts
.venv-scripts/bin/pip install -r scripts/requirements.txt
.venv-scripts/bin/python scripts/favicon/build.py
.venv-scripts/bin/python scripts/og-image/build.py
```

## Deploy

Push to `main`. The GitHub Action at `.github/workflows/deploy.yml` builds and deploys to GitHub Pages automatically.

## Project structure

```
src/content/samples/   <- writing samples (Markdown + frontmatter)
src/content.config.ts  <- content collection schema
src/pages/index.astro  <- home page
src/pages/work/        <- sample page template + raw Markdown route
src/pages/llms.txt.ts  <- llms.txt for AI agents
src/components/        <- nav, footer, sample list row
src/styles/global.css  <- design system (light/dark themes)
scripts/               <- favicon and link-preview image generators (Python, dev only)
public/samples/        <- PDF versions of samples
```

## Design notes

The site is set like a technical manual, not a landing page. The goal is a design that reads as made, not generated, so it avoids the current AI-default looks (cream paper with a serif and a terracotta accent, mono uppercase eyebrows, numbered sections, rounded card grids, fade-in-on-scroll).

- Type: Atkinson Hyperlegible Next for everything, Atkinson Hyperlegible Mono for code only. Both are variable fonts, self-hosted via Fontsource. The Braille Institute commissioned the family for readers with low vision.
- Color: white paper, near-black ink, and one blue (`#2342b5`, the editor's blue pencil) for links, marks, and focus. Dark theme follows the system setting and can be toggled.
- Layout: Information Mapping. Each block has its label in a left rail and a full-width rule above it. Writing samples are a content inventory set as a real `<table>`, which collapses to a list on phones.
- Links look like links: blue and underlined. Visited samples change color so reviewers can see what they've read.
- No hover lifts, scroll animations, or decorative motion. A print stylesheet lets reviewers print samples to mark up.
- Code blocks use the `github-light-high-contrast` and `github-dark-default` Shiki themes, which keep every token at WCAG AA contrast (4.5:1) on the code-block backgrounds. Wide tables are wrapped in a focusable region (a small rehype plugin in `astro.config.mjs`) so they can be scrolled with a keyboard.
- `src/pages/404.astro` is the page GitHub Pages shows for any address that doesn't exist.
- Favicon: "zh" in Atkinson Hyperlegible Next at the headline weight, in ink, with no container. It's hinted to a 16 px grid so it stays sharp at 16, 32, and 48 px, and the SVG switches to light ink in dark mode. See [Regenerate the favicon and link-preview image](#regenerate-the-favicon-and-link-preview-image).
- No JavaScript frameworks, no analytics, no cookies.
