# Game Visuals

Read this in addition to the general checklist in `SKILL.md`. Game visuals have one extra job: **the player must read the game state at a glance, in motion, under pressure, and make a decision from it.** A beautiful scene that hides the enemy, the platform edge, or the health bar is a broken scene.

## Contents
1. Gameplay readability
2. HUD and menus
3. 2D art: sprites, tiles, pixel art
4. 3D: models, lighting, camera
5. Scale, hitboxes, and visual truth
6. Feedback and VFX
7. Style cohesion across a game
8. Game-specific verification
9. Common failures

## 1. Gameplay readability

The playfield is split into roles. Each role needs its own clear, consistent visual signature:

| Role | Must communicate |
|---|---|
| Player / controlled character | Where am I, which way am I facing, what state am I in |
| Enemies / threats | Danger, type, and attack tells |
| Hazards | "This hurts" (consistent color/shape language) |
| Pickups / interactables | "You can use this" (stand out from decor) |
| Platforms / walkable ground | Where I can stand |
| Background / decor | Nothing - it must stay out of the way |

Rules:
- **Silhouette first.** Each important entity should be identifiable as a flat black shape. If the player and an enemy share a silhouette, fix the shape, not just the color.
- **Foreground/background separation.** Gameplay-relevant layers are higher contrast, more saturated, or sharper than the background. Reduce background contrast, saturation, detail, or add slight blur/darkening. Never put a busy pattern behind a small interactive thing.
- **Don't use the same color for friendly and hostile things.** Keep a consistent semantic palette (e.g., red = danger, gold = reward) and don't reuse those colors for decor.
- **Check against the worst background.** A pickup that pops on the title screen may vanish in the forest level. Test every key entity on every level's palette.
- **Layering and depth.** Parallax layers must be clearly ordered (far = lower contrast, less detail, hazier). Foreground decoration that passes in front of the player must not hide hazards or the player.
- Color-blind safe: pair color with shape, icon, or pattern for team colors, danger levels, and rarity tiers.
- Telegraph: attacks need a readable windup (pose, flash, shape growing). A hit the player couldn't see coming feels unfair.

## 2. HUD and menus

- **Safe zones.** Keep HUD inside the title-safe region (about 5-10% inset on TV/mobile with notches/rounded corners). Check at the extreme aspect ratios you support (4:3, 16:9, 21:9, tall phones).
- **Contrast against any possible background.** The HUD sits over moving, changing scenes. Use backing plates, outlines, or shadows on text and icons; test over bright and dark scenes.
- **Size for distance and device.** Text legible at couch distance on a TV and at thumb size on a phone. Avoid tiny pixel fonts rendered at non-integer scales.
- **Hierarchy.** The most critical info (health, ammo, timer, objective) is the most visible. Rarely used info is quieter.
- **No overlap with gameplay focus.** HUD must not cover the area where the action happens (center, player, enemy approach lanes). On mobile, controls shouldn't hide the character or each other, and touch targets stay at least 44-48px.
- **Stable layout.** Numbers changing width ("9" -> "10") must not shift neighbors; use fixed-width digits or reserved space. Long localized strings must fit.
- **Clear states** for buttons and slots: default, focused/selected (controller and keyboard focus must be obvious), pressed, disabled, locked, and "new".
- Menus: consistent alignment and spacing, one focus highlight style, a visible way back.
- Align UI art to a grid. Panels, icons, and bars should share the same corner radius, border thickness, and padding. 9-slice panels must not distort their corners.

## 3. 2D art: sprites, tiles, pixel art

**Pixel art**
- **Text counts as art.** Canvas/engine text (`fillText`, smooth vector fonts) is anti-aliased, so beside crisp sprites it reads as a second pixel density. In a pixel-art game, draw HUD text with a bitmap/pixel font at the same pixel size as the art (a 5x7 grid font is enough for numbers and a few labels), with fixed-width glyphs, and fit each backing plate to its measured text width (pad evenly, center timers by true center).
- One pixel size for the whole game. Never mix art at different pixel densities in the same scene (a "big pixel" sprite on "small pixel" tiles looks wrong). Scale the pixel canvas by **integer** factors only (2x, 3x, 4x), with nearest-neighbor filtering, never bilinear.
- Don't rotate or fractionally scale pixel sprites without a plan; it creates mixed-size pixels and shimmer. Snap positions to whole pixels if shimmer appears.
- Limit the palette and reuse it. Consistent light direction across all sprites (e.g., light from top-left).
- Consistent outline policy: either all key sprites have outlines (same color logic, same thickness) or none do.
- Keep detail level matched: a hyper-detailed character on flat blocky tiles looks pasted in.

