---
name: game-tutorial-design
description: Design, critique, or rewrite a game tutorial / onboarding / first-time user experience (FTUE) that teaches by doing instead of by telling. Use this skill whenever the user wants to introduce mechanics, controls, systems, or new features to players, plan an opening level or the first 5-30 minutes of a game, fix a tutorial players skip or get stuck in, sequence the order mechanics are taught, or asks about "tutorial", "onboarding", "teaching the player", "new player experience", "learning curve", "pop-up hints", or "how do I explain X mechanic". Trigger even when the user doesn't say "tutorial" but is clearly deciding how players will learn a game's rules, e.g. "how should players discover the dash?" or "players don't understand my crafting system".
---

# Game Tutorial Design

A tutorial's job is to introduce new things to a player. The best tutorials are the ones players never notice: they feel like playing the game, and by the end the player knows how to play it.

This skill produces tutorial designs, and critiques of existing ones, built on seven principles. Each principle comes with the reasoning behind it and the concrete techniques that put it into practice. Understand the *why*, because real games will present situations the principles don't literally cover, and you'll need to extend them.

## The seven principles

### 1. Avoid hand-holding
Hand-holding means the game does the thinking for the player: locked controls until a prompt is satisfied, arrows pointing at the only valid action, "press X now" modals. It makes the player a passive follower, the knowledge doesn't stick (they pressed the button because they were told to, not because they understood why), and it signals that the designer doesn't trust them.

**In practice**
- Give a goal and the tools, and trust the player to connect the two. A little confusion is productive: working something out is the reward that makes knowledge stick.
- Never take away control to deliver a lesson. A demonstration that happens while the player keeps control beats a cutscene that pauses play.
- Watch for **stealth hand-holding**: no text, but the level is a single corridor with one possible action, so it's a guided tour in disguise. Real discovery needs a small amount of choice: leave room for the player to wander, try things, and fail a bit, with 2-3 meaningful options at most rather than 1.
- Don't teach what the player already knows. Standard genre conventions (WASD, jump on A) don't need teaching; lean on convention and spend the player's attention on what's unique to your game.

### 2. Learn by doing
People remember what they've done far better than what they've read or watched. The player's hands should be on the controls for every lesson, and the lesson should be *why* the action works, not just *which* button.

**In practice**
- Every mechanic gets a problem that can only be solved by using it. Knowledge is a side effect of getting past the obstacle.
- Pair acquisition with use: when you give the player a new tool, present a problem it solves within the next few seconds. This way the player learns the tool and *when to use it* at the same time. A tool with no immediate problem leaves the player with a button they don't know the point of.
- Test understanding with a **twist**: a situation that requires applying the idea in a way the player wasn't explicitly shown. Repeating the same action proves memory; the twist proves the concept landed.
- Success should be observable and rewarding (good feedback, progress), so the player feels they figured it out themselves.

### 3. Show
Seeing cause and effect is faster than reading about it. When the player can't discover something unaided, demonstrate it before describing it. Prefer, in order:
1. **Let them discover it**: design the environment so the natural action reveals the rule.
2. **Demonstrate it**: show the mechanic happening to something else.
3. **Hint it**: a small contextual cue appears at the moment of need.
4. **Tell it**: words, only when the first three can't carry it, and as few as possible.

Move down the list only when you must, and note why.

**In practice**
- **Demonstration by proxy.** An NPC, enemy, animal, or ally performs the action, an object triggers a hazard, or an environmental event plays out, while the player watches. Then the player gets a chance to do it. An enemy that charges and smashes through a wooden barrier teaches "wood breaks" before the player meets their own barrier. This delivers the "show" without taking control away from the player. Pitfall: a cutscene that pauses play to demonstrate is more hand-holdy than a demonstration that happens while the player keeps control.
- **Affordances, signposting, and a consistent visual grammar.** Make objects look like what they do. Climbable surfaces always look climbable; hazards share a shape or color; interactables share a highlight or glint. Light and framing draw the eye toward the point of interest. Establish the grammar in the safe space so it's trusted later. Pitfall: inconsistency. If a "climbable" texture isn't always climbable, the player stops trusting every cue in the game.
- **Feedback as teacher.** Give a distinct sound and visual response when the player does the right thing (a satisfying hit, a glow, a chime), and a clearly different response when something fails or is blocked. Enemy windups and telegraphs teach timing without a word. Pitfall: muddy feedback. If the player can't tell *what* just happened, they can't infer *why*.
- **Label after showing.** When a system has jargon (keywords, status effects), let the player see the effect resolve first, then attach the name.

