---
name: unity-testing
description: >
    Activate this skill when you need to do anything related to testing in a Unity project.
---

# General Testing Guidelines

- Keep each test focused on one behavior
- Follow the Arrange, Act, Assert structure.
- Cover all five test categories for each system: happy path, edge cases, failure cases, integration points, and regression guards.
- Avoid fragile tests that break when you change the implementation without changing the behavior. (e.g., hardcoding paths, relying on specific object names, etc.)
- Avoid tests that could not fail: no meaningful assertion, assertions on the mock instead of the unit under test, or assertions that would pass for a broken implementation.
- Tests should be fast to run. If the suite takes ten minutes, developers stop running it before commits.
- While coding, run only the tests for what you're changing. Only run the full suite before committing.

## Determinism

A test must give the same result on every run, on any machine, in any order.
- Never depend on test order. Each test creates the state it needs.
- Reset state, clean up resources between tests via `[TearDown]`.
- Restore anything global that you change (e.g., static fields, singletons, time, random seed, etc.) in `[TearDown]`.

## What to Test

For every system or component, cover these five categories before calling a test suite complete:

- Happy Path: The component does what it advertises with valid, in-range input. This is the baseline — if this fails, nothing else matters.
- Edge Cases: Zero, minimum, maximum, and boundary values.
- Failure Cases: Invalid input, out-of-range values, and missing required state. Assert the **correct exception or error response** — don't just confirm that it didn't crash. If the class is designed to clamp rather than throw, assert the clamped result explicitly instead — the point is to nail down the contract, not leave it ambiguous.
- Integration Points (Verify via Mocks): External dependencies (audio, scoring, persistence, time) must be mocked out so the unit under test is isolated. Use mocking frameworks to assert that the correct calls were made with the correct values. Don't test the dependency itself; test that your code interacts with it as expected.
- Regression Guards: When a bug is fixed or a known bad input is described, encode it as a test immediately. Name it clearly so future readers know exactly what broke.

## Unit Tests

- Only test public methods — they represent the class's contract and are what consumers depend on.
- DO NOT test private or internal methods directly — if a private method feels like it needs its own test, STOP. It likely belongs in a separate class.
- DO NOT change the value of private or internal fields — if you need to reach into a class, STOP. The design needs to change instead.
- If the code structure is too hard to test, STOP and notify the user that the design needs to change. Don't try to force a test onto a design that doesn't support it.
- Avoid complex logic in tests: if your test contains complex logic, you probably need a test for your test. Keep them dead simple.
- Use dependency injection to provide mocked implementations of dependencies, so tests can isolate the unit under test and assert on interactions.
- Mock external systems (audio, scoring, persistence, time) to verify that your code talks to them correctly without relying on their real behavior.

---

# Unity Testing Guidelines

## Organization

Scripts/Feature/
└── Tests/
    ├── EditMode/
    │   └── asmdef
    └── PlayMode/
        └── asmdef

- Tests: tests for the feature only. Doesn't include integration tests.
- The project's integration tests should be under a shared `Tests` folder, not under a specific feature folder.

## EditMode Tests

- Use EditMode tests when what you're testing doesn't need the game running, meaning no frame loop, physics, or MonoBehaviour lifecycle.

## PlayMode Tests

- Use PlayMode tests when what you're testing truly depends on Unity's runtime: the game loop, frames, scenes, or the engine actually running.
- Instantiate prefabs through a **VContainer `ContainerBuilder`**, never with `new` or bare `Object.Instantiate`. This ensures that:
    - `Awake` / `Start` lifecycle methods run correctly.
    - Serialized fields are wired up.
    - All injected dependencies are provided (either real or mocked).
- Avoid sharing container instances across tests. Always build a fresh container per test.
- Avoid resolving from the scene-level `LifetimeScope` during a test — it makes the test fragile and order-dependent.
- Always clean up instantiated GameObjects to prevent test pollution. Destroy every GameObject a test instantiates in `[UnityTearDown]`, and dispose the container. Do not assume disposing the container destroys them.

### Test Assets

- Use different asset-loading strategies for framework tests and project tests.
- Avoid loading production assets, because production assets change constantly.
- Test-only assets must not be referenced by production scenes, prefabs, Resources, or production Addressables assets.

#### Prefabs

- Prefer constructing test objects in code. Create test prefabs only when Unity serialization, lifecycle, hierarchy, or component relationships are part of the behavior being tested.
- Keep test prefabs minimal.

#### Framework Tests

- Framework test assets must be Editor-only. Do not make framework test assets Addressable.
- Store them under feature-specific `Tests/Editor/Resources`.
- Load them with `AssetDatabase` using the prefab GUID, not a hardcoded asset path.

#### Project Tests

- Project test assets must be marked as Addressable. Live in a dedicated `Test Assets` Addressables group.
- Store them under whatever `Tests` folder the test belongs to, out of `Editor` folder.
- Load them via Addressable `AssetReference`s so they can run in a test Player.
- Integration tests may load production assets, which should be loaded through their existing Addressable `AssetReference`. If there is no existing production prefab, extract the prefab from the scene.
- Keep `Include in Build` disabled for `Test Assets` Addressables group by default.
- A dedicated test build may temporarily enable `Include in Build`.
- Production builds must never require manually disabling the test group.

---

# Technology

- VContainer: For dependency injection.
- NSubstitute: For creating mocks and stubs of dependencies.