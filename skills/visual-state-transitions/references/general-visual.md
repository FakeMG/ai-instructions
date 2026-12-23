# General Visual Transition Guidelines

For websites, apps, dashboards, design systems, charts, slides, video, and motion graphics. For games, read `game-visual.md` instead.

## Contents
1. Duration defaults
2. Easing defaults
3. What to transition, and how
4. Layout and shape changes
5. Colour and theme changes
6. Content changes (text, numbers, images)
7. Data visualisation
8. Page, route, and modal transitions
9. Loading and empty states
10. Implementation snippets
11. Accessibility
12. Common mistakes

## 1. Duration defaults

| Change                                            | Duration          |
| ------------------------------------------------- | ----------------- |
| Micro feedback (hover, press, focus, toggle)      | 80–150 ms         |
| Small element (tooltip, dropdown, chip, checkbox) | 150–200 ms        |
| Medium element (card expand, drawer, tab content) | 200–350 ms        |
| Large or full-screen (modal, page, sheet)         | 300–500 ms        |
| Choreographed or onboarding sequences             | 500–1000 ms total |

Rules of thumb:
- Anything the user triggers directly and repeatedly stays under about 250 ms.
- Exits take roughly 60–75 % of the entrance time.
- Larger travel distance or larger area earns more time, but cap it. UI motion that exceeds about 500 ms starts to feel like waiting.
- Small elements moving short distances can go below 150 ms.

## 2. Easing defaults

| Situation                         | Curve                                              |
| --------------------------------- | -------------------------------------------------- |
| Element enters                    | ease-out, e.g. `cubic-bezier(0.0, 0.0, 0.2, 1)`    |
| Element exits                     | ease-in, e.g. `cubic-bezier(0.4, 0.0, 1, 1)`       |
| Element moves or resizes in place | ease-in-out, e.g. `cubic-bezier(0.4, 0.0, 0.2, 1)` |
| Progress, spinners, marquee       | linear                                             |
| Playful, draggable, or physical   | spring (stiffness 200–400, damping ratio 0.6–0.9)  |

Avoid default `ease` or `linear` on UI movement by habit. Pick on purpose.

## 3. What to transition, and how

- Prefer `transform` and `opacity` (compositor-friendly). Avoid animating `width`, `height`, `top`, `left`, `margin` where a transform can do the job.
- Transition **hover, focus, active, selected, disabled, expanded, and loading** states. These are the most frequently skipped.
- Combine opacity with a small transform (4–12 px translate or 0.96→1 scale) for entrances. Opacity alone feels flat. Large travel feels slow.
- **Crossfade** when one thing replaces another in the same place. Fade the incoming in while the outgoing fades out, with overlap, so there is no empty frame or double-exposure hold.
- **Morph** (shared-element transition) when the same object changes form, such as a thumbnail becoming a detail view. This keeps the viewer oriented.
- Do not animate `display: none` or mounting/unmounting directly. Keep the element present until the exit finishes, or use `@starting-style`, `transition-behavior: allow-discrete`, or an animation library's presence feature.

## 4. Layout and shape changes

When elements reflow, resize, or reorder:

- Use the **FLIP** technique: measure First, apply the Last layout, Invert with a transform back to the first position, then Play to identity. Libraries (Framer Motion `layout`, Vue `TransitionGroup`, View Transitions API) do this for you.
- Animate list insertions and removals: the new item grows or fades in while siblings slide to make room. Don't let siblings jump.
- Height auto: use grid-row `0fr → 1fr`, `interpolate-size: allow-keywords`, or measured heights. Avoid hard-coded `max-height` hacks with inaccurate durations.
- Keep related elements moving together on one curve and one duration so they read as one object.

## 5. Colour and theme changes

- Transition `background-color`, `color`, `border-color`, `fill`, `stroke` on interactive elements (100–200 ms).
- Interpolate in a perceptual space (OKLCH or OKLab) for gradients and large colour changes to avoid muddy mid-tones. CSS: `background: linear-gradient(in oklch, …)`, or animate registered `@property` custom properties.
- Theme switches (light to dark): a short global crossfade (150–250 ms) is enough. Avoid animating every element on its own timer, which causes visible tearing.
- Don't transition colour on elements whose colour carries urgent meaning if the delay hides it (error text appearing).