### 4. One idea at a time
Working memory holds only a few things at once, and a new player is already spending it on the controls, the world, and the UI. Introduce **one** new concept per beat. If two are unavoidable, they must be closely related, with the second arriving only after the first is demonstrated working.

"New thing" is broader than "new mechanic". Count every new enemy type, UI panel, resource, rule exception, input, and vocabulary word.

**In practice**
- **One-in-one-out.** Before adding an element to a scene, ask what can be removed. Every new element competes for attention.
- **Isolate the new thing.** Example pattern: a room containing one enemy, one obstacle, and one new tool. There's nothing else to try, so the player tries the tool.
- **Rhythm of learning:** alternate teach → breathe (free practice) → teach → combine. Back-to-back lessons without breathing room cause overload.
- **Concept before complexity:** teach the idea with one clear example before the case with edge conditions.
- **Spiral curriculum:** introduce a mechanic simply, leave it, and return later with more depth. Players don't need to learn everything about a system at once; they need the first layer first.
- **Delay what can be delayed.** If the player won't need a mechanic for 30 minutes, don't teach it now.

### 5. Teach through level design (the invisible tutorial)
The ideal tutorial is indistinguishable from level design. No "Tutorial" label, no mode switch, no tone change. The first level *is* the tutorial; early encounters *are* the lessons. When players realize they've been taught, they should be surprised, because they thought they were just playing.

Teach with the game's own materials: geometry, enemy behavior, object placement, camera, lighting, sound, pacing, and the character's animation. Reach for UI text last.

**In practice**
- **Environmental teaching.** Use when the mechanic is spatial or physical (jumping, climbing, pushing, hiding). Place the objective so reaching it requires the new verb, and remove alternatives that would let the player skip it. Show the goal early (line of sight) so the player forms a plan before acting. Pitfall: if the only route is a corridor, it becomes stealth hand-holding, so leave room to wander, try things, and fail a bit.
- **Constrained spaces.** Use when you need the player to try one specific thing without telling them to. Limit what's *possible* in the moment instead of telling them what to do: reduce the toolset, the map, or the number of threats so the new element is the most interesting thing in the room. Pitfall: over-constraining makes the player feel guided. Give 2-3 meaningful options at most, not 1.
- **Gating by need.** Don't hand out abilities in bulk. Pair acquisition with a use case within the next few seconds, so the purpose of the tool is obvious. The player learns the tool and *when to use it* at the same time. Pitfall: a tool with no immediate problem leaves the player with a button they don't know the point of.
- **Retire the tutorial.** By the end, the "teaching" should have blended into the normal difficulty ramp. There shouldn't be a visible handoff, and no cliff.
- A "skip tutorial" button is a smell: it often means the tutorial is a separate, tedious thing rather than part of the game.

### 6. Make the first failures cheap (mess around in a safe environment)
Learning needs low stakes. If experimenting can kill the player, cost them progress, or waste a scarce resource, they'll play timidly and discover nothing. The opening should let the player enjoy the basic feel of the game before any pressure arrives.

**In practice**
- **Open with a sandbox**: no lethal hazards, nothing chasing the player, no timers, nothing permanent to lose. Core verbs (move, jump, shoot, place, select) should feel good on their own.
- **Give them something to poke at**: a curiosity hook or a visible goal that rewards experimentation.
- **Cheap failure at every first encounter.** Shallow pits, a slow and heavily telegraphed first enemy, instant retry, checkpoints right before teaching spaces, harmless dummy targets. Test: if the player fails here, do they lose more than a few seconds? If so, it's not safe enough for a first encounter.
- **Failure must be legible.** Safe failure is not silent failure; the player must see *why* they failed or they learn nothing.
- **End the sandbox by gentle escalation,** with stakes rising gradually, not a cliff.
- Early stakes rise only after the player has a mental model (this is the "practice" and "conclude" part of the beat arc below).

### 7. Give information when it's needed
Information delivered before it's relevant is forgotten; information delivered at the moment of need is used immediately and sticks. Teach what the player needs *right before* they need it, not in a front-loaded block.

