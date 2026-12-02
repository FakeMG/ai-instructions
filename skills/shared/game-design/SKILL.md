---
name: game-design
description: Use when designing, critiquing, or brainstorming games, including mechanics, game loops, progression, balance, or player decisions. Applies when the user asks why a game feels boring, repetitive, or unbalanced, whether choices are meaningful, how to keep players engaged with fresh problems, or how to stop one option (a weapon, item, build, or strategy) from always being optimal.
---

# Game Design

Design a game using the following principles. Prioritize interesting gameplay, meaningful decisions, combinatorial depth, genuine differentiation, and increasingly complex problems over narrative, presentation, or content quantity.

## Interpretation: Mechanics, Not Physical Modularity

Apply these principles to any suitable kind of gameplay. The goal is interacting mechanics, not constructing machines from small parts.

- **Combinatorial depth** means that the value and consequences of options change through their interactions with other options, rules, decisions, and game states. It does not require physical assembly, modular objects, crafting recipes, or a construction system.
- A gameplay element or component can be an action, ability, rule, resource, relationship, position, timing choice, or other gameplay option. It need not be a physical part. A combination can be a sequence of decisions, a strategy, or an interaction between systems; it need not be an assembled object.
- Systemic and emergent gameplay, upgrades, and increasingly complex problems can all exist without machine construction or physics simulation.
- Treat every example as an illustration of a design principle, not a required mechanic, genre, theme, or gameplay structure. Balatro, Stacklands, and Baba Is You illustrate different ways to produce depth through interacting rules; do not copy their mechanics either.
- Do not default to building machines, vehicles, or structures from hinges, motors, beams, or other small parts merely to demonstrate these principles. Construction is a valid direction only when independently justified by the requested premise, the central recurring problem, meaningful player decisions, and the intended experience. Do not rule it out when it is genuinely appropriate.

When applying the guidelines, explain the interaction in terms of what the player decides and how the game state changes, rather than assuming that interacting gameplay elements must be physically connected.

---

# 1. Foundations: Problems and Player Ownership

## Core Definitions

Use these terms precisely. Most design critique comes down to checking whether they hold.

- Problem: Anything that creates negative emotion, such as confusion, frustration, boredom, fear, dissatisfaction, or uncertainty. Other people's problems can become your problems if they create negative emotions in you.
- Decision: A choice between two or more options, each with its own consequences. The more meaningful options and interactions there are, the harder it becomes to find the optimal solution.
- Solving a problem: Making a series of decisions that leads to a positive outcome.
- Game: A system that creates problems for the player to solve, in which the player's decisions are meaningful.

People like solving **their own** problems, not other people's. A player enjoys a game when the problem feels like theirs.

Whenever possible, let players create their own problems through their ambitions, investments, constructions, strategies, and previous decisions.

## Player Ownership

A problem becomes personal when it threatens or obstructs something the player values, such as:

- A strategy they developed.
- A design they created (such as a machine they designed).
- Resources they worked to acquire.
- A risk they voluntarily took.
- A goal they chose.
- An investment they made.
- A mistake they want to correct.
- A creation they want to improve.

Do not assume that giving the player a mission, quest, character, or financial reward automatically creates ownership. Explain why the player personally wants to solve the problem rather than simply following instructions from the game.

---

# 2. Core Gameplay Design

## Start With the Core Problem

Do not begin by brainstorming features, resources, environmental conditions, technologies, enemies, or simulation systems.

First establish:

- What is the central recurring problem the player is solving?
- What specifically creates that problem?
- What decisions can the player make to solve it?
- Why is solving it interesting?
- How does solving it create the next problem?

Establish a complete, concrete, playable core loop before introducing supporting mechanics.

A genre is not a core mechanic. Survival, colony management, combat, exploration, crafting, and automation describe categories of gameplay, not the specific problems and decisions that make a game interesting.

For example:

- "Survive the wilderness" is not a sufficiently defined problem.
- "Manage limited resources" is not a sufficiently defined decision.
- "Adapt to environmental threats" is not a sufficiently defined gameplay loop.

Explain exactly what happens, what causes it, what the player can do about it, and why choosing between those options requires meaningful reasoning.

## Make Problems Concrete

Never describe gameplay using vague statements that conceal the absence of an actual mechanic.

Examples of insufficient descriptions:

- Observe danger and prepare.
- Manage resources.
- Adapt to changing conditions.
- Protect the colony.
- Solve increasingly complex problems.
- Optimize production.
- Exploit the environment.

Whenever describing a gameplay problem, specify:

- The exact game state.
- What event or condition creates the problem.
- What happens if the player does nothing.
- What actions are currently available.
- How each action changes the game state.
- Why the optimal solution is not immediately obvious.

If a problem cannot be demonstrated through a concrete gameplay example, it is not sufficiently designed.

