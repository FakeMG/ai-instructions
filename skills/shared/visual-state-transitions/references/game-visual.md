# Game Visual Transition Guidelines

For the presentation layer of games, in any engine. For websites, apps, and non-game UI, read `general-visual.md` instead.

## Contents
0. Ground rule: visuals follow logic
1. Character animation
2. Procedural smoothing (values, follow, aim)
3. 2D sprites and pixel art
4. Camera
5. VFX and particles
6. Lighting, post-processing, and atmosphere
7. Materials and shaders
8. Environment and props
9. World rendering (LOD, streaming, pop-in)
10. Scene, level, and screen transitions
11. HUD and in-game UI
12. Networked visuals
13. Intentionally instant
14. Engine notes
15. Common mistakes

## 0. Ground rule: visuals follow logic

The game state changes when gameplay says it does. The visuals blend toward it. Never change gameplay timing, input windows, hitboxes, or state machine rules to make a visual transition look better. If a good-looking blend would obscure a gameplay-relevant moment (attack becomes active, invulnerability starts), make the blend shorter or let the key pose arrive on time and blend the rest. Tell the user about the tension rather than editing the logic.

Player-controlled things get short, cancelable blends. Environmental, cinematic, and AI-driven things can use longer ones.

## 1. Character animation

Use crossfades or blend trees between animation states. Never hard-switch clips.

Starting crossfade durations (at 30 fps equivalent; scale to seconds):

| Transition                                     | Blend time                                     |
| ---------------------------------------------- | ---------------------------------------------- |
| Idle ↔ walk/run                                | 0.10–0.25 s                                    |
| Walk ↔ run (use a blend tree on speed instead) | continuous                                     |
| Run → stop or idle                             | 0.10–0.20 s                                    |
| Ground → jump start                            | 0.03–0.08 s                                    |
| Jump apex → fall                               | 0.10–0.20 s                                    |
| Fall → land                                    | 0.03–0.08 s, then land recovery on top         |
| Locomotion → attack (start)                    | 0.02–0.08 s (fast, keep anticipation readable) |
| Attack → locomotion (recovery)                 | 0.10–0.20 s                                    |
| Hit reaction in/out                            | 0.02–0.05 s in, 0.10–0.20 s out                |
| Idle ↔ crouch, aim, or stance changes          | 0.15–0.30 s                                    |
| Death                                          | 0.05–0.15 s in, then hold                      |
| NPC and cinematic changes                      | 0.20–0.50 s                                    |

Guidelines:
- **Blend trees on continuous parameters** (speed, direction, lean, slope) so locomotion varies smoothly rather than switching clips by threshold. Smooth the parameter itself too (see section 2), since raw input snaps from 0 to 1.
- **Sync foot phase** when blending walk and run (sync groups, normalised-time sync, or marker-based sync). Otherwise legs cross and slide.
- **Interruptible**: any state able to exit early should blend out from the current pose, not from the clip's rest pose. Prefer engines' "interrupt source" options or inertialization/pose-snapshot blending.
- **Layer and mask**: upper-body actions (aim, reload, wave) blend in on their own layer so locomotion continues underneath. Additive layers for lean, breathing, hit-flinch.
- **Exit time vs. blend**: when transitioning out of a clip, begin the blend before the last frame, otherwise the final pose pops.
- **Pose matching**: begin the destination clip at a phase matching the current one (foot-in-front) when possible.
- **Root motion and facing**: smooth turning with a capped angular speed, or turn-in-place animations, rather than snapping the model to a new heading.
- **Procedural overlays** (look-at, foot IK, ragdoll blend): fade their weight 0→1 over about 0.1–0.3 s. Ragdoll blends in over a short window rather than switching instantly, and recovers by blending from the ragdoll pose to a get-up clip.

## 2. Procedural smoothing (values, follow, aim)

Any visual value that follows a target should be smoothed instead of copied:

- Position and rotation follow: `SmoothDamp`, critically damped spring, or exponential smoothing. Use delta time.
- Animation parameters: smooth input before feeding the blend tree (damp time about 0.05–0.15 s).
- Turn and aim: limit angular speed, ease into and out of the turn.
- Squash and stretch, recoil, and settle: underdamped spring for a little life, damping ratio around 0.5–0.8.

```
// exponential smoothing, frame-rate independent
value = target + (value - target) * exp(-rate * dt)
```

Prefer spring or damp over fixed-duration tweens for anything that gets retargeted often (cursor follow, lock-on reticle, look-at).

## 3. 2D sprites and pixel art

