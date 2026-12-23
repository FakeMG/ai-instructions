---
name: unity-coding-guidelines
description: >
    Activate this skill when you need to do anything related to coding in a Unity project.
---

# Unity Coding Guidelines
- `MonoBehaviours` should be thin. They should primarily handle Unity-specific tasks (rendering, input, physical collisions) and delegate all decision-making math to a separate POCO.
- If the type requires the Unity Engine to be "running" (like a `Collider` or `Renderer`), keep it out of the POCO. If it is purely mathematical data (like `Vector3`), it is acceptable for the sake of code readability and sanity.
- Always track the `AsyncOperationHandle` and release it when done to prevent leaks.
- Use C# events or EventBus instead of UnityEvent.
- DO NOT check for null or resolve references in code for serialized fields. Those fields need to be set in the editor, and if they aren't, it's a bug that should be fixed by setting the reference, not by adding null checks in code.
- Never use DTOs in a Unity game unless data is crossing a separate running program in the OS or network boundary (e.g. save files, external APIs); for local game data, pass domain classes directly.
- Use exceptions only for I/O, startup, and editor code. Never in gameplay loops, never for control flow. Always log caught exceptions — never swallow them silently.
- Avoid modify/create/read Unity serialized assets (prefabs, scenes, materials, ...) by modifying the files directly. Unless you have a very good reason. Otherwise, use tools instead.
- DO NOT create and setup runtime GameObjects from scratch in code. With the exception of editor scripts.
- All GameObjects MUST be created as prefabs and then instantiated. This ensures the prefab's components and serialized fields are properly set up.

## Formatting
- Group all Unity lifecycle methods (`Awake`, `Start`, `OnEnable`, `OnDisable`, etc.) in a region at the top of the class, immediately after fields/properties. No exceptions.
- All the serialized fields in ScriptableObjects should be organized and easy for designers to edit. Use `[Header]`, `[Tooltip]`, and `[Space]` attributes to make the fields clear and visually distinct. Avoid long lists of serialized fields without any visual separation or explanation.
- Name all ScriptableObjects (classes, variables) with the `SO` suffix (e.g., `EnemyDataSO`, `enemyDataSO`). Any other naming is wrong.

## Organization
- Keep things used together in the same place: organizing scripts primarily by feature. A feature should own most of the code, and tests needed to understand or remove it.
- Use type subfolders: use the following folder structure for features:

Scripts/Feature/
├── Runtime/
│   ├── Domain/
│   ├── Application/
│   ├── Presentation/
│   ├── Data/
│   ├── Infrastructure/
│   ├── DI/
│   └── asmdef
│
├── Editor/
│   └── asmdef
│
└── Tests/
    ├── EditMode/
    │   └── asmdef
    └── PlayMode/
        └── asmdef

- Domain: this is the actual game logic. Try to keep this layer as independent from Unity as practical.
- Application: this layer coordinates actions involving multiple domain objects or systems.
- Presentation: anything strongly tied to Unity should generally live here. This is where things such as MonoBehaviour, TextMeshPro, Animancer, Cinemachine, DOTween, and Unity Input System adapters usually belong.
- Data: designer-authored content, ScriptableObject definitions and configs that are edited in the Inspector.
- Infrastructure: is the layer that deals with technical/external systems and implementation details outside your core game logic
- DI: VContainer registration