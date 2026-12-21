# Portfolio — zainmhaq.com

Personal portfolio site for Zain Haq: writing, content strategy, and AI review tools. Built with Astro, deployed to GitHub Pages.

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

## Update the Doc Health case study

Edit `src/content/projects/doc-health.md`. The page, its Markdown copy, and the `llms.txt` entries update from that file. The illustration is `src/components/DocHealthFigure.astro` and uses made-up guides.

This repository is public. Don't add internal system names, results, or real guide content to it.

## Add or update a field page

Each field page shows the work that relates to one group of roles, so you can link to it from an application. Edit `src/data/fields.ts`. The page at `/fields/<slug>/`, the home page row, the sitemap, and `llms.txt` update from that file. List only work you've done, and use `background` to say where the experience comes from.

## Local development

```bash
npm install
npm run dev
```

## Regenerate the favicon and link-preview image

Two Python scripts build the site's generated images from the font outlines in `node_modules`. They're for local development only; the deploy doesn't run them, so commit their output.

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
src/content/projects/  <- case studies (Markdown + frontmatter)
src/data/fields.ts     <- field pages: roles, evidence, and background
src/content.config.ts  <- content collection schemas
src/pages/index.astro  <- home page
src/pages/work/        <- sample and case study pages + raw Markdown routes
src/pages/fields/      <- field page template
src/pages/llms.txt.ts  <- llms.txt for AI agents
src/components/        <- nav, footer, contact band, Doc Health illustration
src/styles/global.css  <- design system (light/dark themes)
scripts/               <- favicon and link-preview image generators (Python, dev only)
public/samples/        <- PDF versions of samples
```

## Design notes

The site presents Zain as someone who writes, organizes, and builds, not as one job title. The home page leads with what he does, shows a working illustration of Doc Health in the first section, and links to the field pages.

- Type: Besley for headings and quoted evidence. It's a Clarendon, a style made to pick out the important word on a page of text. Atkinson Hyperlegible Next sets everything else, and Atkinson Hyperlegible Mono sets code. All three are variable fonts, self-hosted through Fontsource.
- Color: pine (`#1d3b31`) comes from the portrait. Yellow (`#ffe45c`) is the highlighter. It marks quoted evidence, the main button, and the contact band. The dark theme follows the system setting and can be toggled.
- Layout: full-width bands of color with one centered column. Status is always written in words, never shown by color alone.
- Avoid: rounded card grids, icon rows, gradients, small uppercase labels above headings, numbered sections, and scroll animations. They make a site look generated.
- Copy: dry, professional, and understated. Plain sentences and specific facts, with no slogans, rhetorical questions, or grandstanding. Every claim must trace to the resume, a sample, or Doc Health.
- Code blocks use the `github-light-high-contrast` and `github-dark-default` Shiki themes. Wide tables are wrapped in a focusable region (a small rehype plugin in `astro.config.mjs`) so they can be scrolled with a keyboard.
- `src/pages/404.astro` is the page GitHub Pages shows for any address that doesn't exist.
- No JavaScript frameworks, no analytics, no cookies. A print stylesheet lets reviewers print samples to mark up.