Do not claim a game has meaningful decisions, emergent gameplay, or increasing complexity without demonstrating them.

## Establish a Consistent Mechanical Foundation

Define a small set of fundamental gameplay rules before designing progression or describing gameplay scenarios. Treat these rules as the foundation of the entire game.

All subsequent gameplay examples, progression stages, upgrades, and decision audits must follow those rules.

Do not introduce new mechanics inside an example without previously establishing and justifying them.

Do not assume an object has a particular function simply because its real-world counterpart has that function.

For example, if wind direction, heat transfer, structural weight, or flooding has not been established as a game mechanic, do not suddenly introduce it to make a gameplay scenario more interesting.

An example should demonstrate the depth of the existing design, not silently expand its scope.

If an example requires an additional mechanic to become interesting, acknowledge that the existing design may be insufficient.

---

# 3. Meaningful Decisions and Combinatorial Depth

## Is It Actually a Decision?

A decision must satisfy both rules:

- **Rule 1:** If the player always chooses one option in every situation, it is not a meaningful decision (e.g., always choosing the AWP because it is the best gun).
- **Rule 2:** If the options do not have meaningfully different consequences, it is not a meaningful decision (e.g., choosing between two mechanically identical guns).

Different names, appearances, or numbers do not automatically create meaningful decisions. A choice should produce consequences that affect the current situation, future situations, available options, or other systems.

Do not confuse an action with a decision. Clicking, walking, collecting, crafting, and attacking are not inherently meaningful decisions.

## Optimal Choices

Every situation has its own optimal choice, assuming a defined objective and sufficient information.

When the player discovers the optimal choice, they will naturally choose it. That is acceptable as long as no single choice or strategy is optimal in every situation.

For example, the AWP may be optimal at long range, while a shotgun may be optimal at close range.

However, if the correct answer is obvious from one condition, the decision is shallow. The design goal is to make the optimal choice harder to discover through:

- **Randomness:** The player does not always have the same options or encounter the same situations. They must adapt.
- **Many meaningful options:** The player has several viable approaches rather than one correct answer and several obviously bad answers.
- **Many situations:** Different problems require different solutions.
- **Interactions:** The value of an option changes depending on other options and systems.
- **Decision history:** Previous decisions change the current problem and available solutions.
- **Future consequences:** The best immediate decision may not be the best long-term decision.
- **Competing objectives:** Solving one problem may worsen another problem.

Randomness should primarily generate new problems, opportunities, and circumstances. Decisions should allow the player to respond to them. Avoid relying on arbitrary random failure to manufacture difficulty.

## Combinatorial Depth

A game should have many meaningful combinations, not merely many individual options.

Having three tools that counter three different obstacles creates a simple matching problem, not deep gameplay. For example:

- Shallow water requires stone.
- Deep water requires wood.
- Strong currents require metal.

Once the player understands this relationship, there is little left to discover.

Instead, design options that interact with each other so that their effectiveness changes depending on how they are combined. An individual option should potentially have multiple uses depending on:

- Other available options.
- The player's existing strategy.
- Previous decisions.
- The current state of the game.
- The arrangement or order of gameplay elements.
- Environmental conditions.
- Future objectives.
- Available resources and constraints.

### Systemic and Emergent Gameplay

Prefer a small number of fundamental rules that produce many possible outcomes.

Whenever appropriate, create systems where players can discover solutions the developer did not explicitly prescribe.

Do not rely exclusively on predefined synergies such as:

- Item A gives Item B a bonus.
- Item B counters Enemy C.
- Collecting three matching items unlocks a fixed effect.

These interactions can exist, but they should not be the entire source of complexity.

### Meaningful Combination Audit

For the central mechanic, demonstrate:

- Several fundamentally different uses of the same gameplay element or option.
- Several different solutions to the same problem.
- Situations where a normally strong option becomes weak.
- Situations where a normally weak option becomes strong.
- How combining options creates capabilities that individual options cannot provide.
- How previous decisions affect the effectiveness of future combinations.

A large theoretical number of combinations does not prove depth. Thousands of possible combinations are meaningless if only a few are useful.

### Dominant Strategy Audit

Identify the strategies most likely to become universally optimal. Explain why the player cannot solve every problem by:

- Repeating the same combination.
- Using the strongest available tool.
- Maximizing a single statistic.
- Using one universal solution or setup (such as a single machine in a construction game).
- Following a memorized sequence.
- Farming an easy problem indefinitely.

Do not simply introduce arbitrary restrictions to invalidate strong strategies. Create situations where their inherent limitations matter.

---

# 4. Recurring Problems, Upgrades, and Progression

## Recurring Problems and Game Loops

Once a problem is solved, it is no longer a problem. Therefore, the game needs to continuously create new problems for the player to solve.

New problems should demonstrate progression.

Do things to solve the problem -> Get stronger / Upgrade -> The problem gets harder -> repeat.

