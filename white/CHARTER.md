# CHARTER.md: White belt project

**Learner:** Marianna Trematerra · **Track:** developer · **Belt:** white · **Hour floor:** 10 h (may be done in one day; LOG.md shows the hours)
**Project:** Checked weekly meal planner
**Human tutor:** Jorge Rosa · **Signed (date):** 10/12/2026
**Named person:** Marianna's boyfriend, the other half of the couple the plan is for

## The problem

A couple in their 20s both decide what to eat. Without a plan they fall back on ready-made or store-bought meals. Their constraints are time and budget. A language model can write a week of "nutritious, easy, cheap" meals in seconds, but its calories, macros and prices are its own say-so: it will state "520 kcal, €3.10" just as confidently when it is wrong. This project builds a planner that does not trust its own numbers. Every figure is checked against a public source of truth, and every miss is recorded with the reason the model got it wrong.

## Sources of truth

- **Nutrition:** INSA's food composition table on PortFIR (https://portfir.insa.min-saude.pt/), downloaded Excel, values per 100 g of edible portion. A model figure is **wrong** if it is more than **10%** off the computed value.
- **Price:** Continente Online (https://www.continente.pt/), ingredient prices recorded by hand with the date. A model figure is **wrong** if it is more than **15%** off.

## What "done" means

The tool has generated one full week (14 lunches and dinners) from a written brief. Every meal's kcal, protein, carbs, fat and €/portion has been checked against the sources above and marked pass or fail. All four non-negotiables below are met, with evidence in the hand-in pack. At least 10 hours of work are logged. Everything is in the `white/` folder of the private `kuzushi` repository, with CHARTER.md (unchanged), BRIEF.md and LOG.md beside the work. No work data, no personal health data: only public sources and the couple's own plan.

Out of scope (dropped by the learner before signing): cooking and timing meals, a second week, and measuring real use.

## Grading

Each criterion is scored 0 (missing), 1 (partly met) or 2 (fully met), with quoted evidence from the hand-in pack. **Every non-negotiable must score 2.** Own criteria must reach at least 70% of their points (10 of 14). Demonstration (white belt): the tutor picks three claims from the work, you show the source for each, and the tutor challenges one.

## Non-negotiable criteria

**NN1 · The kuzushi repository (NON-NEGOTIABLE)**
2: private GitHub repo `kuzushi` exists with a `white/` folder holding CHARTER.md verbatim, BRIEF.md (what you told the agent, verbatim) and LOG.md; the hand-in shows the link, commit hash and file tree. 1: repo exists but a file is missing or altered. 0: no repo.

**NN2 · Explanation to a named non-technical person, with repeat-back on tape (NON-NEGOTIABLE)**
2: a written explanation plus a ~5-minute recording to your boyfriend (named in the hand-in) of how a language model is trained and why it invents facts, using real examples from this planner's limits log. On the same tape he repeats it back correctly in his own words: training on text, predicting the next token, and why that produces confident wrong numbers. 1: recorded but the repeat-back is missing, wrong, or only "yes, makes sense." 0: no recording.

**NN3 · Limits log: twenty model errors, each with the right reason (NON-NEGOTIABLE)**
2: LIMITS-LOG.md has ≥20 entries of things a model got wrong for you, drawn mainly from this planner's failed checks. Each entry has the prompt, the model's claim, the true value with its source, and the right reason: why the model got it wrong, not just that it did. Examples of reasons: raw vs cooked weight, assumed portion size, invented or discontinued product, stale price from training data, arithmetic across ingredients. 1: 20 entries but some reasons are missing or wrong, or fewer than 20. 0: no log.

**NN4 · Three models, same ten questions, one page (NON-NEGOTIABLE)**
2: the same ten meal-planning questions, each with a checkable answer (e.g. kcal per 100 g of a named food, the price of a named Continente product, protein in a named recipe portion), run on three different models (current ones, chosen using LMArena or Artificial Analysis). Raw answers are kept and each is marked against PortFIR or Continente. Then one page on where the models differed and why: training data and cutoff, web access or not, effort/reasoning setting, harness. Each prompt is run twice on at least one model to show run-to-run variation. 1: fewer than three models or ten questions, or the "why" page is missing. 0: not done.

## Own criteria

**O1 · The planner works.** From a brief in BRIEF.md (two people, weekly budget in €, max prep time in minutes per meal, dislikes), it produces 7 days of lunch and dinner, each with ingredients in grams per portion, the model's stated kcal/macros/€ per portion, and a shopping list.
2: one full week, all fields present. 1: fields missing or days missing. 0: no working planner.

**O2 · Ground truth in code.** A script reads the PortFIR Excel file and computes kcal, protein, carbs and fat per portion from the ingredient grams.
2: works for every ingredient in the week (any unmatched ingredient is listed with its manual mapping), and a test checks three meals you computed by hand. 1: works but has gaps or no test. 0: absent.

**O3 · Model vs truth, every meal.** A table of all 14 meals: model's claim, computed value, % difference, and pass/fail at 10%, per nutrient.
2: complete, with the fail rate per nutrient. 1: partial. 0: absent.

**O4 · Price and budget check.** Ingredient prices are recorded from Continente Online with the date; €/portion is compared with the model's estimate at 15%; the real basket total is compared with the budget in BRIEF.md.
2: all ingredients priced and dated, all comparisons made, budget verdict stated. 1: partial or undated. 0: absent.

**O5 · Same brief, three runs.** The identical brief is run three times on the same model and settings. Record how the plans differ and how much the model's own stated figures vary for the same or similar meals.
2: three runs kept, differences quantified, one paragraph on why outputs vary by design. 1: runs kept but not compared. 0: absent.

**O6 · Can the model check itself?** Give the model its own week-1 plan and ask it to verify its nutrition and price figures. Compare the errors it flags with the errors the ground truth found.
2: caught, missed and false-alarm counts reported, with one paragraph on why self-checking is not a source of truth. 1: done but not counted. 0: absent.

**O7 · Honest build record and hours.** LOG.md records what went wrong, what you redid and what you still don't understand, with timestamped work sessions totalling ≥10 hours; BRIEF.md is verbatim.
2: specific, checkable entries, and the hours are shown (an honest smooth build passes; an invented failure fails). 1: thin, generic, or hours missing. 0: missing.

## What the next belt adds

Yellow belt picks the spine from ten real job tasks. If this planner becomes one of them, yellow adds the brief → raw output → your edit → verdict record for each run, and real use (cooked meals, ready-meal count) can return as evidence there.
