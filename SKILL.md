---
name: islamicons
description: Search and extract open-source Islamic SVG icons (276 icons, MIT, Arabic/English metadata) from the @islamicons/svg npm package, properly framed at stroke-width 1.5 with accessibility hints. Use when building web pages, HTML tools, UIs, WordPress blocks, slides, or apps that need Islamic icons (mosque, quran, prayer, adhan, ramadan, zakat, hajj, halal, Arabic reading tools, أيقونة إسلامية، أيقونات SVG، رمز مسجد/مصحف/صلاة/رمضان).
license: MIT
compatibility: Requires Python 3.10+ (standard library only) and the @islamicons/svg npm package, installed in the project or in the skill folder.
---

# Islamicons

Queries the `@islamicons/svg` package (276 stroke SVG icons on a 24x24 grid with Arabic and English metadata across 15 categories). Reference overview: [references/islamicons.md](references/islamicons.md).

`<skill>` is this skill's directory. The script looks for `node_modules/@islamicons/svg` in the current folder and its parents, then in `<skill>` and its parents. If it is not found, install it, asking the user first when it would change their project:

- In an npm project: `npm install @islamicons/svg`
- Anywhere else, once for all projects: `npm install --no-save --prefix "<skill>" @islamicons/svg`

The package has no icon descriptions, so search covers names, titles and tags only. When it finds nothing, try a synonym or browse the categories before concluding that the icon does not exist.

## Steps

1. **Search by Arabic or English concept** (or browse categories when unsure):
   ```bash
   python <skill>/scripts/islamicons.py --search "quran"
   python <skill>/scripts/islamicons.py --search "أذكار"
   python <skill>/scripts/islamicons.py --categories
   python <skill>/scripts/islamicons.py --category prayer
   ```
2. **Fetch the icon SVG and metadata** (drawn at `stroke-width="1.5"`; `--stroke` rescales the drawing with the library's own `frame.js` formula):
   ```bash
   python <skill>/scripts/islamicons.py --get mosque
   python <skill>/scripts/islamicons.py --get mosque --only svg --size 20
   python <skill>/scripts/islamicons.py --get mosque --stroke 1.4 --size 16
   python <skill>/scripts/islamicons.py --get mosque --color "#1e3a5f" --only svg
   ```
   Pass `--json` on any command for structured output.
3. **Add accessibility attributes when embedding**:
   - Alongside visible text explaining the icon: add `aria-hidden="true"`.
   - Standalone (icon-only control or meaning): add `role="img"` and a concise `aria-label` in the interface language.

## Rules

- Do not edit the files of the npm package.
- Use `stroke-width="1.5"` (default of `--get`) at 20px+, and `--stroke 1.4` at 16px so inner gaps stay legible.
- Prefer `currentColor` for inline icons so theming and contrast adapt automatically.
- For JS/TS framework projects, prefer the upstream npm packages (`@islamicons/svg`, `@islamicons/react`, `@islamicons/svelte`, `@islamicons/vue`) instead of pasting dozens of SVGs by hand.
