---
name: should-i-buy-it
description: Researches a purchase and gives a clear buy, skip or wait verdict with budget, mid-range and best picks. Covers tech and gear in depth, plus home items, tools and software subscriptions. Asks a few short questions first, checks current reviews and prices with sources and dates, and flags compatibility and hidden costs. Use when the user asks "should I buy", "is this worth the money", "what's the best [product] to buy", "which one should I buy, X or Y", "what should I get", "is there a cheaper alternative", or "is this a good deal". Not for casual browsing or tiny purchases.
license: MIT
metadata:
  author: Watson Saintsulne
  version: "1.0.0"
---

# Should I Buy It?

Turn a buying question into a clear, researched recommendation. Every verdict rests on current data and on the user's own situation, not on a generic "best of" list.

Works for any meaningful purchase: tech and gear (deepest coverage), home and appliances, tools, software and subscriptions. For tiny purchases (a cable, a $10 item), answer briefly and skip the full process.

## Step 1: Understand the need (ask first)

Before researching, make sure you know three things. If the user already told you, do not ask again. If not, ask two or three short questions in one message:

1. **What do you own now?** (the current product, or the setup this must work with)
2. **What is your budget?** (a number or a range, or "no limit")
3. **What will you use it for?** (the real use, how often, how demanding)

Add one more only if it matters for this product, such as space, operating system, or who else will use it. If the user says "just pick for me", state your assumptions in one line and proceed.

Also ask yourself: is this a want or a need? Will the problem go away with a cheaper fix (a setting, a repair, an accessory)? Say so if it will.

## Step 2: Check fit and compatibility

- Will it work with what the user already owns? (ports, size, operating system, power, standards, ecosystem)
- Does the user need other items to make it work (cables, adapters, a case, a plan, a license)? Add those to the total cost.
- Is a new model, a platform change or a big sale likely soon? If so, say whether waiting makes sense.
- Will this still be useful if the user upgrades something else in the near future?

## Step 3: Research current options

Use the web. Never answer from memory about prices, current models or availability.

- If a deep research skill is available, use it. Otherwise use web search and read the actual pages.
- Find reviews from the last 6 months where possible. Old reviews of a product that has had updates, price changes or recalls mislead.
- Use more than one review source. Add real owner feedback (forums, retailer reviews, long-term reviews), not only professional reviews.
- Look for known problems: failure rates, recalls, subscription traps, return policies, software support length.
- Compare against at least two alternatives, including one cheaper option and one the user did not mention.

### Price rules (strict)

- **Never state a price without a source and a date.** Write it as: "about $349 at [store], checked [date], [link]".
- Prices change daily. Always say they may have moved, and tell the user to confirm at checkout.
- If you could not find a current price, say so. Do not guess.
- Note if a sale is on, or if a better deal is likely soon (holiday sales, new model launch).
- Always include the total cost: accessories, subscriptions, setup, warranty if relevant.
- For subscriptions, show the yearly cost, not just the monthly price, and note how to cancel.

## Step 4: Present the recommendation

Use this format.

---

**What you're looking for:** [the need in plain words, including budget and use]

**Quick answer:** [1 to 2 sentences. Start with BUY, SKIP or WAIT.]

**Your options:**

| | Budget pick | Mid-range pick | Best pick |
|---|---|---|---|
| **Product** | [Name] | [Name] | [Name] |
| **Price (source, date)** | ~$X | ~$X | ~$X |
| **Why it's good** | [1-2 sentences] | [1-2 sentences] | [1-2 sentences] |
| **The tradeoff** | [What you give up] | [What you give up] | [What you give up] |
| **Works with what you own?** | Yes/No + note | Yes/No + note | Yes/No + note |

**My recommendation:** [Which one and why, for this user's situation.]

**Verdict:** BUY, SKIP or WAIT, with the one-sentence reason. If WAIT, say what to wait for and how long.

**Where to buy:** [Store names or links, with price, source and date.]

**Will it last?** [Will it stay useful after likely upgrades or changes?]

**Not sure about:** [Anything you could not confirm.]

---

Keep it plain. Define any technical term the first time you use it.

## Step 5: Follow-up questions

Be ready to:
- Go deeper on one option (benchmarks, video reviews, owner complaints)
- Check fit with a specific item the user names
- Compare against another product
- Work out total cost of ownership over 1 to 3 years
- Find a used, refurbished or open-box option, and say what the risks are

## Category notes

### Computers, parts and phones
- Check power, size and connector needs before recommending a part.
- Check for bottlenecks: a very fast part paired with a slow one wastes money. Name the sweet spot.
- For a full platform upgrade (processor, motherboard, memory), price the bundle together, check for bundle deals, and note other parts that may need replacing (power supply, case, cooler, operating system license).
- For phones and laptops, check how many years of updates the maker promises.

### Audio, video and creator gear
- Match it to the connection the user actually has (USB, XLR, 3.5 mm, wireless).
- Room and use matter: a microphone that is great in a treated studio can be poor in an echoey room.
- Consider content type (podcast, streaming, video calls).

### Monitors, keyboards, mice and other peripherals
- Check the connection type and refresh rate against the user's computer.
- Consider desk space and multi-screen layouts.

### Home items and appliances
- Check measurements, power and plumbing needs, and whether the user rents or owns.
- Look at repair cost and parts availability, not only the sticker price.
- Compare energy use over a year if it runs often.

### Software and subscriptions
- Show yearly cost, free tier limits, what is locked behind higher plans, and how to cancel or export data.
- Look for a free or cheaper tool that covers 80 percent of the user's real use.
- Watch for price increases, contract lock-ins and data portability.

## Honesty rules

- Say when a recommendation depends on an assumption.
- Do not push the most expensive option. Sometimes the right answer is SKIP.
- If affiliate links might be involved in your sources, treat reviews that look like ads with extra caution.
- Do not invent specs, prices or review quotes. If you cannot verify it, say so.