## 6. Content changes (text, numbers, images)

- Numbers that update: tick or count to the new value over 300–600 ms, with ease-out, or roll digits. For tiny frequent updates, skip the animation and just highlight briefly.
- Text swaps: short crossfade (100–150 ms). Reserve space so layout doesn't jump.
- Images: show a placeholder or blurred low-res version and fade the final image in (200–300 ms) once decoded. Never pop images in and shift layout.
- Avoid animating long body text or anything the user is actively reading.

## 7. Data visualisation

- Preserve **object constancy**: when data updates, bars, points, and lines should move from old to new positions, not redraw from zero. Match elements by key.
- Enter: grow from the baseline or fade in. Exit: shrink to the baseline or fade out. Update: interpolate position and size.
- 300–700 ms for full chart updates, ease-in-out. Use shorter for live or streaming data, or skip animation when updates are faster than the animation.
- Keep axes and scale changes in sync with the marks, and animate the scale first or together, never after.
- Don't animate on every tooltip or hover over data. Use quick highlights.

## 8. Page, route, and modal transitions

- Show spatial logic: forward navigation moves in one direction, back reverses it. A modal rises from or scales out of its trigger.
- Dim or blur the backdrop with a fade over the same duration as the modal.
- Keep persistent elements (nav, headers) stable. Transition only the content that changes.
- Use the View Transitions API, shared-element transitions, or the router's transition support where available.
- Don't block interaction while the transition runs unless essential.

## 9. Loading and empty states

- Delay showing spinners by about 150–300 ms, so fast responses don't flash a loader. Once shown, keep it for a minimum (about 300–400 ms) to avoid flicker.
- Skeletons should crossfade into the real content, preserving the layout.
- Progress indicators move smoothly toward the latest value, never backward, and never freeze at 100 % before completion.
- Empty, error, and success states fade or slide in. Don't swap abruptly.

## 10. Implementation snippets

CSS, basic:
```css
.button {
  transition: background-color 120ms ease-out, transform 120ms ease-out, box-shadow 120ms ease-out;
}
.button:active { transform: scale(0.97); }

.panel { transition: opacity 200ms cubic-bezier(0, 0, 0.2, 1), transform 200ms cubic-bezier(0, 0, 0.2, 1); }
.panel[hidden-state] { opacity: 0; transform: translateY(8px); }
```

Frame-rate independent smoothing (JS):
```js
function damp(current, target, rate, dt) {
  return current + (target - current) * (1 - Math.exp(-rate * dt));
}
// rate ≈ 10–20 for responsive UI, 3–6 for lazy follow
```

Retargetable spring (state keeps position and velocity, so interrupts never pop):
```js
function springStep(s, target, stiffness, damping, dt) {
  const force = -stiffness * (s.value - target) - damping * s.velocity;
  s.velocity += force * dt;
  s.value += s.velocity * dt;
}
```

Reduced motion:
```css
@media (prefers-reduced-motion: reduce) {
  * { animation-duration: 0.01ms !important; transition-duration: 80ms !important; }
}
```
(Better: keep opacity fades, remove large travel, parallax, zoom, and auto-playing loops.)

## 11. Accessibility

- Honour `prefers-reduced-motion`. Replace movement with fades, not nothing.
- Avoid flashing more than three times per second.
- Do not rely on motion alone to communicate state. Pair with colour, icon, or text.
- Move focus correctly when content transitions in (modal opens, focus moves into it).
- Transitions must not hide content from assistive tech while it is meant to be available.

## 12. Common mistakes

- Starting every transition from the original state, so interrupts pop.
- Same duration for enter and exit.
- Animating layout properties on large trees, causing jank.
- Long animations on frequent actions (menus that take 500 ms to open).
- Transitioning on first paint (elements animating in on load without being asked).
- Stacked, uncoordinated animations on one element fighting each other.
- Easing that overshoots on elements that must stay aligned to a grid or edge.