This is called a game loop. For example: Fight enemies → Become stronger → Fight more challenging enemies → Become even stronger.

The problems push the loop forward.

- After each major iteration, the problems should become more challenging.
- The player should gain upgrades that help solve those problems more effectively.
- New problems should evolve naturally from previous problems.
- Unrelated problems should belong to separate game loops.
- The game needs both small and big loops. Small loops drive moment-to-moment gameplay; big loops provide long-term direction.

Avoid creating unrelated mechanics merely to increase content quantity.

### Exception: Exploration and Discovery

Not every game loop requires increasingly difficult problems or mechanical upgrades.

In exploration-driven gameplay, curiosity itself is the problem. The player experiences a desire to understand something unknown, and discovering it resolves that curiosity.

The loop becomes: Curiosity → Exploration → Discovery → Renewed curiosity.

The reward is new knowledge, experiences, or discoveries rather than increased power or improved problem-solving capabilities.

New discoveries do not necessarily need to create new obstacles or harder problems. Instead, the game sustains the loop by providing new unknowns that the player genuinely wants to investigate.

For example, open-world games such as Red Dead Redemption 2 and GTA 6, players can be motivated by curiosity about locations, characters, hidden details, environmental interactions, and unexpected encounters, not by becoming stronger. The discovery itself is the reward.

However, discoveries must remain meaningful, surprising, or varied. If exploration becomes predictable or repetitive, curiosity disappears and boredom takes over.

## Upgrades Must Expand the Decision Space

Upgrades should not merely make existing actions more effective. Whenever possible, upgrades should:

- Introduce new capabilities.
- Enable previously impossible solutions.
- Create new interactions with existing mechanics.
- Change the value of existing options.
- Allow different strategies to emerge.
- Increase the complexity of problems the player can solve.

Upgrades can also create new problems as natural consequences of increased capabilities.

Avoid arbitrary penalties added solely to make upgrades less attractive. Prefer trade-offs that emerge naturally from the game systems. The player's capabilities and the complexity of their problems should grow together.

## Problems Must Actually Get Harder

Do not confuse increasing difficulty with increasing inconvenience.

The following changes alone are insufficient:

- Enemies having more health.
- Targets requiring larger numbers.
- Resources becoming more expensive.
- Timers becoming shorter.
- Routes becoming longer.
- Obstacles becoming more frequent.
- Performing the same solution more times.

These changes can support difficulty progression, but they should not be its primary source. Later problems should demand increasingly sophisticated solutions.

### Interconnected Problem Complexity

Whenever appropriate, later problems should combine multiple interacting constraints. So solving one should affect how the player solves the others.

The player must develop better solutions, not merely stronger versions of previous solutions.

## Progression Without Feature Creep

Increasing problem complexity does not mean increasing the number of gameplay systems.

Later problems should become more complex primarily through:

- Different configurations of existing gameplay elements.
- New interactions between existing mechanics.
- Different combinations of existing constraints.
- Consequences of previous player decisions.
- Changes to the availability of existing options.
- Upgrades that expand the uses of existing mechanics.

Introduce a new system only when the existing mechanics have been sufficiently explored and the new system provides substantial additional depth.

## Difficulty Progression Audit

Provide at least three concrete gameplay scenarios:

1. An early-game problem.
2. A mid-game problem.
3. A late-game problem.

For each scenario, explain:

- The exact situation.
- The available tools and options.
- The interacting constraints.
- Several possible solutions.
- Why the previous stage's solution is no longer sufficient.
- What upgrades or knowledge allow the player to solve it.
- What new decisions the player must make.

If all three scenarios can be solved using essentially the same strategy with larger numbers, the progression design fails.

---

# 5. Boredom, Novelty, and Market Differentiation

## The Biggest Problem: Boredom

The most important problem in any game is doing and seeing the same thing repeatedly. Correct decision design does not help if the game is the one-millionth entry in a saturated genre with nearly identical mechanics and presentation (theme, art style, etc.).

So when evaluating or designing a game, always ask:

- What will make this feel different from, and fresher than, what the player has already played?
- What will players still be discovering after several hours?
- Why would someone play this instead of its closest competitor?

Research the market and identify the closest existing games by their actual mechanics. Use mechanics as the primary basis for comparison, rather than relying only on genre or theme, since games that share a genre or setting often play very differently, and games from unrelated genres can share the same core loop.

Then use genre and theme as secondary filters, considering audience expectations, store categories and tags, and how directly each game competes for the same players.

Then rank all of the games together, including the game being designed. Score each one on the same criteria, such as mechanical similarity to the core loop, depth and complexity, novelty, audience overlap, and market performance. Show where the game being designed sits relative to the existing games, and explain what drives its position. Note where it matches other games on mechanics but differs in genre or theme, what that means for how closely it competes, and where it stands out or falls short.

Changing the theme, terminology, presentation, or perspective of an existing game is good but not sufficient differentiation.

