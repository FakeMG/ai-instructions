---
name: unity-project-guidelines
description: >
    Activate this skill when you are working on a Unity project
---

# Unity Project Guidelines

## Organization - Hierarchy
- Use empty GameObjects as folders. Group things under parents like --- Environment ---, Enemies, UI, Managers, Lighting. Reset their Transform to (0,0,0) so children's local positions stay predictable.
- Don't create a group for just one object. Don't turn group objects into prefabs.
- Keep the hierarchy shallow. Deep nesting makes transforms harder to reason about and can cost a bit of performance, since every child's transform is recalculated when a parent moves.
- Use prefabs for anything you reuse. Enemies, pickups, and UI panels should be prefabs, so a change in one place updates everywhere. Use nested prefabs and prefab variants for related objects.

## Object structure
- Separate visuals from logic. A common pattern is a root object holding the logic and collider, with a child holding the model or sprite. You can then swap, rotate, or animate the visuals without touching gameplay.
- Use tags and layers deliberately. Layers control physics collisions and camera culling, and tags are for quick identification. Don't lean on tags for everything.

## Organization - Assets
- Keep assets used together in the same place.
  - Keep each item family’s definitions, icons, models, materials, textures, and visual prefabs together.
- Keep assets that are shared between multiple systems in a common location.
- Use type subfolders: Materials, Textures, Prefabs, ScriptableObjects, etc.

Feature/
├── Models/<SubType>/
├── Materials/<SubType>/
├── Textures/<SubType>/
├── Prefabs/<SubType>/
├── ScriptableObjects/<SubType>/
└── etc.

## UI

### Canvas rebuilds
- Split your UI into multiple canvases: one for static elements (backgrounds, frames) and separate ones for frequently changing elements (timers, health bars, scrolling lists).
- Don’t nest canvases excessively, but do isolate the dynamic parts.
- Avoid changing values every frame. Only update text or fills when the value actually changes.

### Draw calls and batching
- Pack sprites that are drawn and loaded together into Sprite Atlases so elements can share a material and batch together.
- Watch the hierarchy order. Interleaving elements with different materials/textures (image, text, image, text) breaks batching.
- Avoid unnecessary unique materials per element.

### Layout groups
- HorizontalLayoutGroup, VerticalLayoutGroup, GridLayoutGroup, and ContentSizeFitter are expensive, especially nested. Use them for static layouts, or set positions manually/in code for dynamic ones.
- Disable the layout component after the layout is computed if it won’t change.

### Lists and scroll views
- Use pooling or a virtualized scroll view (reuse a handful of item objects) rather than instantiating hundreds of entries.
- Pool popups, tooltips, and floating damage numbers rather than constantly instantiating and destroying.

### Interaction and raycasting
- Disable Raycast Target on anything non-interactive (text, decorative images). This cuts the GraphicRaycaster cost considerably.
- Remove GraphicRaycaster from canvases that don’t need input.

## Addressables

### Core principles
- Group assets that load and unload together. A bundle stays in memory until every asset loaded from it is released. If you mix a level’s assets with a menu’s assets, you’ll hold memory you don’t need. Per-level, per-feature, or per-character groups work well for this.
- Separate by update frequency. Keep rarely changing content (core art, audio) apart from content you patch often (events, balance data, seasonal items). Otherwise a one-line change forces players to redownload a big bundle. For static groups, set Update Restriction to “Cannot Change Post Release” so a content update creates a small new bundle instead of rebuilding the old one.
- Separate local from remote. Make distinct groups with their own Build/Load paths: what ships in the player versus what’s downloaded later.
- Keep bundle sizes sensible. Hundreds of tiny bundles add overhead, while huge ones hurt download time and memory spikes. Aim for chunks you’d be happy to download or load in one go, which on mobile usually means smaller.

### Watch out for duplicate dependencies
- If two groups reference the same asset (say, a shared material or texture) and that asset isn’t itself addressable, it gets copied into both bundles. Fix this by putting shared assets in their own “Shared” or “Common” group and marking them addressable. Run Window > Asset Management > Addressables > Analyze and use Check Duplicate Bundle Dependencies to catch these.