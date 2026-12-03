# Project site

This directory is the self-contained static site served by GitHub Pages. It includes the project overview, movement library, progression notes, recorded demonstration media, and the current rev14 article and supplement PDFs. It has no server-side runtime.

Preview it from the repository root:

```bash
python3 -m http.server 8000 --directory docs
```

The site files are stored as static HTML and assets; the original personal-site Astro source is not included. Update and review these static pages directly in this repository. Check relative links and the displayed article revision when changing them.

The videos and renders show recorded simulation outputs. The paper's result-to-code map and replay qualifications are in `../manuscript/REPRODUCTION.md`.