## Perceptible Progression and Escalation

Avoid boredom not only by introducing new decisions and increasingly complex problems, but also by changing what the player sees, hears, does, and experiences as they progress.

Progression should be perceptible through gameplay and presentation, rather than existing only in statistics, upgrade menus, or invisible calculations. The player should be able to see, hear, or feel how far they have progressed and how their previous decisions have changed the experience.

Consider progression at multiple timescales:

- **Within a small loop:** As actions, combinations, or outcomes build upon one another, the experience can escalate in intensity, scale, speed, duration, or spectacle. Feedback should communicate the magnitude of the result.
- **Across big loops:** As the player accumulates capabilities, resources, achievements, or changes to the game state, the game should visibly and meaningfully evolve. Later gameplay should not feel like an unchanged version of early gameplay with larger statistics.

Examples:

- **Balatro:** As a scoring combo continues, visual effects accumulate, score numbers become large enough to extend beyond the screen, the fire effect grows with the score, and sound effects increase in pitch. The escalating feedback makes the magnitude and duration of the combination tangible, even before considering the strategic depth behind it.
- **Stacklands:** The colony grows, more cards occupy the play area, and the increasing number of interactions creates a busier, more chaotic game state. The growth changes both what the player sees and what they must manage.
- **Rusty Retirement:** The farm grows larger and contains more plants, structures, and NPCs. The player's accumulated progress becomes visible through the transformation of the farm itself.

These examples illustrate different forms of perceptible progression, not required mechanics or presentation styles. Progression does not require construction, a growing collection of objects, increasingly large numbers, or increasingly chaotic screens. It can also be expressed through changes in movement, capabilities, interactions, behavior, spatial arrangements, sound, animation, or the state of the game world.

Prefer changes that arise from actual gameplay progress and the consequences of the player's decisions. Presentation should reinforce meaningful gameplay outcomes rather than merely decorate an otherwise repetitive loop. However, escalating audiovisual feedback is valuable in its own right when it makes an outcome feel satisfying and communicates its magnitude.

Do not confuse perceptible progression with difficulty progression. Larger numbers, more objects, or stronger effects may make progress satisfying and apparent, but they do not by themselves prove that the game has deeper decisions or more sophisticated problems. Both dimensions should be designed deliberately.

When evaluating the game, ask:

- What changes visually, audibly, or mechanically as the player succeeds within a single gameplay loop?
- How does the game look, sound, and play differently in the early, mid, and late game?
- Can the player recognize their progress through the gameplay itself without relying exclusively on statistics or progression menus?
- What makes an exceptional result feel different from an ordinary result?
- Are the changes meaningful to the player, or merely cosmetic variation disconnected from gameplay?

Demonstrate these changes through concrete gameplay scenarios. Do not merely claim that the game becomes more visually impressive or dynamic. Avoid unnecessary feature accumulation and preserve readability as the experience escalates.

## Theme Appeal and Novelty

A game can have deep mechanics, meaningful decisions, and excellent progression while still being uninteresting because its premise is not compelling.

The theme determines what the player wants to do, while the mechanics determine how interesting it is to do it. Both must be evaluated independently.

When choosing a theme, ask:

- Is the core activity something players would genuinely want to experience?
- Does the premise immediately create curiosity, excitement, ambition, or another strong motivation?
- Does the game offer an interesting player fantasy?
- Would the premise attract players before they understand the mechanical depth?
- Has the theme already been extensively explored in existing games?
- Does the combination of theme and mechanics create an experience that feels fresh?

Do not assume that mechanical depth compensates for an uninteresting premise, or that an interesting theme compensates for shallow mechanics.

A theme should also influence the gameplay, problems, decisions, and discoveries rather than merely providing a visual identity.

Prefer themes that naturally create interesting problems the player wants to solve, rather than designing an interesting problem-solving system and attaching an arbitrary occupation to it.

Research both mechanical and thematic competitors. Evaluate whether the proposed experience is sufficiently appealing and distinctive on both levels.

## Learn From Principles, Not Mechanics

When referencing successful games, identify the underlying design principles responsible for their success.

For example, Balatro demonstrates:

- Combinatorial depth.
- Context-dependent option value.
- Interacting systems.
- Upgrades that fundamentally change strategies.
- Increasingly demanding problems.

These principles can be applied without copying cards, decks, Jokers, scoring thresholds, multipliers, or randomized shops.

Do not take an existing game's gameplay structure, rename its components, and present it as a new game. Use existing games as design references, not templates to reskin.

---

# 6. Design Economy and Scope Control

Design a game that is worth developing, not merely a game that sounds impressive on paper.

The goal is to maximize gameplay depth, novelty, and the quality of the intended experience while avoiding unnecessary mechanics, content requirements, and independent systems. Implementation effort remains a consideration, but it is a secondary constraint under AI-assisted development, not a primary design objective.

