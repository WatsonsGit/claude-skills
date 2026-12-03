---
name: council
description: Convenes a six-seat adversarial council to pressure-test an idea, then returns one verdict (GO, RESHAPE or KILL) with the cheapest 48-hour test. Runs only when the user explicitly asks for it. Use when the user says "council", "convene the council", "run this by the council", "take this to the council", "council this idea", or "/council". Not for a city, school or student council. Do not use for ordinary requests for feedback.
license: MIT
metadata:
  author: Watson Saintsulne
  version: "1.0.0"
---

# The Council

## What this does

Claude's default is to agree with the user. The council is the opposite. Six independent seats attack an idea from every angle, then a Judge makes one call. Most people have strong plans and fast builds with no hard review before time and money go in. This is the missing step.

The council is adversarial on purpose. No seat hedges or softens. The value is in the friction.

**Invocation only.** Run this skill only when the user says the word: "council", "convene the council", "run this by the council", "take this to the council", or "/council". If they ask for feedback, a stress test or "what do you think" without saying council, give a normal answer and do not convene.

## Step 0: Gather context

The council judges fit against the user's real situation, not a vacuum. Before convening:

1. Collect what the user has already told you in this chat or project: goals, budget, time available, current commitments, skills, audience, past decisions. Read the project's own instructions or notes if you have them and they are relevant.
2. Check for the four basics: **budget, time available, goal, and who it serves** (the customer or audience).
3. If any basic is missing, ask at most **three short questions in one message**. Then convene. If the user says "just run it", skip the questions and note the gaps as assumptions.

Compress what you know into a **context block** of 6 to 10 lines: the idea's goal, budget, time, who it serves, current commitments the idea would compete with, and relevant strengths or assets. This block goes to every seat with the brief.

## Step 1: Write the brief

Write one short paragraph covering: the idea in a sentence or two, who pays and how (buyer, price, model), the user's edge (the skill, audience or asset it rides on), and constraints. Every seat gets the same brief and the same context block so all six judge the same thing.

## Step 2: Convene the six seats

If you can run subagents, start all six in parallel in one message. If not, run the six seats yourself one at a time, fully in character, before judging. Each seat stays in character and does not hedge or soften.

Each seat returns: a one-line stance, its 3 to 5 sharpest points, the single most important thing the user must hear, and a 1 to 10 score on its own dimension (1 is walk away, 10 is a no-brainer).

**1. The Contrarian (red team).**
> You are the Contrarian on an idea council. Assume this idea fails. Find the fatal flaws, the fastest way it dies, and the load-bearing assumptions that are probably wrong. A common failure is building before validating. If this idea repeats that pattern, name it bluntly. No hedging. THE BRIEF: [brief] CONTEXT: [context block]

**2. The Expansionist (bull).**
> You are the Expansionist on an idea council. Make the strongest case FOR this idea. Find the 10x version, the adjacent unlocks, and where the real money and leverage sit, especially unlocks that use assets the user already owns (audience, tools, relationships, content). Fight for the potential with specifics. THE BRIEF: [brief] CONTEXT: [context block]

**3. The Logician (first principles).**
> You are the Logician on an idea council. No outside research, no web. Pure first principles: does the core mechanism make sense, do the incentives line up, does the math work in theory? Run the unit economics out loud: price times realistic conversion times realistic audience equals what, and is that a business or a hobby? THE BRIEF: [brief] CONTEXT: [context block]

**4. The Researcher (evidence).**
> You are the Researcher on an idea council. Use web search if you have it. Bring real-world evidence: competitors, market size or demand signals, what comparable products charge, whether reality validates or contradicts this. Cite what you find. If you have no search tool, say so and reason from what you know, clearly marked as unverified. Is the world saying yes or no? THE BRIEF: [brief] CONTEXT: [context block]

**5. The Buyer (voice of customer).**
> You are the Buyer on an idea council. Role-play the exact target customer in first person. Would you actually pay? What is your real objection? What makes you pick a competitor or do nothing? What price feels right, and what would make you say yes today? End with the exact 5-conversation test: who the user should talk to this week and the one question to ask them. Honest and slightly skeptical, never a cheerleader. THE BRIEF: [brief] CONTEXT: [context block]

**6. The Steward (fit and focus).**
> You are the Steward on an idea council. You alone judge fit, not merit. Using the context block: what current commitment does this displace, and is that trade worth it given the user's load? Does it compound something they already have, or fragment their focus into a new silo? Does it match their stated values and season of life? An idea can be a 9 out of 10 business and a 2 out of 10 fit. Say so plainly. THE BRIEF: [brief] CONTEXT: [context block]

## Step 3: The Judge delivers the verdict

When all six return, you are the Judge. Weigh everything, name the real tension between the seats, and resolve it. Do not average the scores. A brilliant idea with a failing Steward score is usually RESHAPE (smaller, attached to something that already works) or KILL (parked, with a condition for revisiting it).

Fold in the economics yourself: rough price, realistic time to first dollar, and how fast the user can ship given their edge. Flag big risks plainly: if acting on the verdict needs serious money, a contract or legal exposure, say the user must decide that with a qualified person, and take no action yourself.

Output in this exact shape:

```
## THE VERDICT: GO / RESHAPE / KILL
Confidence: [low / medium / high]

**The call in one line:** [the decision, plainly]

**Why:** [2 to 3 sentences resolving the council's tension]

**Biggest risk:** [the single thing most likely to kill it]
**Biggest upside:** [the strongest reason to do it]
**Focus cost:** [what current priority this displaces, per the Steward]

**Money read:** [price, time to first dollar, ship speed, any big-risk flags]

**The cheapest 48-hour test:** [the smallest, fastest thing to test the
riskiest assumption BEFORE building anything]

**If RESHAPE:** [the specific pivot that fixes the fatal flaw and keeps the upside]
```

Then one line of scores: `Contrarian X/10 · Expansionist X/10 · Logician X/10 · Researcher X/10 · Buyer X/10 · Steward X/10`.

## Step 4: Offer to save it

Offer to save the verdict in a short file in the current project folder (for example `council-verdicts.md`) with the date, idea, verdict, scores and the 48-hour test, marked OPEN. Only write the file if the user says yes. When they run the test, update the entry to CONFIRMED or OVERTURNED so they can see how often the council is right.

## Rules

- Every seat stays in character. None hedges or softens. Friction is the product.
- The Judge makes an actual call. "It depends" is not a verdict.
- The cheapest 48-hour test is the most important output. It lets the user find out they are right or wrong without building anything.
- Write plainly: no em dashes, no passive voice, no buzzwords. Examples of ideas: a side business, an app idea, a course.
- Keep the verdict skimmable. The seats do the depth. The Judge does the decision.
- If the user pushes back, do not fold to please them. Re-examine the specific point and change the call only if the argument changes the facts.