- **Frame-by-frame art**: hold discrete frames. Do not alpha-blend between sprite frames (it looks ghosted). Smooth the motion with additional in-between frames and anticipation, follow-through, and smears, not blending.
- **Skeletal 2D (Spine, bones)**: blend between animations (mix durations about 0.05–0.2 s) like 3D.
- **Squash and stretch** on jump, land, and dash, 2–6 frames (about 0.03–0.1 s), applied to a visual child object so collision is unaffected.
- **Facing flips**: either flip instantly with a quick scale-X tween (0.05–0.1 s) or play a turn animation. Never leave a one-frame mirror pop if the sprite is asymmetric and noticeable.
- **Pixel-snapping**: for pixel-perfect styles, smooth in sub-pixel space and snap the *rendered* position to the grid, so movement doesn't stutter.
- **Palette and tint changes** (damage, power-up): ramp over 2–6 frames unless it's an impact flash.

## 4. Camera

- Follow with damping or spring. Add a small look-ahead in the movement direction, smoothed.
- Zone, room, or target changes: blend position, rotation, FOV, and offsets over 0.3–1.0 s with ease-in-out. Use a blend-definition table so each pair of cameras has its own time.
- Zoom and FOV changes (sprint, aim, hit): ease over 0.1–0.3 s. Return slower than going in for sprint FOV, and quicker for aim-down-sights.
- Shake: ramp in instantly (impact), **decay smoothly** (exponential or trauma-based falloff), never cut off.
- Cuts are allowed in cinematics or when hidden by a fade or action. Otherwise blend.
- Avoid blending through geometry. Move the blend path or use a short fade if necessary.
- Player-input camera (mouse look) stays direct. Smooth only automatic motion, not the player's own aim.

## 5. VFX and particles

- **Fade, don't delete.** Stop emission and let existing particles finish their lifetime. Pooled VFX shut off by fading alpha, scale, or intensity over 0.1–0.3 s.
- Give particles life curves: alpha, size, and colour over lifetime, with soft ramps at birth and death (fast in, longer out).
- Looping effects (fire, aura, shield) fade in on activation and fade out on deactivation, 0.1–0.4 s.
- Dissolve and appear effects: threshold-based dissolve shaders with an edge glow, 0.3–1.0 s, for spawning and despawning, pickups, and death.
- Trails and ribbons: taper width and alpha along their length. Don't end abruptly.
- Decals and impacts: quick pop-in is fine, but fade out over seconds.
- Sync VFX intensity to the animation phase (wind-up swell, release burst) instead of toggling.

## 6. Lighting, post-processing, and atmosphere

- Day/night, weather, and mood changes: continuous parameter curves over minutes, not discrete swaps. Blend sun angle, colour, intensity, fog, skybox, and ambient together.
- Post-process volumes: use blend weights with distance or time (0.5–3 s) when entering zones. Interpolate exposure, bloom, colour grading LUTs, vignette, and depth of field.
- Eye adaptation: dark to bright adapts quickly, bright to dark more slowly (matches perception).
- Gameplay states (low health, stun, slow-motion): ramp effects in about 0.1–0.3 s and out about 0.3–1.0 s. Impact-driven effects can snap in and ease out.
- Light toggles (lamps, switches): a 0.05–0.15 s ramp, optionally with a flicker curve, not a one-frame on/off. Electrical flicker is stylistic and may be abrupt.
- Time-of-day shadows and reflection probes: update or fade gradually to avoid popping.

## 7. Materials and shaders

- Drive state changes (wet, burning, frozen, damaged, highlighted, selected) with 0–1 shader parameters that animate over 0.1–0.5 s instead of swapping materials.
- Emissive and outline pulses: ease in and out. Use sine or smoothstep curves for idle glows.
- Highlight and selection outlines: fade in about 0.1 s, out about 0.15 s.
- Texture or material swaps that cannot be blended: crossfade with a dither, dissolve, or two-layer blend; or mask the swap behind an effect (flash, particles, a cutaway).
- Team, skin, or colour changes: lerp tints in a perceptual space, not an instant flip.

## 8. Environment and props

- Doors, lifts, platforms, levers, bridges: animate with ease-in-out (heavy objects slow start and stop). Add small overshoot or settle for light objects. Heavy machinery gets slow starts and little bounce.
- Destruction: staged states (intact, cracked, broken) crossfaded or dissolved, with debris and dust covering the swap.
- Interactable highlight: fade a rim or outline in as the player approaches.
- Foliage and cloth react to wind and touch with damped springs that settle.
- Spawning and despawning objects: scale, dissolve, or fade, ideally from or to a source (portal, ground, particles). Don't pop in the player's view.
- Water level, fog, and terrain changes: continuous, rate-limited motion.

## 9. World rendering (LOD, streaming, pop-in)