**Sprites and animation**
- Same canvas size and pivot/anchor across frames of an animation, so feet don't slide or jitter. Anchor at a meaningful point (feet), not the image center.
- Consistent proportions between frames and between characters (head size, limb length) unless exaggeration is deliberate and consistent.
- Facing direction and flip: flipping a sprite flips its lighting and any asymmetrical detail (text, a left-hand weapon). Check it.
- Padding: leave transparent padding so effects and outlines don't get clipped by the frame, and use extrusion/padding in atlases to avoid texture bleeding at tile edges.
- Frame counts and timing: idle, walk, attack, and hit should read distinctly at game speed.

**Tiles and levels**
- Tiles must connect: seams invisible, repeating patterns don't create obvious grids; provide edge/corner variants rather than stretching.
- Gaps and hairlines between tiles at fractional camera positions or scales indicate sub-pixel issues; snap the camera or use pixel-perfect settings.
- Walkable surfaces must look walkable; decorative elements that look like platforms mislead the player.
- Keep the visual grid and the collision grid identical.

## 4. 3D: models, lighting, camera

- **Texel density consistency.** Textures across objects of similar importance should have matching resolution per world unit; mixed density looks like pieces from different games. Check for stretched UVs (checkerboard test texture shows distortion).
- **Scale in real units.** Set 1 unit = 1 meter (or your chosen unit) and size everything against a reference human/character. Doors, stairs, props, and enemies must be consistent with the player's height.
- **Lighting coherence.** One primary light direction and consistent color temperature across the scene; shadows agree with it. Avoid flat unlit objects beside lit ones, and avoid pure-black shadows or pure-white blowouts that hide gameplay.
- **Materials.** Consistent roughness/metalness conventions and PBR value ranges across assets. Don't mix stylized hand-painted textures with photoscanned ones unless the style bridges them.
- **Silhouettes still matter in 3D.** From the gameplay camera angle and distance, the shapes of interactive things should be distinct. Use rim light or outline for key objects if needed.
- **Z-fighting and intersections.** Coplanar surfaces flicker; offset decals, use proper depth bias, avoid overlapping geometry; check at distance (depth precision loss) and tune near/far planes.
- **Camera.** Check clipping through walls, what happens in tight corridors, and that the player is never hidden behind foreground geometry (fade or cut away occluders). Field of view should avoid fisheye or tunnel. Keep camera motion smooth, with no jitter.
- **LOD and pop-in.** Distance changes shouldn't cause jarring pops or style changes.
- **Normals, scale, and pivots.** Flipped normals show as missing faces; unapplied non-uniform scale stretches textures; pivots at the wrong place break rotation and placement.
- **Performance affects visuals.** Low frame rate, aliasing, shimmering textures, and shadow acne all hurt readability; check on the lowest target spec.

## 5. Scale, hitboxes, and visual truth

The visuals are a promise about how the game behaves.
- **Hitbox/hurtbox should match what the player sees**, or be slightly forgiving in the player's favor. Visible overlap that doesn't hurt, or damage with no visible contact, feels like a bug. Debug-draw collision shapes over the art to compare.
- **Platforms and edges.** The visible top surface equals the collidable surface. A character should visibly stand *on* the platform, not float above or sink into it.
- **Interaction ranges** are communicated (highlight, prompt, glow) and match the actual trigger radius.
- **Relative size = relative power or threat**, unless intentionally subverted and communicated.
- **Consistent character scale between gameplay, cutscenes, and UI portraits.** A character shouldn't change size or proportions between screens.
- **Jump arcs, gaps, and spacing** in level art should be designed with the player's real movement numbers, so the visual gap looks as wide as it plays.

## 6. Feedback and VFX