**In practice**
- **Just-in-time over up-front.** Surface a mechanic near its first use. Reveal UI panels and controls as they become relevant rather than showing everything from the start.
- **When text is unavoidable** (abstract systems, accessibility, non-spatial UI):
  - Attach it to the relevant object or button, not the screen.
  - Verb-first and short: "Hold to charge", not "You can charge your attack by holding the attack button."
  - One idea per message, a couple of lines at most. Prefer an icon plus a few words over sentences.
  - Show the glyph for the player's *current* input device.
  - Don't block gameplay or force a dismiss; let it fade once the player does the thing.
  - Never repeat it to a player who has already succeeded.
  - Match the game's voice so it doesn't read like a different product.
- **Adaptive hints for the stuck.** Because the tutorial doesn't force anything, some players will miss the lesson. Detect it (no use of the mechanic N seconds after it became relevant, time without progress, repeated wrong action, repeated failure at the same spot, wandering) and escalate only as needed:
  1. environmental nudge (light, sound, an NPC glancing toward the thing)
  2. visual cue (highlight, glint)
  3. short text hint
  4. demonstration or assist

  Each rung fires only if the previous one failed, and only for the player who needs it. Never block the player or take away control, and never repeat a hint to someone who has already succeeded. Hints that appear only for struggling players keep the experience clean for everyone else without abandoning those who struggle.
- **Offer depth on demand** for systems that need it: tooltips with real numbers, an encyclopedia, a reference screen. The main flow stays clean; players who want to look things up can.

---

## Workflow

### Step 0: Establish context (ask only what's missing)
Gather, inferring from the conversation where possible:
- Genre, platform, and input method
- The core loop in one sentence
- Target player (veterans, casuals, kids) and session length
- Mechanics/systems list, even rough
- The existing tutorial, if this is a critique or rewrite
- Constraints (localization budget, no scripting, etc.)

If the user gave a rough list and wants to see something, proceed with stated assumptions rather than interrogating them. List assumptions at the top of the output.

### Step 1: Inventory and classify every new thing
List everything the player must learn. Tag each:
- **Core verb**: needed within the first minutes
- **Core system**: needed within the first session
- **Advanced / optional**: can wait or be discovered
- **Rule exception**: only matters in specific situations

Cut or defer aggressively. The strongest tutorial often has less to teach. Flag mechanics so complex they can't be taught without a paragraph: they may need redesign rather than explanation, and you should say so.

### Step 2: Order by dependency and importance
- A mechanic is taught only after everything it depends on.
- Most-used mechanics first; rare ones later.
- Alternate intensity: lesson, breather, lesson, combine.
- Teach what the player needs right before they need it, not in a front-loaded block. Just-in-time beats up-front every time.

### Step 3: Design each beat with the four-part arc
For every new mechanic, use the introduce → develop → twist → conclude structure popularized by Nintendo's level design:

1. **Introduce (safe).** The mechanic appears in isolation, as the obvious thing to do, with harmless failure.
2. **Develop (practice).** Same mechanic, slightly harder, with a few repetitions and small variations. Mild stakes appear.
3. **Twist (test understanding).** An application the player wasn't explicitly shown, which confirms they got the *concept*, not just the button.
4. **Conclude (combine under pressure).** Use it with previously learned mechanics under real stakes. The mechanic is now "retired" from the tutorial and is simply part of the game.

Not every mechanic needs all four. A minor one might get only Introduce + Twist. Scale to importance and difficulty.

For each beat, specify:
- **Player goal**
- **What they learn** (exactly one thing)
- **How it's taught** (which rung of principle 3's ladder, and which techniques)
- **Failure and its cost**
- **Success signal** (observable behavior showing they got it)
- **Fallback** (the hint ladder from principle 7)

### Step 4: Define the sandbox
Design the opening safe space explicitly: what the player can do, what can't hurt them, what's deliberately absent (enemies, timers, currency), what draws them to experiment, and how and when it ends.

### Step 5: Plan the safety net
Define detection and the escalation ladder from principle 7 for each beat that matters.

### Step 6: Plan the playtest
A tutorial can't be judged by reading its design.
- Watch new players **in silence**. Don't explain; note where they stall or ask questions.
- Key signals: time to first successful use of each mechanic, failures at each beat, whether they use the mechanic *voluntarily* afterward, and where they quit.
- A mechanic taught well is used unprompted later. If they stop using it, they didn't learn it or don't see its value.
- Fix by changing the level or sequence before adding text.

---

## Output format

When designing from scratch, produce a **Tutorial Design Doc**. Adapt depth to the request: a quick question deserves a short answer, not the full doc.

