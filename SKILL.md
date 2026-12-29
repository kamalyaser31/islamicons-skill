---
name: islamicons
description: Search and extract open-source Islamic SVG icons (276 icons, MIT, Arabic/English metadata) from a local islamicons clone or the @islamicons/svg npm package installed in the project, properly framed at stroke-width 1.5 with accessibility hints. Use when building web pages, HTML tools, UIs, WordPress blocks, slides, or apps that need Islamic icons (mosque, quran, prayer, adhan, ramadan, zakat, hajj, halal, Arabic reading tools, أيقونة إسلامية، أيقونات SVG، رمز مسجد/مصحف/صلاة/رمضان).
license: MIT
compatibility: Requires Python 3.10+ (standard library only) and either a local islamicons clone configured in config.local.ini or ISLAMICONS_DIR, or @islamicons/svg installed in the project.
---

# Islamicons

Queries the `islamicons` library (276 stroke SVG icons on a 24x24 grid with Arabic and English metadata across 15 categories). Reference overview: [references/islamicons.md](references/islamicons.md).

`<skill>` is this skill's directory. The script takes the icons from the first source it finds:

1. A clone of the repository, set by `--repo`, `ISLAMICONS_DIR`, or `<skill>/config.local.ini` (copied from `config.example.ini`).
2. `node_modules/@islamicons/svg` in the current folder or any parent. Run the script from the project folder to use it.

The npm package has no icon descriptions, so its search covers names, titles and tags only. When a search there finds nothing, try a synonym or browse the categories before concluding that the icon does not exist.

## Steps

1. **Search by Arabic or English concept** (or browse categories when unsure):
   ```bash
   python <skill>/scripts/islamicons.py --search "quran"
   python <skill>/scripts/islamicons.py --search "أذكار"
   python <skill>/scripts/islamicons.py --categories
   python <skill>/scripts/islamicons.py --category prayer
   ```
2. **Fetch the icon SVG and metadata** (automatically framed to display `stroke-width="1.5"` with `overflow="visible"` using the library's exact `frame.js` formula):
   ```bash
   python <skill>/scripts/islamicons.py --get mosque
   python <skill>/scripts/islamicons.py --get mosque --only svg --size 20
   python <skill>/scripts/islamicons.py --get mosque --stroke 1.4 --size 16
   python <skill>/scripts/islamicons.py --get mosque --color "#1e3a5f" --only svg
   ```
   Pass `--raw` only when you need the untouched `stroke-width="2"` source file; it needs the clone. Pass `--json` on any command for structured output.
3. **Add accessibility attributes when embedding**:
   - Alongside visible text explaining the icon: add `aria-hidden="true"`.
   - Standalone (icon-only control or meaning): add `role="img"` and a concise `aria-label` in the interface language.

## Rules

- Keep the `islamicons` clone and the npm package read-only.
- Use `stroke-width="1.5"` (default of `--get`) at 20px+, and `--stroke 1.4` at 16px so inner gaps stay legible.
- Prefer `currentColor` for inline icons so theming and contrast adapt automatically.
- For JS/TS framework projects, prefer the upstream npm packages (`@islamicons/svg`, `@islamicons/react`, `@islamicons/svelte`, `@islamicons/vue`) instead of pasting dozens of SVGs by hand.