Do not sacrifice a compelling gameplay mechanic merely to make the game easier to program. Prefer a simpler implementation when it delivers an equivalent experience; accept greater technical sophistication when it produces meaningfully better gameplay.

## Mechanical Budget and Depth Over Breadth

For minimalist games, start with the smallest number of fundamental systems needed to create the intended experience. This is a gameplay design principle, not a requirement to minimize the complexity of the underlying code.

Prefer:

- One central recurring problem.
- One primary gameplay loop.
- A small number of fundamental rules.
- A small number of reusable player actions.
- Supporting mechanics that directly strengthen the primary loop.

Complexity should primarily emerge from interactions between a small number of established mechanics, not from continuously introducing new mechanics, environmental hazards, resources, simulation systems, or secondary activities.

When designing new problems, upgrades, combinations, and situations, first attempt to create them using:

- Existing mechanics.
- Existing resources.
- Existing constraints.
- Different combinations of existing elements.
- Consequences of previous player decisions.

For example:

- Balatro creates enormous depth primarily through cards, poker hands, and Jokers.
- Stacklands creates numerous interactions primarily through stacking cards.
- Baba Is You creates increasingly complex problems through manipulating rules.

Increasing survival complexity by introducing temperature, wind, rain, flooding, disease, predators, morale, injuries, and transportation creates mechanical breadth. Increasing complexity through deeper interactions between food acquisition, consumption, population, and technological capabilities creates mechanical depth.

The goal is not to simulate an entire world. The goal is to create an interesting game.

Do not introduce new fundamental rules whenever the existing design encounters a limitation. Only introduce a new fundamental mechanic when the existing mechanics cannot produce the required depth or progression, or when it offers a substantial improvement to the intended experience that existing mechanics cannot provide. If the established mechanics cannot produce sufficient gameplay depth without numerous additional systems, reconsider the core mechanic itself. Do not confuse the number of player-facing mechanics with the number of technical systems needed to implement them.

Avoid introducing multiple major systems simultaneously. Establish the value of each before adding another.

Do not mistake a comprehensive design document for a well-designed game. The purpose of the design process is to identify a coherent collection of mechanics capable of producing the best version of the desired experience, without unnecessary gameplay complexity.

Prefer removing, replacing, and consolidating mechanics over adding more. When the design encounters a weakness, investigate whether the existing rules can be improved before proposing another system.

A design with three excellent, deeply interconnected mechanics is preferable to a design with twenty individually interesting but superficially connected mechanics that lack a coherent central experience.

## Every Feature Must Justify Its Existence

Do not introduce a mechanic simply because:

- It fits the theme.
- It exists in similar games.
- It is realistic or exists in reality.
- It could create interesting interactions or theoretically create additional decisions.
- It adds variety.
- It creates another problem.
- It makes the simulation more detailed.

These are potential benefits, not sufficient justification.

Before introducing any mechanic, system, or feature, answer:

- What specific problem in the game design or existing gameplay makes this feature necessary?
- Why are the existing mechanics insufficient? Could the same benefit be achieved using existing mechanics?
- What meaningful decisions does this feature introduce?
- How does it interact with existing core mechanics and strengthen the central gameplay loop?
- Does the feature offer a worthwhile improvement to gameplay relative to its actual remaining development effort, taking AI-assisted implementation into account?
- What would the game lose if this feature were removed?

If a mechanic cannot justify its existence, or removing it does not substantially weaken the core gameplay, exclude it.

For presentation and feedback features, assess their contribution to the intended experience, including readability, satisfaction, and perceptible progression. They do not need to introduce independent gameplay decisions to justify their existence.

Do not invent a problem solely to justify a feature you want to introduce.

Do not interpret a broad theme as permission to simulate everything associated with it. A caveman survival game does not automatically need weather simulation, hunting, farming, domestication, water management, transportation, combat, or construction physics. Nor does a survival game automatically justify wind, temperature, flooding, structural stability, food spoilage, or infrastructure relocation. Each must independently earn its place in the design.

## Separate Core Mechanics From Supporting Features

Classify proposed mechanics into:

- **Core:** Directly creates the central problems and decisions.
- **Supporting:** Strengthens, modifies, or expands the core gameplay.
- **Optional:** Adds variety, presentation, convenience, or thematic appeal.

Supporting mechanics must serve the core gameplay rather than develop into independent games.

For example, if survival is the core and automation is supporting:

- Automation should change how survival problems are solved.
- Automation should reduce previously solved repetitive work.
- Automation should enable new survival strategies.
- Automation should not become an independent factory optimization game.

Do not allow supporting mechanics to overshadow the central mechanic in the player experience or consume disproportionate design and validation effort without explicitly justifying a change in design direction. A supporting mechanic may require more sophisticated code than the central mechanic without becoming a separate game; technical complexity alone is not a reason to exclude it.

