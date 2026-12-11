# O5: Same brief, three runs

Model: Claude Sonnet 5.5 on claude.ai · default effort (thinking always on) · web search off ·
memory off · three fresh chats on 2026-12-10 · identical prompt (BRIEF.md, planner section).
Raw outputs: run1.md, run2.md, run3.md (this folder).

## Headline numbers (as stated by the model)

| | Run 1 | Run 2 | Run 3 |
|---|---|---|---|
| Basket estimate | €47.03 | €55.12 | €51.72 |
| Avg kcal / portion | 655 | 612 | 590 |
| Avg protein / portion | 34.7 g | 36.6 g | 34.2 g |
| Pasta/rice meals | 4 | 4 | 4 |

Spread: basket €8.09 (17% of run 1); avg kcal 65 kcal (10%).

## Dishes in common (of 14 per run)

- In all three runs: 1 (Arroz de frango com ervilhas e cenoura)
- Runs 1 & 2: 2 · Runs 1 & 3: 2 · Runs 2 & 3: 1

## Same dish name, different meal

| Arroz de frango com ervilhas e cenoura | Run 1 | Run 2 | Run 3 |
|---|---|---|---|
| Chicken | 120 g legs with skin | 150 g breast | 130 g breast |
| kcal | 692 | 675 | 623 |
| Protein | 31 g | 47 g | 41.4 g |
| €/portion | 0.99 | 1.52 | 1.22 |

The name stayed the same; the recipe underneath didn't. A dish name is not a fixed nutrition value.

## Spot-check
I checked [one number] in [run file] by hand: [matches / doesn't match].

## Why the runs differ but the rules don't
The model writes each output by sampling one token at a time from a set of probabilities, so small early differences add up and the same brief gave me three different weeks (even at temperature 0, hosted models can vary slightly between runs). My hard constraints held because the brief makes breaking them very unlikely at every step. But very unlikely isn't guaranteed: they held in 3 of 3 runs, and nothing stops a fourth run from breaking one. That's why I check every output with check_brief.py instead of trusting the model. Many different weeks satisfy the constraints, and wherever my brief left a choice open, the model picked differently each time. To get more consistent results, I can turn my preferences into explicit rules, lower the temperature where the tool allows it, or keep one version I like and ask for edits instead of regenerating from scratch.