- **LOD changes**: use cross-fade LOD (dithered or alpha), or hysteresis plus distance, so models don't pop. For distant stuff where cross-fade isn't affordable, make LOD swaps happen far enough away or behind occlusion.
- **Texture streaming**: fade in higher mips, or blur-to-sharp, rather than visible swaps. Hide the swap when practical.
- **Spawn-in of world objects** (props, foliage, NPCs entering view): spawn outside the view frustum, or fade/dissolve in.
- **Shadow cascades and probe changes**: blend across the boundary.
- **Impostors and billboards** transition to meshes with a cross-fade.

## 10. Scene, level, and screen transitions

- Fade to black, wipe, iris, or stylised transitions between scenes, ideally 0.3–0.8 s out and in. Use the transition to **cover loading and teleport pops**.
- Don't leave the player in a black screen without feedback if loading takes more than about a second. Add a loading indicator that eases in after a short delay.
- Menu to game: fade the music and visuals together. Keep the sequence skippable.
- Pause: dim and blur the game over 0.1–0.2 s, and restore the same way. Use unscaled time so it works while the game time is frozen.
- Death and respawn: slow-down, desaturate, fade, and respawn with a fade in or particle burst. The view must never snap straight to the new position.
- Cutscene to gameplay camera: blend the camera, don't cut, unless the cut is hidden.

## 11. HUD and in-game UI

- **Health, stamina, and resource bars**: the main bar moves fast (0.1–0.2 s), and a lagging "ghost" or trail bar catches up slowly (0.4–0.8 s, after a short hold) so the player sees what was lost. Gains animate up smoothly. Flash on low values.
- **Numbers**: count up or down over 0.2–0.5 s for score, currency, and XP. Fast-changing values skip the tween.
- **Damage numbers and pickups**: pop in with a quick scale overshoot (0.1 s), drift up, fade out over about 0.5–1.0 s.
- **Notifications and prompts**: slide or fade in (0.15–0.25 s), linger, fade out quicker (0.1–0.2 s). Interaction prompts fade based on proximity.
- **Crosshair, reticle, and hit markers**: spread and bloom with a spring and recover smoothly. Hit markers appear instantly and fade out in 0.1–0.2 s (feedback, so it's a deliberate instant-in).
- **Cooldowns and timers**: radial or linear fills move continuously and update every frame. Add a pulse or flash on ready.
- **Menus and inventory**: use the general UI guidance for menus, tabs, and panels, with the 0.1–0.25 s range. Always use unscaled time so menus animate during pause. Controller focus moves with a smooth highlight sliding between items.
- **Minimaps and compasses**: smooth rotation and marker movement. Markers fade in and out at the range edge.
- **Damage direction, status, and screen effects**: vignette and indicators ramp in fast and fade out smoothly.

## 12. Networked visuals

Only the *rendered* representation is smoothed. Authoritative state stays unchanged.

- Remote entities: render with interpolation (a short buffer, typically 50–150 ms) rather than snapping to each packet. Extrapolate briefly, then clamp.
- Corrections (reconciliation): blend the visual position toward the corrected position over about 0.05–0.2 s, with larger errors corrected faster or snapped when beyond a threshold (teleport).
- Spawn and despawn: apply the same fades as local entities.
- Health and state changes arriving by packet: animate the same way as local changes.

## 13. Intentionally instant

Keep these crisp. They exist to communicate impact or intent:

- Hit flash and damage tint on the frame of impact (then fade out).
- Muzzle flash, sparks, and shockwave starts.
- Hitstop and freeze frames. These are time effects and not transitions.
- Screen-edge damage vignette on hit (instant on, smooth off).
- Hard cuts in cinematics, and cuts hidden behind a fade or whiteout.
- Pixel-art frame holds.
- Button press-down on UI, selection sound-synced highlights.
- Debug and developer overlays.

Pattern: **instant in, smooth out** works for most impact feedback.

## 14. Common mistakes

- Using `lerp(current, target, 0.1)` per frame (frame-rate dependent).
- Triggering a crossfade every frame, which restarts the blend and causes a stall. Trigger once per state change.
- Hard-switching clips with a one-frame pop at the exit time.
- Blending between pixel-art frames, producing ghosting.
- Transitions driven by scaled time, so menus freeze during pause.
- Long blends on player actions (attack wind-up looks laggy even though the logic is fast).
- Destroying VFX objects the instant their trigger ends.
- Camera cuts or lerps that blend through walls.
- Animating gameplay colliders instead of a visual child object.
- Smoothing the player's own aim input, which feels like input lag.
- Letting LODs, props, or NPCs pop in within view.
