---
name: visual-state-transitions
description: Guidelines for making visuals move smoothly from state to state instead of switching instantly. Covers easing, duration, interruptibility, blending, and the few cases where an instant change is correct. Has separate guidance for general visuals (UI, web, apps, motion graphics, data viz) and for game visuals (character animation, camera, VFX, lighting, HUD, scene changes). Use this skill whenever the user is building, reviewing, or fixing anything visual that changes state, including animations, transitions, tweens, crossfades, hover or toggle effects, popping or snapping or jarring changes, "make it smoother", "polish", "game feel", or "juice", even if they never say "transition". Applies to the presentation layer only and never changes underlying logic or timing.
---

# Visual State Transitions

Visible things should travel between states, not teleport between them. A button that changes colour in one frame, a character that snaps from idle to run, or a panel that appears from nothing all read as unfinished. Smooth transitions tell the viewer what changed, where it went, and how it relates to what was there before.

## Scope: visual layer only

This skill governs how a change *looks*. It does not govern when the change *happens*.

- Underlying state (game logic, app logic, input handling, hitboxes, data) switches exactly when it would have anyway. The visuals follow it and catch up.
- Never add delays, locks, or input blocking to make a transition finish. If a visual transition seems to conflict with responsiveness, shorten it, make it interruptible, or let it overlap with the next change. Mention the conflict to the user instead of editing the logic.

## Workflow

1. **Inventory the visual changes.** List which properties change when state changes: position, rotation, scale, colour, opacity, pose or sprite, layout, lighting, camera, text or numbers.
2. **Decide per change** how long it takes, which easing curve it uses, and whether it can be interrupted. Use the defaults in the reference file for the domain.
3. **Mark the intentional exceptions.** Some changes should stay instant (see below). Decide these on purpose and note them in a code comment so nobody "fixes" them later.
4. **Implement with shared constants.** Put durations and curves in one place (design tokens, a config object, a ScriptableObject, a resource) so the whole project has a consistent feel.
5. **Run the checklist** at the bottom.

## Which reference to read

- **General visuals** (websites, apps, dashboards, UI kits, charts, slides, video, motion graphics): read `references/general-visual.md`.
- **Game visuals** (characters, cameras, VFX, lighting, world, HUD, scene changes in a game, in any engine): read `references/game-visual.md`.
- **Game UI or HUD**: read the HUD section of `references/game-visual.md` first, then `references/general-visual.md` for menus and settings screens.

Read only what applies. The two files are independent.

## Core principles (apply everywhere)

**Transition from the current displayed value, not from the previous state.** If a change is interrupted halfway, the new transition must start from wherever the visual currently is, otherwise it pops. This is the single most common cause of jerky results. Prefer retargeting (spring, damping, tween-from-current) over restarting a fixed animation from frame zero.

**Make every transition interruptible.** A second change arriving mid-transition should redirect the first, never wait for it, never stack behind it.

**Match duration to importance and distance.** Small, frequent, or directly-triggered changes are fast. Large, rare, or cinematic changes can be slower. A change that is repeated hundreds of times a session should be nearly invisible in its cost.

**Pick easing by what the motion means.**
- Entering or arriving: ease-out (fast start, soft landing).
- Leaving: ease-in (soft start, accelerates away), usually shorter than the entrance.
- Moving between two on-screen positions: ease-in-out.
- Constant, mechanical, or looping things (progress bars, spinners, scrolling): linear.
- Playful or physical things: spring or slight overshoot.

**Be frame-rate independent.** Drive transitions from elapsed time or delta time. Never from "per frame" steps. For continuous smoothing use `value += (target - value) * (1 - exp(-rate * dt))`, not a fixed lerp factor.

**Animate the cheap properties.** Prefer transform, opacity, and shader or material parameters over properties that force relayout or rebuilds.

**Don't transition the initial state.** On first load or spawn, set values directly. Animating from defaults to the real starting values looks like a glitch.

**Stagger, don't synchronise.** Many things changing at once should start a few dozen milliseconds apart or be grouped into one choreographed motion, so the eye has a place to follow.

**Respect user comfort.** Honour reduced-motion settings (OS flag, game accessibility option) by swapping large motion for short fades, and keep flashing and screen shake under user control.

## When instant is correct

Keep these instant (or nearly) on purpose:

- Impact feedback: hit flashes, damage tint, muzzle flash, button press-down.
- Errors and warnings that must register immediately.
- Hard cuts that are the intended style (film-style camera cuts, scene cuts hidden behind a fade).
- Teleports and respawns, provided the jump is masked (fade, flash, particle burst) or clearly readable.
- Pixel-art or stylised frame-by-frame animation, where holding discrete frames *is* the look. Smooth the motion with extra in-between frames, not with blending.
- State changes where the viewer is not looking (off-screen, culled, behind a loading screen).

Short is not the same as instant. A 60–100 ms ramp often keeps the punch of an instant change while removing the pop.

## Checklist

- [ ] Nothing visible changes between two frames except on purpose.
- [ ] Interrupting any transition mid-way produces no pop or jump.
- [ ] Durations and curves come from shared constants.
- [ ] Entrances and exits are not identical (exits are quicker).
- [ ] Frame-rate independent.
- [ ] Initial values are set, not animated.
- [ ] Reduced-motion or accessibility path exists.
- [ ] Intentional instant changes are commented as intentional.
- [ ] Underlying logic and timing are untouched.