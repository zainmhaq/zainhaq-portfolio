# Portfolio — zainmhaq.com

Personal portfolio site for Zain Haq: documentation, content strategy, and knowledge systems. Built with Astro, deployed to GitHub Pages.

Writing samples are Markdown files rendered as native HTML pages (docs-as-code), with PDF downloads and machine-readable twins for AI agents (`/llms.txt`, `/llms-full.txt`, and a `.md` version of each sample, case study, and area page, linked from the page's `<head>`).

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
   pdf: your-filename.pdf          # must exist in public/samples/
   order: 1                        # sort position
   ---

   Your Markdown content here...
   ```

2. Drop the matching PDF into `public/samples/`.
3. Commit and push. The GitHub Action handles the rest.

Each sample automatically gets: an HTML page at `/work/<filename>/`, a raw Markdown route at `/work/<filename>.md`, a row in the home page sample list, and entries in `llms.txt`, `llms-full.txt`, and `sitemap.xml`.

## Update the Doc Health case study

Edit `src/content/projects/doc-health.md`. The page, its Markdown copy, and the `llms.txt` entries update from that file.

This repository is public. Don't add internal system names, results, or real guide content to it.

## Add or update an area of work

Each area page lists the projects, documents, and experience that relate to one group of roles, so you can link to it from an application. Edit `src/data/fields.ts`. The page at `/fields/<slug>/`, its Markdown copy, the home page row, the sitemap, and `llms.txt` update from that file. List only work you've done.

## Local development

```bash
npm install
npm run dev
```

## Regenerate the favicon and link-preview image

Two Python scripts build the site's generated images. They're for local development only; the deploy doesn't run them, so commit their output.

- `scripts/favicon/build.py` writes `public/favicon.svg`, `public/favicon.ico` (16, 32, and 48 px), and `public/apple-touch-icon.png` (180 px). Its fit and hints are reviewed design decisions, so a normal run reproduces the same files. Run it with `--search` to re-fit the mark after a font update; it stops with an error if its hints no longer match the outlines.
- `scripts/og-image/build.py` writes `public/og-image.png`, the 1200 x 630 px image LinkedIn, Slack, and other apps show when someone shares a link to the site. Rerun it if the tagline changes.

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
src/data/fields.ts     <- areas of work: roles and evidence
src/content.config.ts  <- content collection schemas
src/pages/index.astro  <- home page
src/pages/work/        <- sample and case study pages + raw Markdown routes
src/pages/fields/      <- area page template
src/pages/llms.txt.ts  <- llms.txt for AI agents
src/components/        <- nav, footer, home page bars
src/fonts/             <- web fonts and their license
src/styles/global.css  <- design system (light/dark themes)
scripts/               <- favicon and link-preview image generators (Python, dev only)
public/samples/        <- PDF versions of samples
```

## Design notes

The design follows the International Typographic Style: a fixed grid, asymmetric layout, one sans serif, and content before decoration. The five bars on the home page take their cue from The Designers Republic.

- Type: one family in two weights. Heros Web is a Latin subset of TeX Gyre Heros, the GUST e-foundry's free counterpart to Helvetica (GUST Font License, in `src/fonts/`). `scripts/fonts/build.py` makes the subset. Atkinson Hyperlegible Mono sets code, because it separates similar characters such as `0` and `O`.
- Color: black on white, with no accent color. The only color is in the portrait. The dark theme is light gray on charcoal; it follows the system setting and can be toggled.
- Layout: twelve columns of 64 px with 32 px between them, so at full width the main edges fall on 96 px intervals. Labels take three columns and content takes nine. Inside the content, lists and facts break on the same columns. Running text is six columns wide, about 65 characters. The proportions are whole numbers of columns; don't add golden-ratio sizes, because research finds no consistent preference for them.
- Bars: one for each document on the home page, in the order listed, with length in proportion to word count. The ends are cut at 45 degrees. Don't repeat them elsewhere as decoration.
- Copy: dry and factual. State what was done and with what result. Avoid slogans, rhetorical questions, and commentary on job titles. Every claim must trace to the resume, a sample, or Doc Health. Don't name employers or a location, except for one mention of Amazon in the Doc Health note.
- Avoid the current defaults of generated pages: accent colors on cream or near-black, rules between every row, rounded cards, gradients, icon rows, small uppercase labels, numbered sections, middle dots in titles, arrows in links, invented product screenshots, captions that explain the design, and scroll animations.
- Code blocks use the `github-light-high-contrast` and `github-dark-default` Shiki themes. Wide tables are wrapped in a focusable region (a small rehype plugin in `astro.config.mjs`) so they can be scrolled with a keyboard.
- The favicon is "zh" in Atkinson Hyperlegible Next, fitted to a 16 px grid.
- `src/pages/404.astro` is the page GitHub Pages shows for any address that doesn't exist.
- No JavaScript frameworks, no analytics, no cookies. A print stylesheet lets reviewers print samples to mark up.
