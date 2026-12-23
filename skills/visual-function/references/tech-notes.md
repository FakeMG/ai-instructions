# Implementation Notes by Technology

Platform- and tool-specific tips that support the general principles in `SKILL.md`. Read the section matching the toolkit you are using. The principles still apply when the tool isn't listed.

## Contents
1. Rendering and inspecting output
2. Web (HTML/CSS)
3. Vector graphics (SVG)
4. Canvas and pixel rendering
5. Sizing conventions

## 1. Rendering and inspecting output

- For web pages and vector files, a headless-browser screenshot at the smallest and largest target viewports catches most problems. Playwright with Chromium usually works in the sandbox.
- Check sideways overflow programmatically: compare the document's `scrollWidth` with its `clientWidth` at each viewport width.
- Render in both light and dark color schemes if both are supported (e.g., Playwright's `color_scheme` option).
- For colors, measure contrast with `scripts/contrast.py` (`python scripts/contrast.py "#777" "#fff"`; it also accepts `r,g,b`).
- For a greyscale or thumbnail check, convert the screenshot with an image library (e.g., Pillow: `convert("L")`, then downscale) and view the result. Sample pixel lightness of key roles when you need numbers.

## 2. Web (HTML/CSS)

- Prefer flex/grid and relative units over absolute positioning, so content growth reflows instead of colliding.
- Images and video: `object-fit: cover` or `contain` to avoid squashing; set only one dimension or use `aspect-ratio`.
- Text wrapping: `overflow-wrap: break-word` wraps long words only when necessary; `overflow-wrap: anywhere` and automatic hyphenation can split words in awkward places (e.g., "exclud-ing").
- Theming: define colors as variables on `:root` and override them under `@media (prefers-color-scheme: dark)`; give `body` an explicit background.
- Reduced motion: honor `@media (prefers-reduced-motion: reduce)`.
- Small-screen re-prioritizing: a `repeat(auto-fit, minmax(200px, 1fr))` grid collapses to one column on phones; add an explicit two-column rule below your breakpoint for KPI-style cards. Show a secondary table column as a muted sub-line inside the first cell and hide the column itself at narrow widths.
- Sticky or fixed headers need top padding or scroll margins so anchored content isn't hidden beneath them.

## 3. Vector graphics (SVG)

- Use a consistent `viewBox` (e.g., 24x24) for a whole icon set, a shared stroke width, and `stroke-linecap` / `stroke-linejoin: round` if the style calls for it. Keep a small padding inside the viewBox.
- Keep `preserveAspectRatio` at its default unless you have a reason; non-uniform scaling distorts shapes.
- **Styling inside `<symbol>`/`<use>`:** rules whose selectors depend on an ancestor of the `<use>` (e.g., `svg.icon .accent`) do not reach elements inside the cloned symbol, because the original element lives in a different place in the document. Use a plain class selector (`.accent { stroke: var(--accent); }`), or rely on inherited properties such as `currentColor` and CSS variables. Always confirm the accent actually renders.
- Check icons at their smallest real size (e.g., 16px). Details that read at 48px often merge into a blob at 16px; simplify them.
- Draw complex repeating shapes (gear teeth, ticks) from a computed path rather than by eye, so they stay even.
- Text in SVG: set font fallbacks, and make sure labels don't depend on a font that won't be present.

## 4. Canvas and pixel rendering

- Set the internal canvas to a low fixed resolution and scale the displayed element by a **whole-number** factor; use `image-rendering: pixelated` (and `crisp-edges` as a fallback) so pixels stay sharp.
- Canvas `fillText` is anti-aliased and looks soft next to crisp pixel sprites. For pixel-art UI, draw text from a bitmap font (a 5x7 grid is enough for digits and a few labels) at the same pixel size as the art.
- Snap draw positions to whole pixels (`x | 0`) to avoid shimmer and seams.
- Measure text or glyph widths when fitting backing plates, rather than guessing widths.
- Sprites defined as string maps are an easy way to keep pixel art consistent and reviewable in code.

## 5. Sizing conventions

Concrete numbers that support the general guidance, for screen interfaces:
- Touch targets: at least 44x44 CSS px (iOS guidance) or 48x48 dp (Android guidance).
- Body text on screens: about 16px or larger. "Large text" for contrast purposes is roughly 24px, or 18.5px bold.
- Type steps: avoid near-identical sizes such as 15/16/17px; use clearly distinct steps.
- Spacing scale: multiples of 4 or 8 px (e.g., 4/8/16/24/32).
- Animation durations for interface transitions: roughly 100-300 ms.
- Safe margins for TV and mobile-notch displays: roughly 5-10% inset.