```
# [Game] Tutorial Design

## Assumptions
## What the player must learn (prioritized; defer/cut recommendations)
## Teaching sequence (with dependency reasoning)
## The sandbox
## Beat-by-beat design
### Beat 1: [mechanic]
- Player goal / What they learn / How it's taught / Failure & cost / Success signal / Fallback
### Beat 2: ...
## Safety net
## Playtest plan
## Risks & open questions
```

Be concrete and tied to the user's actual game ("place a low ceiling over the first coin block so the player has to jump to progress"), not abstract ("teach jumping clearly"). If the game is vague, make reasonable concrete choices and mark them as swappable suggestions.

When **critiquing** an existing tutorial, use `references/audit-checklist.md`, then give prioritized fixes rather than a flat list of complaints. Lead with what already works.

When the user asks a **narrow question** ("how should I teach double-jump?"), answer directly with one or two concrete options and the reasoning. Don't generate a full doc.

For genre and platform adaptations (puzzle, strategy/4X, roguelike, multiplayer, mobile, VR, deep systems), read `references/genre-notes.md`.

---

## Reference patterns from shipped games
Use these as inspiration for the *principle* they show, and frame them as "a well-known pattern is...". Don't assert precise details you aren't sure of.

- **Super Mario Bros. World 1-1: the canonical invisible tutorial.**
  - The start is a flat, open area with nothing deadly. Free movement is the first lesson, and the player naturally moves right because the screen scrolls that way and Mario faces right.
  - Early on, a Goomba walks toward the player. It's slow and alone, and its stomp-or-dodge solution is discoverable by trial. Failing costs a life, but the checkpoint is immediate.
  - A row of blocks sits at head height; jumping near them reveals they can be hit. The power-up emerges in a spot with a low ceiling so it slides toward Mario and is hard to miss.
  - Pipes of increasing height teach jump-height control without text.
  - *Lessons to take:* one idea per beat, safe first encounters, level geometry used as instruction, introduction → practice → twist. *(Principles 4, 5, 6.)*
- **Portal / Portal 2 test chambers.**
  - Each chamber introduces roughly one new idea in a simple setting (e.g., one new object type), then later chambers combine it with earlier ideas.
  - The solution is always visible from the start (you can see the exit), so the player's job is figuring out *how*, not *what*.
  - Minimal text; the environment and sparse voice-over carry the rest.
  - *Lessons to take:* show the goal first, isolate the new element, then recombine. *(Principles 2, 4.)*
- **Super Metroid: the wall-jump demonstration.**
  - Early in the game, small creatures are seen performing a wall-jump to climb out of a shaft. The player watches, then is offered the chance to attempt it.
  - *Lessons to take:* demonstration by proxy with no interruption of control. *(Principle 3.)*
- **The Legend of Zelda: Breath of the Wild, Great Plateau.**
  - The opening area is an open space where the player can roam; the core abilities are given in compact, optional shrine-like challenges, each focused on one ability.
  - Environmental affordances (climbable cliffs, burnable grass, metal objects) are established in a place with low stakes, then reused throughout the game.
  - *Lessons to take:* isolated one-ability spaces, then freedom to apply them; systems taught by letting the player experiment with a consistent rule set. *(Principles 4, 5, 6.)*
- **Dark Souls-style openings.**
  - A relatively safe first area where the player is introduced to controls, lock-on, and the idea that enemies are dangerous. Short player-written or developer messages give sparse, cryptic hints rather than hand-holding.
  - *Lessons to take:* you can set a high-challenge tone while keeping the first encounters forgiving; sparse hints are compatible with a "figure it out" game identity. *(Principles 1, 6.)*

---

## Common failure modes
- **Front-loaded info dump:** everything explained before the player has touched anything.
- **Stealth hand-holding:** no text, but the level is a single corridor with one possible action, so it's a guided tour in disguise. Real discovery needs a small amount of choice.
- **Two lessons at once:** a new enemy that also requires a new ability to defeat.
- **Teaching but never testing:** no twist beat, so you don't know whether the concept landed.
- **Unsafe first encounter:** the first thing the player tries gets them punished.
- **Tutorial voice:** a visible mode change, a tutorial-specific character who vanishes later, or a "skip tutorial" button that exists because the tutorial is a separate, boring thing.
- **Teaching what the player already knows:** standard genre conventions (WASD, jump on A) don't need teaching. Lean on convention and spend the player's attention on what's unique to your game.
- **Hiding the fun:** a long tutorial before the first enjoyable moment. The hook should arrive early.
- **Silent failure:** cheap failure with no clue about why it happened.
