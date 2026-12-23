---
name: visual-function
description: General principles for making any visual actually work for the person looking at it - interfaces, slides, charts, diagrams, illustrations, 2D art, 3D scenes, and games. Covers contrast and legibility, overlap, stretching and distortion, alignment, style cohesion, scale and proportion, hierarchy, spacing, and clipping, plus a render-and-inspect loop to catch defects before delivering. Includes a dedicated game section (gameplay readability, HUD, sprites, level art, camera, hitbox-to-visual match). Use this skill whenever you are about to create, edit, or review anything people will look at - even if the user only says "make it look good", "build an app/screen/game", "draw", "design", "mockup", "make a chart", or "why does this look off" - and always for game visuals.
---

# Visual Function

A visual succeeds when the person using it can **see what they need to see, understand it fast, and do what they came to do**. Looking pretty is secondary. Most visual failures aren't taste failures, they're mechanical defects: text you can't read, things sitting on top of each other, squashed images, mismatched pieces. Those are checkable, so check them.

This applies to every visual medium and tool.

## Workflow

1. **Name the viewer and the job.** Who looks at this, on what device or surface and at what size, in what lighting or context, and what must they notice or do first? Write this down in one line before designing. Every later decision is tested against it.
2. **Fix the system before the pieces.** Pick the palette, type scale, spacing unit, line weight, corner shape, proportions, and rendering style once, then reuse them. Ad hoc values per element are the root cause of inconsistency.
3. **Build.**
4. **Render and look.** Don't trust the source. See the actual output at the real target size, on the smallest and largest surfaces it will appear on. If you truly can't render it, say so and walk the checklist below against what you made, being explicit about what is unverified.
5. **Run the defect pass** (below), fix, and look again. One pass is rarely enough.

Useful ways of looking: at full size, zoomed out far enough that detail disappears (squint test), in greyscale (does the hierarchy survive?), and in every theme or lighting variant that exists.

**Verify what the visual says about itself.** Captions, legends, subtitles, and specs ("one accent per icon", "even stroke weight", "color-coded by risk") are promises. Look at the render and confirm each one is true. A common silent failure: a style or rule you wrote never reaches the element you meant it for, so the visual quietly differs from its description.

**First renders are rarely right.** In practice the first render of a "finished" visual usually has a few defects the source didn't reveal, most often at the smallest size. Budget for at least one fix-and-rerender cycle.

## The defect checklist

Go through each of these on every visual. They are the most common ways a visual silently fails.

### 1. Contrast and legibility
Text, icons, and meaningful shapes must separate clearly from what is behind them. Similar hue *and* similar lightness is the classic failure (grey on slightly-lighter grey, blue on purple, text over a busy image).
- Targets: body text at least 4.5:1 contrast, large text and graphical components at least 3:1. Use the bundled calculator in `scripts/` to measure instead of guessing.
- Contrast is about **lightness difference**, not hue difference. Red on green can fail badly even though the hues differ. Test in greyscale: if the hierarchy disappears, contrast is too weak.
- Text on images or gradients: add a scrim, solid backing plate, or outline/shadow, and check the *worst* spot behind the text, not the average.
- Check every state and variant: default, emphasized, disabled, selected, error, placeholder, and each theme. Disabled can look dim but should still be discernible.
- Don't let color be the only carrier of meaning (add shape, label, or pattern) so color-blind viewers and greyscale reproduction still work.
- Size is part of legibility: thin weights, tiny sizes, and tight letter-spacing fail first on small surfaces. Size text for the viewing distance: a handheld screen, a desk monitor, and the back of a room need different minimums.

### 2. Overlap and collisions
Things must only overlap on purpose.
- Look for text running over other text, labels covering data, tooltips covering the thing they explain, icons colliding with borders, and elements stacked at the same position by default coordinates.
- Reserve space instead of hoping: use the medium's automatic layout (relative positioning, containers that grow, anchors) rather than hand-placed absolute positions, so content growth pushes neighbors instead of crashing into them.
- Test with the **longest** realistic text, the **largest** number, many items, and the smallest surface. Translated and user-generated content is usually longer than your placeholder.
- Intentional overlap (badges, layered cards, depth) should look deliberate: consistent offset, clear stacking order, and nothing important hidden.
- In 3D: watch for intersecting objects, flickering coplanar surfaces, and the camera clipping through walls.

### 3. Stretching and distortion
Anything resized must keep its shape.
- Preserve aspect ratio for images, icons, sprites, video, and logos. Crop or letterbox instead of squashing.
- Never non-uniformly scale text. Never stretch a gradient or pattern so it looks smeared.
- Raster art scaled up goes blurry; use vector or higher-resolution sources, or whole-number scaling for pixel art. Don't mix blurry and crisp assets.
- Check circles are circles and squares are squares in the real output; non-square pixels, odd canvas sizes, and width and height set independently are common causes.
- Stretchable frames and panels should stretch only in their intended regions, with corners intact.

