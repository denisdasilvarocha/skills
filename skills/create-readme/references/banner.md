# Banner and Logo

Hand-write SVGs; no external tools.

- Paths: `.github/assets/banner-light.svg`, `banner-dark.svg`, `logo-light.svg`, `logo-dark.svg`.
- Sizes: banner `viewBox="0 0 1280 320"`, logo `viewBox="0 0 256 256"`.
- Fit the project: name, tagline, a simple motif from its domain; colors from existing branding, docs, or site CSS, else ask.
- GitHub renders SVG as `<img>`: no scripts, external fonts, or linked images. Use a system font stack or shapes.
- Light variant: dark text on light/transparent; dark variant: light text. Check contrast on both GitHub themes.
- Preview: render to PNG (`rsvg-convert` or `qlmanage -t`) when available and inspect it before finishing.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 320">
  <rect width="1280" height="320" rx="24" fill="#0d1117"/>
  <text x="640" y="170" text-anchor="middle" font-family="-apple-system, Segoe UI, Helvetica, Arial, sans-serif" font-size="96" font-weight="700" fill="#f0f6fc">mdconv</text>
  <text x="640" y="230" text-anchor="middle" font-family="-apple-system, Segoe UI, Helvetica, Arial, sans-serif" font-size="32" fill="#8b949e">Convert Markdown to anything</text>
</svg>
```

Embed at the top of the README:

```html
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/assets/banner-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset=".github/assets/banner-light.svg">
    <img alt="NAME: TAGLINE" src=".github/assets/banner-light.svg" width="100%">
  </picture>
</p>
```

Logo: same `<picture>` with `width="128"`, above the `# Name` heading.
