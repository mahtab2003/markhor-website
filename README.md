# Markhor desktop website

Static site for [Markhor](https://github.com/mahtab2003/Markhor), the
macOS-inspired Rust desktop environment for Linux (X11) by NXTSDEV.
Desktop only — a future Markhor OS gets its own site.

## Build

```sh
npm install
npm run build     # python3 build.py, then Tailwind CSS v4 CLI -> assets/site.css
```

No server, no framework, no CDN. `build.py` writes plain HTML into the
repository root, so **GitHub Pages can serve the `dev` branch root
directly** (`.nojekyll` included). All links are relative, so it works
under a project subpath. Built HTML and `assets/site.css` are committed,
so Pages needs no build step.

## Design

Tailwind theme tokens are the desktop's own, from
`assets/themes/markhor-light.toml` / `markhor-dark.toml` in the Markhor
repo (documented at the top of `src/input.css`): colours, card/window/Dock/
widget radii, spacing scale, 0.72 surface alpha for frosted glass, traffic
lights, Inter. One deviation: light secondary text is darkened from
`#6e6e73` to `#5f5f66` for web contrast (5.82:1). Light and dark follow
`prefers-color-scheme`, with a toggle; the logo flips. No emoji; icons are
a Lucide subset (ISC). Screenshots are real scripted proof shots.

## Truth rules

No invented users, downloads, testimonials, dates or donation links.
The Donate page says links are not set up yet. Archives has no links for
unpublished builds. Known issues are listed on Releases.

## QA

`qa/` holds headless-Chromium screenshots at 1440 / 768 / 390, light and
dark. Internal links, alt text, no-emoji and contrast were checked.

## Licence

GPL-3.0 (see LICENSE). Markhor logo, wallpapers and screenshots are
GPL-3.0-or-later, © NXTSDEV. Lucide icons ISC. Tailwind CSS MIT (build
time only). Not affiliated with Apple Inc.