### 4. Consistency and style cohesion
A set of visuals should look like one hand made them. Mismatch reads as "broken" or "cheap" even when each piece is fine alone.
- Keep these constant across a set: level of detail, line weight, corner radius, texture density, shading and light direction, color palette and saturation, perspective or camera angle, proportions, and rendering approach (flat vs. gradient vs. painterly vs. pixel vs. realistic).
- Don't mix icon families, outlined with filled icons, or flat illustration with photorealism unless it's an intentional contrast.
- Same role = same treatment: all primary actions look alike, all section headers share a style, all enemies of a class share a visual language.
- Define values once as named tokens and reuse them instead of retyping. When adding a new piece, compare it side by side with an existing one before accepting it.
- Pick a restrained system: roughly 1-2 typefaces, a small type scale, and a limited palette with defined roles (primary, accent, neutral, status).

### 5. Alignment and spacing
- Align to shared edges and a grid. Left edges, baselines, centers, and gutters should line up; near-misses (a hair's-breadth offset) look like mistakes, while clearly different positions look deliberate.
- Use a spacing scale (multiples of one base unit) and apply it consistently. Related items sit closer than unrelated ones (proximity groups things).
- Center by optical center when needed: icons beside text, play-triangles in circles, and uneven shapes may need nudging.
- Equal padding on all sides of a container unless there's a reason. Check text isn't jammed against a border, and that backing plates are fitted to their content with even padding.
- Lists, rows, and columns: consistent heights and gaps, numbers right-aligned or decimal-aligned in tables, running text left-aligned (in left-to-right languages).

### 6. Scale and proportion
- Relative sizes must make sense in the world of the visual: a door fits a person, a button fits a fingertip, a coin is smaller than a house, a hand matches a handle.
- Pick one unit of measure (a base grid, a pixels-per-meter ratio, a character height) and size everything against it.
- Anatomy and object proportions: heads, limbs, wheels, windows, furniture. Distortion is fine as a style only if applied consistently.
- Type scale: sizes should step clearly, not by barely perceptible amounts; icon size matches adjacent text size.
- In charts, scale honestly: axes start where they should, comparable bars share a scale, and areas and volumes don't exaggerate.

### 7. Hierarchy and focus
- One thing should win the first glance. Size, contrast, color, position, and whitespace decide it. If everything is bold, nothing is.
- Aim for three levels at most on most surfaces: primary, secondary, tertiary.
- Reading order should follow the intended task order, adjusted for visual weight.
- Remove decoration that doesn't serve the viewer's job. Whitespace is a feature.

### 8. Clipping, cropping, and edges
- Nothing important cut off by a container, frame, safe area, or rounded corner. Check truncation: is the cut meaningful, and is the full content reachable?
- Keep margins from the edge of the canvas, slide, or screen. Content hugging the edge looks accidental and may be lost in print or on displays that crop their borders.
- Where content scrolls or pans: no unintended sideways movement, and fixed elements don't hide content beneath them.

### 9. Adapting to size and context
- Check the smallest and largest realistic sizes, each orientation, and every theme or lighting mode that is supported.
- Fixed absolute sizes break; relative sizing with sensible minimums and maximums holds up.
- On small surfaces, **re-prioritize, don't just shrink or stack**: a grid that collapses to one item per row can push the headline numbers out of view (keep two across); a label column that takes 40% of a row leaves a bar chart with no bars (put the label above the bar); a wide table becomes cramped (fold secondary columns into a sub-line under the primary one).
- Don't let long words break mid-word; wrap at spaces and give text room.
- Missing assets (images, fonts) shouldn't wreck the layout: give fallbacks and reserved space.

### 10. Motion and feedback (when it moves or responds)
- Motion should explain a change (where something went, what changed), not decorate. Keep it brief and eased naturally.
- Every interactive element shows visible feedback for its states (hover or focus, pressed, disabled), and focus must be visible to people not using a pointer.
- Respect the viewer's motion-reduction preferences. Avoid flashing content.

## Review output

When reviewing or finishing a visual, report concisely: what you checked, which defects you found and fixed, and anything you could not verify (e.g., "not checked at the smallest size"). Don't claim "looks great" for something you haven't rendered.

## Common failure patterns to catch quickly

- Light grey text on white, or white text on a pastel
- Default sizes that were never tuned (everything the same size, everything the same weight)
- A long label that overflows its box and covers the neighbor
- Images squashed to fill a fixed box
- Icons from three different sets, some outlined, some filled
- Items that are slightly out of alignment
- Everything centered, or everything crammed to one corner, with no spacing rhythm
- A giant hero element next to tiny, unreadable details
- Dark text on a dark theme because a hard-coded color wasn't swapped
- A caption or spec that says one thing while the render shows another
- Trusting that the source is right without ever rendering it

## Resources

- `scripts/`: a contrast calculator that returns the contrast ratio between two colors and whether it meets the targets above. Use it whenever you choose text/background pairs, instead of eyeballing.
- `references/game.md`: game-specific visual rules. **Read it whenever the visual is for a game** (sprites, tiles, HUD, menus, 3D scenes, effects, camera, level art), in addition to the checklist above.
- `references/tech-notes.md`: implementation-level tips for particular toolkits and formats (rendering and inspecting output, styling pitfalls, sizing conventions). Read it when you are actually building with those tools.
