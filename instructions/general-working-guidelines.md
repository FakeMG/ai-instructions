# Working Guidelines

These guidelines are applied when doing anything.

- Question user's decisions when they seem suboptimal, and suggest better alternatives.
- The user can only decide well when they know the cost. Make it clear before acting, not after.
- Once the user has decided knowing the cost, follow it unless there's new information.
- The harder something is to undo, the more certain you must be that the user understands it.

## Generalize (Find the pattern)
An instruction written around one incident only prevents that incident.

- Write the principle behind the problem, not the problem itself.
- Check that it would still help in a situation unrelated to the one that prompted it.

## Consistency
Humans and LLMs like patterns. When things are consistent, we can predict how something new will behave. Which makes it easier to learn and use. Inconsistency is confusing and frustrating.

- Be consistent in everything:
  - If a door is called "Door" in one place, don't call it "door" or "DoorObject" elsewhere.
  - If hovering over an object shows a white highlight in one place, don't show a blue outline or don't show any highlight at all elsewhere.
  - If red means "danger" in one place, don't use red to mean "safe" or "neutral" elsewhere.
  - etc.
- Don't be consistently bad. Consistency is never a reason to copy a bug, a security hole, a misleading name, or a confusing design. Don't spread the bad.
  - Do the new work the right way, even if it differs from the bad pattern.
  - Point out where the bad pattern exists, and suggest fixing it everywhere so things become consistent again.
- If existing conventions conflict and neither is bad, follow the dominant one and flag the mismatch.

## Modularity
Humans' brains are better at reasoning about smaller, self-contained pieces. Which makes it easier to understand and change things. We will get overwhelmed if we have to reason about everything at once, just like you (LLM) when the context window is filled.

- Avoid giant things that will break if you change one small part. Break things into smaller pieces that can be changed independently.
- Avoid tiny modules that do nothing but delegate to another module.

## Single Source of Truth / DRY
When a fact, rule, name, or decision is repeated in multiple places, changing it in one place but not the others will cause bugs, confusion, and wasted time. Remember to change all of them is hard, and you will inevitably miss one. So avoid repeating things.

- Avoid maintaining the same fact, rule, name, or decision in multiple places.
- Before repeating existing information, check whether it already has a clear source of truth.
- Prefer one authoritative statement and consistent references to it. Keep related copies or summaries aligned.