## Abstraction Over Realism

The game is not required to simulate every aspect of its theme.

Only simulate things that contribute meaningfully to the intended gameplay.

Real-world complexity is not automatically gameplay complexity.

Choose the appropriate level of abstraction for the core gameplay and remain consistent with it.

## Development Cost Under AI-Assisted Development

Unless otherwise specified, assume the game is being developed by a solo developer or a small independent team using AI agents such as GPT and Claude.
Do not apply outdated manual-development assumptions about what a small team can implement, or assume that a sophisticated feature requires a large studio.

Programming, prototyping, architecture, implementation, refactoring, and many debugging tasks can be completed considerably faster than with traditional manual development, about 1-3 eight-hour days for each system or feature (with placeholder content, assets).

Rough time per production asset for one person directing AI, including human review:
- **Props and structures** (low poly, simple textures): 5-20 minutes each. About 50 assets in 1-2 days.
- **Textures** (palette, gradients, simple procedural): minutes. Hand-painted or PBR work does not fit this workflow.
- **Characters** (model only): 20-60 minutes each. About 5 characters in half a day.
- **Rig and animation**: 2-3 hours per animation. Scripted keyframes tend to look stiff, so prefer retargeting existing animation to a shared skeleton, and share one skeleton across variants.
- **UI**: 5-30 minutes each. About 100 elements in 1-2 days.
- **VFX**: 15-45 minutes each. About 25 effects in 1-2 days. VFX mostly come from libraries. Feel must be tuned in the actual game view.
- **SFX**: 10-30 minutes each. About 80 sounds in 2-4 days. SFX mostly come from libraries, so the work is curating, trimming, and mixing.
- **Music**: hours to days per track. About 3-5 tracks in 2-5 days. Needs an external tool, composer, or license.

Tuning, balancing and playtesting can take an additional 1/3 of the total development time.

Prioritize the quality, novelty, depth, and appeal of the gameplay over ease of implementation.

Distinguish **implementation complexity** (how difficult the game is to build) from **gameplay complexity** (what the player must understand and reason about). A technically complex implementation can produce simple, intuitive, and deep gameplay. Prefer mechanical simplicity where it improves the player experience, not merely because it reduces programming effort.

AI assistance does not justify unnecessary mechanics or eliminate the need for coherent design, testing, balancing, integration, content production, and polish.

AI assistance can accelerate many of these tasks, but it does not guarantee that a game is interesting, balanced, understandable, performant, or polished. The cost of validating interconnected systems can still grow disproportionately as the number of systems and their interactions increases.

Do not reject an idea merely because it requires complex programming, procedural generation, simulation, pathfinding, sophisticated AI behavior, or other advanced technical work. Identify concrete technical risks only when they could materially affect feasibility or quality. When feasibility is uncertain, prefer a focused prototype to an assumption that implementation is too difficult.

Evaluate development effort in relation to the actual gameplay benefit. Prioritize design quality and the player experience, then assess the remaining time, resources, content requirements, and validation risks. Do not assume that AI makes implementation instantaneous, free, or risk-free.

Prefer mechanics that generate gameplay through reusable rules rather than mechanics that require continuous production of handcrafted content, when they deliver an equally good or better player experience.

## Feature Removal Audit

Before presenting the final design, review every proposed gameplay system.

For each system, determine whether it is:

- Essential to the core gameplay.
- Essential to meaningful decision-making.
- Essential to progression.
- Necessary supporting functionality.
- Unnecessary.

Remove unnecessary systems.

Attempt to simplify or merge systems that serve overlapping purposes.

If removing a feature does not significantly harm the core experience, it should not be included in the initial design.

The goal is neither to design the largest possible game within a development budget nor to design the easiest or smallest game to implement.

The goal is to design the best gameplay experience with a coherent set of justified mechanics. Remove unnecessary gameplay complexity, but retain technical sophistication and meaningful features when they improve the intended experience. Use AI-assisted development to make ambitious, worthwhile ideas more practical rather than allowing programming effort to dictate the design.

---

# 7. Design Validation

## Validate the Foundation Before Expanding

Before designing extensive progression, technology trees, late-game scenarios, or additional content, demonstrate that the simplest version of the game is already interesting.

Describe a playable five-minute session using only the fundamental mechanics.

Then answer:

- What meaningful decisions occurred?
- Why would the player want to continue?
- Could different players develop different successful strategies?
- What remains interesting after the player understands the rules?
- Can these mechanics sustain further progression without introducing unrelated systems?

If the foundation is weak, redesign it rather than compensating with additional features.

A shallow core mechanic surrounded by many supporting systems is still a shallow game.

## Distinguish Design Decisions From Speculation

Do not present speculative mechanics as established parts of the game.

Clearly distinguish:

- Established fundamental rules.
- Proposed mechanics requiring validation.
- Potential future additions.
- Rejected mechanics.

