---
name: oop-coding-guidelines
description: >
    Activate this skill when you need to do anything related to object-oriented programming.
---

# General OOP Coding Guidelines

## Extensible
- Every system must be designed so new behaviour can be added without modifying existing classes.
- Design with the Open/Closed Principle in mind: classes should be open for extension but closed for modification. This means you should be able to add new functionality without changing existing code.
- Extend via interfaces, composition — not by editing existing logic.
- Overuse of enum can lead to a bunch of if else statements, making it hard to extend. Use it only when the set of options is truly fixed and will never change.
- Before writing a new feature, explicitly identify the extension point: where will the next developer add to this without touching your code?

## Simplicity
- Only add extensions when you are certain they are needed (mentioned by users or in the documentation).
- Encapsulate implementation details and expose only necessary functionality through public interfaces.
- Use comments only to explain *why* a complex decision was made, to warn of pitfalls, or highlight critical non-obvious details. Otherwise, avoid comments.
- Code should have a clear, predictable direction of flow. Avoid flows where components repeatedly call back into each other. It does not mean every method must execute in one literal direction; it means ownership and communication should remain easy to trace.

## Modularity
- Classes should be small, focused, and cohesive. Each class should have a single responsibility and encapsulate a well-defined concept.
- Avoid giant God classes that have a lot of logic and data that doesn't interact with each other.
- Size is a smell, not a rule. A 400-line class with perfect cohesion is better than four 100-line classes with artificial boundaries. Only extract when there is a genuine second responsibility, not to hit a line count.
- Avoid tiny wrapper classes, delegating classes, or middleman objects that do nothing but delegate to another class. Only create them when they encapsulate a real decision, transformation, or boundary. Indirection has a cost — it must pay for itself.
- A method does one thing at one level of abstraction. Extract only when the extracted piece has a name that is more meaningful than the code itself.
- Side effects must be explicit in the method's name or its return type. Hidden state mutation is banned.

## Decoupling
- Use dependency injection to manage dependencies and reduce coupling between classes.
- Avoid tight coupling between systems. Use events, interfaces, or messaging systems to allow components to communicate without direct references.
- Prefer composition for behavior reuse and flexibility, especially when features may vary independently.
- Use inheritance when there is a clear “is-a” relationship, when integrating with framework-required base classes, or when polymorphism meaningfully simplifies the design. Avoid deep or fragile inheritance hierarchies.

## Single Source of Truth / DRY
- Avoid duplicating things all over the codebase, assets or any other resources. So that if a change is needed, it can be made in one place and propagate correctly.
- Examples that might be ignored because they don't look like duplication:
  - Hardcoded paths and file names: the real file location and a string in code are two copies of the same fact, and a constant doesn't change that. Derive the path from the file system so renames and moves propagate. If a literal path is unavoidable, add a check that fails when it no longer resolves.

## Others 
- Avoid lambda expressions for handlers. Always pair subscriptions with unsubscriptions to prevent memory leaks.
- Separate event subscription logic from core business logic into a dedicated `Subscriber` class.

## Formatting
- Follow the language's standard formatting conventions and the convention below.
- Format so that so code is easy to scan.
- Do not preserve non-standard formatting solely for consistency with surrounding code.

### Line Length
- Use a soft maximum line length of about 130–150 characters.
- Keep code on a single line when it fits comfortably within that limit.
- When wrapping is necessary, don't make the smallest possible break just to fit the line. Reformat the entire expression into the language's conventional multiline shape.

### Naming
- PascalCase for classes and methods, camelCase for variables and parameters.
- Prefix all private fields with an underscore (e.g., `_health`, `_spawnCount`).
- Any variable representing a measurable quantity must include its unit. This applies to time (`timeoutSeconds`, `delayMilliseconds`), distance (`rangeMeters`, `offsetPixels`), angles (`rotationDegrees`, `fovRadians`), speed (`moveSpeedMetersPerSecond`), weight (`massKilograms`), and percentages (`healthPercent`, `spawnChance01` for 0–1 normalized values). A bare `range`, `rotation`, or `speed` is wrong.
- Name booleans to read as true/false assertions (e.g., `isVisible`, `hasCompleted`, `canAttack`).
- Write all constants in ALL_CAPS with underscores (e.g., `MAX_RETRY_COUNT`, `DEFAULT_TIMEOUT_SECONDS`).
- Use consistent terminology throughout the codebase — never mix synonyms for the same concept (e.g., don't use both `enemy` and `foe`).
- Names must unambiguously convey purpose.
- You must be able to understand a class's purpose and behavior from its name alone. If you need to read the implementation to understand what it does, the name is wrong.
- Name event handlers after the action they perform, not the event that triggered them.
  - `private void PunishPlayerWhenCaught()` is correct for an event handler method name.
  - `public event Action OnPlayerCaught` is a correct name for an event. Add "On" prefix to event names to distinguish them from methods.

### Method Ordering
- Use regions to separate public methods from private methods. Order methods by call order — caller before callee — so the file reads top-to-bottom like a story. Public region first, then private. Within each region, order methods by call hierarchy.

## Organization
Applies to scripts, assets, any resource.
- Group by context, not type. Keep things used together in the same place.
- Use type subfolders for things in the same context.
- Separate owned from shared. If only one project, person, or area uses it, it lives with them. If several do, it goes in a common space.
- Keep folders easy to scan; when one grows large or contains distinct responsibilities, divide it into descriptive sub-responsibility folders. Do not split solely to meet a file-count limit.