- Every meaningful event gets a visible response: hit, damage taken, pickup, success, failure, state change. Use flash, shake (modest), particles, squash-and-stretch (**intentional** and quick; don't confuse this with accidental stretching), sound-sync where applicable.
- **VFX must not hide the game.** Explosions, smoke, bloom, and particles should read as effects without obscuring the player, enemies, or projectiles. Test with many effects at once (worst case combat).
- **Don't flood the screen.** Limit screen shake, flashes, and strobing (accessibility and photosensitivity). Offer a reduce-effects option when feasible.
- **Damage numbers and floating text** need contrast, stay readable on busy backgrounds, and don't pile up unreadably.
- **Consistent effect language.** Same element/type = same color and shape language everywhere (fire always looks like fire, healing always looks like healing).
- Timing: anticipation, impact, recovery. Hit effects should land on the exact frame of contact.

## 7. Style cohesion across a game

Define a short **style sheet** before producing assets, then test every new asset against it:
- Palette (with roles), saturation and value range
- Pixel size or texel density
- Line/outline rules (thickness, color logic)
- Detail budget per asset class (hero, enemy, prop, background)
- Light direction and shading method
- Proportion rules (heads-per-body, silhouette exaggeration)
- Camera/perspective and ground plane angle for 2D (top-down vs. side vs. isometric: don't mix angles inside one scene)
- UI frame/ornament language that matches world art

Approach for adding new assets: place the new asset next to 2-3 existing ones in a real game screen (not on a blank canvas) and compare at the real zoom level. If it sticks out in detail, saturation, outline, or lighting, fix the new asset (usually) before changing the whole set.

AI-generated or sourced assets are the usual cause of drift: unify them with a shared palette pass, matching outlines, normalizing size/pixel density, and cleaned backgrounds/transparency (no stray halos or fringing).

## 8. Game-specific verification

Beyond the general render-and-look step:
1. **Screenshot the game in real play states**, not only idle: busy combat, the most cluttered level, the brightest and darkest levels, menus over gameplay, low health, game over.
2. **Squint / thumbnail test.** Shrink the screenshot to ~10% size. Can you still find the player, the threats, the goal?
3. **Greyscale test.** Convert to greyscale. Do the roles still separate?
4. **Value-by-role check.** After greyscale, sample a few pixels: gameplay-critical things (player, enemies, hazards, pickups) should be clearly lighter or darker than the structure and background they sit on, not just a different hue. If slimes, spikes and platforms all land on the same grey, separation depends on color alone and will fail for color-blind players and in dim light. A good order from low to high contrast: far background < near background < terrain/platforms < hazards/enemies < pickups/player.
4b. **Color-blind simulation** (protanopia, deuteranopia, tritanopia) for key signals.
5. **Resolution/aspect sweep.** Smallest and largest supported resolution; check HUD placement, text fit, and pixel-art integer scaling.
6. **Debug-draw colliders and anchors** over the art to confirm visual-truth alignment.
7. **Motion check.** Static frames hide issues like jitter, sprite sliding, tearing, and shimmer. Run it, or at minimum reason about frame-to-frame behavior (pivots, easing, frame timing).
8. If you can't run or render the game, say which of these you couldn't do.

## 9. Common failures

- Player blends into the background (similar color/value, no outline or rim light)
- Collectibles look like decoration, or decoration looks like collectibles
- Mixed pixel densities (including smooth anti-aliased HUD text over pixel art), or pixel art scaled to a non-integer size and blurred
- Pickups spawned on top of an enemy or hazard because positions were typed by hand; check overlaps in the render
- Platforms brighter than the enemies standing on them
- HUD plates not fitted to their text (uneven padding, off-center timer)
- HUD text over bright sky/explosions, unreadable; HUD under phone notch
- Health bar or numbers shifting position when values change width
- Sprites sliding or jittering because animation frames have different pivots
- Visible tile seams or flickering lines at certain camera positions
- A character is a different size in the HUD portrait, in cutscenes, and in-world
- Tiny hazards with big hitboxes (or huge enemies with tiny hurtboxes) that betray the visuals
- Particle effects that block the screen during the most important moments
- Foreground foliage or walls hiding the player or a hazard
- Z-fighting on floors/decals; textures stretched on large surfaces
- Over-polished hero asset beside placeholder-level background, or vice versa
- Menus with inconsistent spacing, differing corner radius, and unclear focus state