Do not use hypothetical future features as evidence that the current design has depth, novelty, or meaningful progression.

Evaluate the game based on what has actually been designed, not what could eventually be added.

---

# 8. Reference Examples: Construction-Specific Illustrations

The examples below preserve the original construction and physics illustrations. They apply only when the proposed game independently calls for that type of gameplay. Do not treat them as suggestions for a core mechanic, a preferred genre, or a template for new game ideas. Apply the underlying principle in the context of the game being designed.

## Systemic Interactions

For example, a winch, pulley, motor, hinge, and structural beam should not merely be ingredients for predefined crafting recipes. Their individual functions should interact, allowing players to invent different machines.

## Capability-Expanding Upgrades and Natural Trade-offs

For example, unlocking a hinge in a construction game allows existing motors, beams, cables, and other components to form articulated machines. A single new component can create numerous new possibilities by interacting with everything the player already owns.

More powerful motor → Higher energy consumption → More batteries → Increased weight → Greater flotation requirements → Larger machine → Reduced maneuverability.

## Progression Without Feature Creep

For example, a construction game can progress from building a stable bridge, to building a movable bridge, to building interconnected structures using the same fundamental construction rules.

It does not need to introduce weather simulation, worker management, transportation networks, or resource spoilage to make construction harder.

## Interconnected Problem Complexity

For example, in a physics-based recovery game:

- Early game: Lift an object that is too heavy.
- Mid game: Lift and rotate an unbalanced object through a narrow opening without damaging it.
- Late game: Recover several connected objects with different weights, structural strengths, buoyancy, and movement constraints simultaneously.

Adding more lifting power might solve the early problem but make the later problem worse by creating excessive tension or unwanted rotation.

## Abstraction Over Realism

For example, if the game is about constructing buildings, it does not necessarily need to simulate:

- Workers transporting construction materials.
- Weather affecting construction.
- Material degradation.
- Individual construction processes.
- Temperature and humidity.

These may be realistic, but realism alone does not justify their implementation.

## Theme Appeal

For example, constructing sophisticated machinery to recover underwater cargo may offer deep combinatorial decisions and increasingly complex engineering problems. However, recovering industrial cargo may not be an inherently compelling activity for the intended audience.

# Output Guidelines

- Be concise and information-dense. Avoid repetition, generic explanations, and unsupported claims.
- Prioritize concrete gameplay examples over abstract descriptions.
- Establish rules internally before designing examples, but present gameplay before explaining rules.
- The reader should understand how to play without consulting later sections.
- Prioritize gameplay, differentiation, difficulty progression, combinatorial depth, and decision audits.
- Keep theme descriptions, small loops, big loops, and fundamental rules brief.
- Follow the required output format. Do not add unrequested sections.

# Required Output Format
Output in a markdown block:

```markdown
# Game Overview

## Game Name

A short, understandable description of the game in one sentence.

**Genre:**
**Perspective:**
**Setting:**

## The Central Hook

Concisely explain the most interesting and distinctive gameplay idea.

# Actual Gameplay

- **What the player sees:**
- **What the player controls:**
- **Controls:** Specify actual player inputs and their effects.
- **What the player physically does:**
- **What the player is trying to achieve:**
- **What prevents them from achieving it:**
- **Example gameplay session:** Describe the first five minutes chronologically from the player's perspective: what they see, what they want, what they physically do, their available choices, and the consequences. Introduce mechanics naturally as they encounter them. Do not present detailed rules beforehand.

Use diagrams or concrete examples where they clarify the gameplay.

# Anti-Boredom / Differentiation Hook

## Theme Appeal and Novelty

- **What is the theme:** What is the core theme and appealing player fantasy?
- **What Makes It Fresh:** What makes the gameplay mechanically different from existing games?

## Closest Existing Games

- **Closest Existing Games:** Research comparable games and identify their relevant mechanics. Rank and compare them according to the criteria established in the design principles.
- **Why Play This Instead:** Explain what this design offers that its closest competitors do not.

## Perceptible Progression and Escalation

- **Within a Small Loop:** Describe how the experience changes visually, audibly, or mechanically as actions, combinations, and results accumulate. Give a concrete example of how an exceptional result differs from an ordinary result.
- **Across Big Loops:** Describe what the player sees, hears, does, and manages in the early, mid, and late game. Explain how the changes express actual progress and the consequences of previous decisions.
- **Anti-Boredom Value:** Explain how these changes make the experience feel fresh and satisfying rather than merely repeating the same activity with larger numbers. Distinguish perceptible progression from increasing decision or problem complexity.

# Loops & Progression

## Small Loops

Describe the moment-to-moment gameplay loop. Use a concise decision (choose what to do) → consequence sequence and a concrete example. Avoid abstract explanations and repeating earlier sections.

### Loop N
- **The Problem:** What negative emotion or obstacle is the player solving?
- **Why It Feels Like Theirs:** Why does the player care and take ownership of solving it?
- **The Decisions:** What meaningful decisions does the player repeatedly make?
- **The Upgrade:** What new ability, tool, knowledge, or resource does the player gain?
- **How It Gets Harder:** How does the next iteration require a more sophisticated solution?
- **The loop:** Decisions → Consequences → Upgrades → How It Gets Harder.

Examples of small loop descriptions:
- Balatro: Choose cards to fight → Choose upgrades to improve cards → Enemies become more challenging.
- Stacklands: Choose packs to buy → Choose resources and structures to create or upgrade → More complex interactions and resource management challenges emerge.

## Big Loops

Describe the long-term progression loop. Use a concise progression sequence and a concrete example. Avoid unnecessary parallel progression systems and repeating earlier sections.
Show where the small loops fit into the big loop and how they contribute to long-term progression.

- **Long-Term Problem:**
- **Long-Term Goal:**
- **Progression:**
- **How Small Loops Contribute:**
- **How the Player's Capabilities Evolve:**
- **The loop:** Example below

Examples of big loop descriptions:
- The Witcher 3:
  - Big loop: Go to new area to find Ciri → Complete quests to gain experience, money, and items (this is the small loop inside the big loop) → Getting closer to Ciri.
  - Small loop: Choose which quests to pursue → Choose how to approach each quest → Choose what to upgrade with the rewards → Monsters and quests become more challenging.

## Concrete Difficulty Progression

### Early Game

- Exact problem.
- Available tools.
- Interacting constraints.
- Possible solutions and their consequences.
- Required decisions.

### Mid Game

- Exact problem.
- Available tools and upgrades.
- Interacting constraints.
- Possible solutions and their consequences.
- Why early-game solutions are insufficient.
- New decisions introduced.

### Late Game

- Exact problem.
- Available tools and upgrades.
- Interacting constraints.
- Possible solutions and their consequences.
- Why mid-game solutions are insufficient.
- New decisions introduced.

Explain how the problems become structurally more complex rather than simply numerically harder.

# Decisions & Decision Complexity

## Core Mechanics & Combinatorial Depth

- **Fundamental Rules:** Define the rules that produce gameplay.
- **Available Gameplay Elements or Actions:** Explain their individual functions.
- **Interactions:** Explain how these gameplay elements and actions affect one another.
- **Emergent Solutions:** Demonstrate different combinations that produce fundamentally different outcomes.
- **Meaningful Complexity:** Explain why the optimal solution is difficult to discover.
- **Example:** Show multiple viable solutions to the same concrete problem and explain their advantages, disadvantages, and consequences.

## Upgrade System

For each major upgrade, explain:

- What problem it helps solve.
- What new capability it introduces.
- How it interacts with existing mechanics.
- What previously impossible solutions it enables.
- What new decisions or trade-offs it introduces.

## Decisions & Decision Audit

Assign each major decision a consistent ID (D1, D2, etc.). Reference these IDs in gameplay examples and progression scenarios. If a summary table is included, its entries must exactly match the detailed audits.

For each key decision:

- **Decision:** Name and context of the choice.
- **Options & Consequences:**
  - Option A → Consequence.
  - Option B → Consequence.
  - Additional viable options and combinations.
- **Rule 1 — Not picked in every situation:** Pass, provisional pass, or fail. Explain why.
- **Rule 2 — Meaningfully different consequences:** Pass, provisional pass, or fail. Explain why.
- **Optimal Choice:** Demonstrate which options become optimal in different concrete situations and why.
- **Many Meaningful Options:** Explain the breadth of viable approaches.
- **Many Situations:** Explain how circumstances change the decision.
- **Randomness:** Explain how available options or situations vary.
- **Interactions:** Explain how other decisions and mechanics affect the optimal choice.
- **Decision Depth Verdict:** Explain whether the choice requires meaningful reasoning or reduces to an obvious rule.

## Dominant Strategy Audit

- What strategies are most likely to become universally optimal?
- Why might players repeatedly use them?
- In which concrete situations do those strategies fail?
- What natural trade-offs prevent them from invalidating other strategies?

# Design Validation

## Minimum Viable Prototype

- What is the smallest playable version that tests the core mechanic?
- What features are essential?
- What features should be excluded until the core mechanic is validated?
- What gameplay scenarios should be tested?
- What observable player behaviors would indicate that the design succeeds?
- What results would indicate that the core mechanic needs redesigning?

## Unresolved Design Problems

Identify genuine weaknesses, untested assumptions, technical risks, potential sources of boredom, and similarities to existing games. Distinguish design and validation risks from implementation effort. Assess technical risks under AI-assisted development assumptions; do not treat complex programming alone as a design weakness.

Do not manufacture positive evaluations.

The goal is not to defend the design. The goal is to discover whether the game is worth making.
```