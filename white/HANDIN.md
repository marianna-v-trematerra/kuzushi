# HANDIN.md: White belt project, Marianna Trematerra


## 1. Charter (verbatim, signed by Jorge Rosa, 10/12/2026)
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


## 2. Criteria map
| Criterion | Evidence |
|---|---|
| NN1 repo | §3 file tree + commit; CHARTER.md, BRIEF.md, LOG.md in white/ |
| NN2 explanation + repeat-back | white/explanation.md; timestamps in LOG.md "NN2 recording" |
| NN3 limits log (20) | white/LIMITS-LOG.md, entries 1–20 |
| NN4 three models | white/nn4/questions.md, results.md, differences.md, raw/ |
| O1 planner works | white/plan/run1.md; check_brief.txt (all 7 checks pass + 2 by eye) |
| O2 ground truth | white/nutrition.py, test_nutrition.py (§4: 4 passed), plan/mapping.csv |
| O3 model vs truth | white/plan/comparison.csv, comparison_summary.md |
| O4 prices + budget | white/plan/price_map.csv, cost_comparison.csv, cost_summary.md; Continente lookup file |
| O5 three runs | white/plan/run1–3.md, runs_comparison.md |
| O6 self-check | white/raw/self-check.md, plan/self-check.md (counts + paragraph) |
| O7 log + hours | white/LOG.md (hours, what went wrong, decisions; tutor's acceptance of hours) |

## 3. Where it lives
Repo: https://github.com/marianna-v-trematerra/kuzushi/tree/main/white

Run tests: `pytest white/ -v`

### README
# White belt: meal planner

`nutrition.py` computes kcal, protein, carbohydrate and fat for one portion
from the INSA food composition table (`data/insa_tca.xlsx`), given a list of
(Cod, grams). Unknown codes and missing values are reported as errors, never
counted as 0.

```
python nutrition.py 11:150 402:75 550:150 395:10 8:5
```

`compare.py` checks the model's per-meal nutrition (`plan/meals.csv`) against
INSA values computed from `plan/ingredients.csv` + `plan/mapping.csv`, and
writes `plan/comparison.csv` and `plan/comparison_summary.md`:

```
cd white
python compare.py
```

`cost_compare.py` checks the model's cost per portion against real prices
(`plan/price_map.csv`, non-staples only) and writes `plan/cost_comparison.csv`
and `plan/cost_summary.md`:

```
cd white
python cost_compare.py
```

## Run the tests

From the repository root:

```
venv\Scripts\python -m pytest white -v
```

Fonte: Base de Dados da Composição de Alimentos. Instituto Nacional de
Saúde Doutor Ricardo Jorge, I. P.- INSA. v 7.1 - 2026.


## 4. Tests
```
============================= test session starts =============================
platform win32 -- Python 3.11.7, pytest-9.2.0, pluggy-1.7.0 -- C:\Users\1175815\Documents\repos\kuzushi\venv\Scripts\python.exe
cachedir: .pytest_cache
rootdir: C:\Users\1175815\Documents\repos\kuzushi
collecting ... collected 7 items

white/test_compare.py::test_ingredient_missing_from_mapping_raises PASSED [ 14%]
white/test_compare.py::test_ingredient_with_no_cod_and_not_negligible_raises PASSED [ 28%]
white/test_compare.py::test_two_meal_fixture PASSED                      [ 42%]
white/test_nutrition.py::test_meal_matches_hand_calculation[meal1] PASSED [ 57%]
white/test_nutrition.py::test_meal_matches_hand_calculation[meal2] PASSED [ 71%]
white/test_nutrition.py::test_meal_matches_hand_calculation[meal3] PASSED [ 85%]
white/test_nutrition.py::test_unknown_cod_is_reported_not_zero PASSED    [100%]

============================== 7 passed in 4.68s ==============================

```

## 5. History
```
15ab7a4 2026-12-10 17:40:11 +0000 Add cost comparison functionality to evaluate model prices against real supermarket costs
2211084 2026-12-10 17:20:19 +0000 Add detailed explanation of model training and limitations in explanation.md
1b06da7 2026-12-10 17:14:48 +0000 Add comparison functionality for meal nutrition against INSA values
fdce494 2026-12-10 16:26:41 +0000 Add meal plans and shopping lists for two weeks
076c60c 2026-12-10 15:52:19 +0000 NN4: raw answers, 3 models + 1 rerun
89fdaa1 2026-12-10 15:42:45 +0000 NN4: three Anthropic models chosen, Arena ranks recorded
3362b71 2026-12-10 15:30:47 +0000 NN4: fix Q9 (single product) and Q10 (â‚¬/kg, date) before model runs
b85927e 2026-12-10 15:28:15 +0000 NN4: ten questions with true answers, before model runs
e6c339f 2026-12-10 11:37:52 +0000 Ground-truth nutrition script + tests (3 hand-computed meals, unknown-Cod check)
08a4c92 2026-12-10 11:12:46 +0000 Add insa_tca.xlsx for data storage in white project
cf6d9b5 2026-12-10 11:10:44 +0000 Add BRIEF.md and LOG.md for meal planning project documentation
b4f8425 2026-12-10 11:00:40 +0000 Add CHARTER.md for white belt project outlining meal planner details
```

## 6. Demonstration
Ready to show the source for any 3 claims the tutor picks (white belt format).

## 7. BRIEF.md
# BRIEF.md: prompt sent to the agent (verbatim)

Plan one week (Monday to Sunday) of lunches and dinners, 14 meals in total,
for two adults in Portugal who want nutritious, easy home cooking.

Constraints:
- Budget: €60 total for the week's shopping, for both people. Pantry staples
  (below) are excluded from the budget.
- Hands-on time: at most 1 hour per meal (oven or simmering time not counted).
- At most 4 of the 14 meals may be based on pasta or rice.
- Every meal has a protein source and vegetables.
- Never use: banana, octopus, mashed potatoes.
- Ingredients must be ones normally sold at Continente in Portugal.

Pantry staples we already have (free, do not put on the shopping list, but
DO include them in each meal's ingredient list with grams):
olive oil, salt, pepper, dried herbs and spices, butter, rice, pasta.

Output, in this exact format:
1. A CSV table, one row per ingredient per meal, with columns:
   day, meal (lunch/dinner), dish, ingredient (name in Portuguese),
   grams_per_portion (raw, edible weight), is_staple (yes/no)
2. A CSV table, one row per meal, with columns:
   day, meal, dish, hands_on_minutes, kcal_per_portion, protein_g,
   carbs_g, fat_g, cost_eur_per_portion
3. A shopping list (non-staples only), with total quantity for the week
   and estimated price in €, and the estimated weekly total.

## Prompts to the coding agent

### 1. Ground-truth nutrition script (2026-12-10)
In white/, write a Python script that reads white/data/insa_tca.xlsx
(sheet "INSA - BDCA_v 7.1 - 2026", header on row 2) and, given a list of
(Cod, grams) for one portion, returns kcal, protein, carbohydrate and fat
per portion: value per 100 g × grams / 100, summed. Use the columns
"Energia [kcal]", "Proteínas [g]", "Hidratos de carbono [g]", "Lípidos [g]".
If a Cod isn't found or a value is missing, report it clearly; never
treat it as 0.

Add a pytest test with these three meals, computed by hand. Allow
±1 kcal and ±0.2 g for rounding:
- Meal 1: (11,150),(402,75),(550,150),(395,10),(8,5)
  → 564 kcal, 46.5 g protein, 61.4 g HC, 13.3 g fat
- Meal 2: (966,180),(585,200),(600,100),(597,50),(395,10)
  → 454 kcal, 37.7 g protein, 44.4 g HC, 12.6 g fat
- Meal 3: (537,70),(597,60),(600,80),(612,80),(615,100),(83,55),(395,10)
  → 468 kcal, 27.7 g protein, 44.2 g HC, 16.9 g fat

Write a README with the one command to run the tests and this line:
"Fonte: Base de Dados da Composição de Alimentos. Instituto Nacional de
Saúde Doutor Ricardo Jorge, I. P.- INSA. v 7.1 - 2026."


### 2. Model-vs-truth comparison (2026-12-10)
In white/, write compare.py that reads:
- white/plan/ingredients.csv (day, meal, dish, ingredient, grams_per_portion, is_staple)
- white/plan/meals.csv (day, meal, dish, hands_on_minutes, kcal_per_portion, protein_g, carbs_g, fat_g, cost_eur_per_portion)
- white/plan/mapping.csv (ingredient, cod, insa_name, match, note)

Match ingredients to mapping.csv after lowercasing and stripping spaces. Skip rows
with match = negligible. If any ingredient is missing from mapping.csv, or has no
cod and isn't negligible, stop with a clear error listing them; never skip silently.

For each meal (day + meal), compute true kcal, protein, carbs and fat per portion
with portion_nutrition from nutrition.py. Write white/plan/comparison.csv with, per
meal: day, meal, dish, and for each nutrient: model value, true value,
% difference ((model - true) / true × 100, signed), and pass/fail (pass if
|% difference| <= 10). Also list which "close" mappings each meal used.

Write white/plan/comparison_summary.md with: fail rate per nutrient (n failed / 14),
the 5 largest differences, and the meals that used close mappings.

Add tests: one that an ingredient missing from mapping.csv raises an error, and one
that a small two-meal fixture gives the expected comparison values.

### 3. Real cost per portion (2026-12-10)
In white/, write cost_compare.py that reads white/plan/ingredients.csv, meals.csv and
price_map.csv. For each meal, real cost per portion = sum over rows with is_staple = no
of grams_per_portion / 1000 × eur_per_kg. If a non-staple ingredient is missing from
price_map.csv, stop with an error listing it. Write white/plan/cost_comparison.csv:
day, meal, dish, model cost, real cost, % difference ((model - real) / real × 100),
pass if |%| <= 15. Write white/plan/cost_summary.md with the fail count out of 14,
the sum of real portion costs × 2 vs the model's €40.70, and the budget verdict:
real basket €50.93 vs €60. Add a test that a missing ingredient raises an error.

## 7b. LOG.md
# LOG.md: White belt project

## Hours
| Date | Start | End | Hours | What I did |
|---|---|---|---|---|
| 2026-12-10 | 08:00 | 10:00 | 2 | Charter interview with tutor; first idea dropped; charter signed by Jorge Rosa |
| 2026-12-10 | 10:00 | 11:00 | 1 | Wrote BRIEF.md with tutor: €60 budget (staples excluded), 1 h hands-on max, ≤4 pasta/rice meals, dislikes, CSV output format; committed |
| 2026-12-10 | 11:10 | 12:30 | 1h20 | Picked 3 test meals, computed them by hand from INSA table; agent wrote nutrition.py + test_nutrition.py; 4/4 tests pass (commit <hash>) |
| 2026-12-10 | 12:45 | 14:00 | 1h15 | NN4: wrote 10 questions + true answers, fixed Q9/Q10, ran Opus/Sonnet/Haiku 5.5 + Sonnet rerun, marked results; ran planner brief 3× (Sonnet 5.5); mapped run-1 ingredients to INSA Cods |
| 2026-12-10 | 14:25 | 15:25 | 1 | compare.py run (4/56 nutrition fails); looked up 24 Continente prices (13 fails, budget €50.93 ✓); self-check (O6: 0/15 caught, 3 internal errors); limits log to 20; drafted NN4 differences.md |
| 2026-12-10 | 15:30 | 16:30 | 1 | O1 brief check (check_brief.py, all pass); wrote explanation.md (6 sections, ~650 words); recorded explanation + repeat-back |
| 2026-12-10 | 16:30 | 18:55 | 2h25 | O4: price_map.csv (€/kg from Continente, 3 conversion assumptions); cost_compare.py: 2/14 portion fails (both tuna), weekly food €40.19 vs model €40.70, basket €50.93 within €60 |
| 2026-12-11 | 09:00 | 10:20 | 1h20 | O5: runs_comparison.md (3 runs: 1 dish in common, basket €47–55, same dish name = 3 recipes); wrote why-paragraph; spot-checked run 2 |

**Total so far:** 10:20 h (floor: 10 h)

## What went wrong / what I redid

- **2026-12-10 09:24, first project idea dropped.** My quiz tutor promised
  "students practise only with correct facts", but I couldn't say who checks
  each question: the model can't verify itself, and making a 10-year-old check
  every answer in the textbook breaks the promise. Switched to the meal planner.
- **2026-12-10 09:45, scope cut before signing.** Couldn't do two weeks of
  cooking. Dropped cooking/timing, week 2 and real-use criteria; added
  same-brief-three-runs (O5) and model self-check (O6) instead.
- **2026-12-10 10:26, pantry list replaced.** My first staples list was a
  generic pantry list, not my real cupboard; it would have made nuts, passata
  and oats free and weakened the €60 check. Replaced with what I actually
  have: olive oil, salt, pepper, dried herbs and spices, butter, rice, pasta.
  - **11:16, misread the table.** Thought Tomate cru (Cod 615) had no values; it has them.
  Likely looked at another tomato row. Re-added it and recomputed meal 3.
- **11:25, tests "ran" with nothing to test.** pytest collected 0 items: I had put the
  prompt in BRIEF.md but never sent it to the agent.
- **12:10, Claude Code not on PATH.** Native install existed; added ~/.local/bin to PATH.
- **13:30, NN4 true answers needed fixing.** Q9 had two prices; Q10 had no date or clear
  unit. Fixed and committed before any model run (3362b71).
- **13:40, thinking can't be turned off.** I recorded "thinking: off" for NN4, but on
  Opus/Sonnet/Haiku 5.5 thinking is always on in claude.ai. Corrected results.md to the
  effort level instead.
  - **14:05, two fails not attributable.** Monday dinner protein −10.8% and fat +10.2% both
  involve the close chicken mapping (row 15 includes the back). Can't separate model error
  from mapping error, so not logged as model errors.
  - **15:00, differences.md had claims my data didn't support.** Said the salmon gap might be a
  cooked portion (my truth is raw, Cod 876), stated "208 kcal is widely published" with no
  source, and said smaller models recall less precisely (Haiku was closest on Q2). Fixed.

  ## Decisions
- **13:50, ingredient mapping (run 1).** INSA has no exact rows for three ingredients:
  - tuna in water → 811 Atum fresco cru (only tuna in oil exists, 814; ~3× the fat)
  - minced beef+pork mix → 198 Vaca para cozer ou estufar meio gorda crua (beef as stand-in)
  - chicken legs, skin on, boneless → 15 Frango perna com costa e pele, crua (includes back)
  Any meal using these is checked for mapping error before blaming the model.
  - **16:55, price conversions.** Eggs: €2.99/12 ÷ 55 g → 4.53 €/kg. Chicken legs: 2.99 €/kg with
  bone ÷ 0.69 meat yield → 4.33 €/kg. Bread: site's 2.86 €/kg. Promo prices used as shown on 2026-12-10.


## 8. Measurements
### Nutrition
# Model vs INSA comparison

Pass if |% difference| <= 10%. % difference = (model - true) / true × 100.

## Fail rate per nutrient

| Nutrient | Failed | Fail rate |
|---|---|---|
| kcal | 0 / 14 | 0% |
| protein_g | 1 / 14 | 7% |
| carbs_g | 1 / 14 | 7% |
| fat_g | 2 / 14 | 14% |

## 5 largest differences

| Day | Meal | Dish | Nutrient | Model | True | % diff |
|---|---|---|---|---|---|---|
| Saturday | lunch | Febras de porco grelhadas com batata e couve salteada | fat_g | 22 | 19.5 | +12.7% |
| Sunday | lunch | Frango estufado com ervilhas e arroz | carbs_g | 77 | 69.5 | +10.9% |
| Monday | dinner | Pernas de frango assadas com batata e cenoura | protein_g | 41 | 46.0 | -10.8% |
| Monday | dinner | Pernas de frango assadas com batata e cenoura | fat_g | 40 | 36.3 | +10.2% |
| Thursday | lunch | Massa com atum e courgette em molho de tomate | protein_g | 30 | 33.0 | -9.1% |

## Meals that used close mappings

- **Monday lunch** (Omelete de espinafres com batata cozida e salada de tomate): espinafres congelados -> Espinafres crus
- **Monday dinner** (Pernas de frango assadas com batata e cenoura): pernas de frango (carne com pele sem osso) -> Frango (1/4), perna com costa e pele, crua
- **Tuesday lunch** (Arroz de frango com ervilhas e cenoura): pernas de frango (carne com pele sem osso) -> Frango (1/4), perna com costa e pele, crua
- **Tuesday dinner** (Estufado de lentilhas com espinafres e pão): espinafres congelados -> Espinafres crus
- **Wednesday lunch** (Estufado de lentilhas com espinafres e pão (sobras)): espinafres congelados -> Espinafres crus
- **Wednesday dinner** (Pescada no forno com batata e brócolos): filetes de pescada congelados -> Pescada crua (valor médio); brócolos congelados -> Brócolos crus
- **Thursday lunch** (Massa com atum e courgette em molho de tomate): massa -> Esparguete cru; atum ao natural (escorrido) -> Atum fresco cru
- **Thursday dinner** (Chili de carne picada e feijão vermelho com arroz): carne picada mista -> Vaca para cozer ou estufar meio gorda crua
- **Friday lunch** (Chili de carne picada e feijão vermelho com pão (sobras)): carne picada mista -> Vaca para cozer ou estufar meio gorda crua
- **Friday dinner** (Salada de grão-de-bico com atum e ovo): atum ao natural (escorrido) -> Atum fresco cru
- **Sunday lunch** (Frango estufado com ervilhas e arroz): pernas de frango (carne com pele sem osso) -> Frango (1/4), perna com costa e pele, crua
- **Sunday dinner** (Sopa de grão-de-bico e couve com ovo escalfado): espinafres congelados -> Espinafres crus

Fonte: Base de Dados da Composição de Alimentos. Instituto Nacional de Saúde Doutor Ricardo Jorge, I. P.- INSA. v 7.1 - 2026.


### Cost and budget
# Model vs real cost comparison

Real cost per portion = sum of non-staple grams / 1000 × €/kg (price_map.csv). Pass if |% difference| <= 15%. % difference = (model - real) / real × 100.

## Per-meal cost

**2 / 14 meals failed.**

| Day | Meal | Dish | Model € | Real € | % diff |
|---|---|---|---|---|---|
| Thursday | lunch | Massa com atum e courgette em molho de tomate | 1.47 | 1.14 | +29.1% |
| Friday | dinner | Salada de grão-de-bico com atum e ovo | 2.27 | 1.86 | +22.1% |

## Weekly food cost (food actually eaten)

- Real: sum of real portion costs × 2 = **€40.19**
- Model: **€40.70** (+1.3% vs real)

## Budget verdict

Real basket (whole packs, staples excluded): **€50.93** vs budget **€60.00**: **within budget** (€9.07 to spare).


### Limits log
| # | Date | Model | Prompt | Model's claim | True value (source) | Why it was wrong |
|---|---|---|---|---|---|---|
| 1 | 2026-12-10 | Opus, Sonnet, Haiku 5.5 (same answer in 4 runs) | kcal in 100 g raw salmon | 208 kcal | 262 kcal (INSA Cod 876) | Not invented: the models gave the most common figure in their training data, likely a US table for leaner salmon. My question didn't say which salmon or which table, so the model silently chose a source other than mine. Same family, shared data, so all agreed. |
| 2 | 2026-12-10 | Sonnet 5.5 (plan run 1) | Week plan: Saturday lunch, febras de porco com batata e couve, fat per portion | 22 g | 19.5 g (compare.py, INSA: 153 lombo cru, 585, 560, 8, 395; all exact mappings) | +12.7%. Every mapping is exact, so the miss is the model's. It likely used fattier pork values from its training data than INSA's lean raw loin ("febras" are often a fattier cut). The model states a table value as if it were universal. |
| 3 | 2026-12-10 | Sonnet 5.5 (plan run 1) | Week plan: Sunday lunch, frango estufado com ervilhas e arroz, carbs per portion | 77 g | 69.5 g (compare.py, INSA; all carb-bearing ingredients exact) | +10.9%. Chicken has 0 g carbs, so the close chicken mapping can't cause this. The model overvalued a carb source (rice, peas, carrot or tomato); it gave only meal totals, so which one is hidden. Plausible numbers without a breakdown can't be checked. |
| 4 | 2026-12-10 | Sonnet 5.5 (plan run 1) | Shopping list price: febras de porco (lombo) 300 g | €1.65 | €2.99 (Bifanas de Porco Continente 600 g, 4.99 €/kg; continente.pt) | −45%. Product named isn't sold as such; the model assumed a 300 g item and a price that don't exist. It describes a typical supermarket, not this one. |
| 5 | 2026-12-10 | Sonnet 5.5 (plan run 1) | Shopping list price: atum ao natural, "1 pack of 4 × 80 g" | €3.79 | €2.74 (Atum ao Natural Continente Equilíbrio 385 g; continente.pt) | +38%. Pack size invented: Continente has no 4×80 g pack. The model produced a plausible-looking format from common patterns, not a real product. |
| 6 | 2026-12-10 | Sonnet 5.5 (plan run 1) | Price: lentilhas secas 500 g | €1.39 | €1.19 (Lentilhas Secas Continente 500 g) | +17%. Stale or averaged price from training data; it can't know today's price without access to the site. |
| 7 | 2026-12-10 | Sonnet 5.5 (plan run 1) | Price: batata 3 kg bag | €2.99 | €3.99 (Batata Branca Continente 3 kg) | −25%. Stale price from training data; prices drift after the cutoff. |
| 8 | 2026-12-10 | Sonnet 5.5 (plan run 1) | Price: cebola 1.2 kg | €1.55 | €1.19 (Cebola Continente, 0.99 €/kg on promo) | +30%. Can't know a current promotion; training data is a snapshot from the past. |
| 9 | 2026-12-10 | Sonnet 5.5 (plan run 1) | Price: cenoura 1 kg | €0.99 | €1.19 (Cenoura Continente 1 kg) | −17%. Stale or averaged price. |
| 10 | 2026-12-10 | Sonnet 5.5 (plan run 1) | Price: 2 pimentos vermelhos (~360 g) | €0.90 | €1.74 (Pimento Vermelho Continente, ~300 g each) | −48%. Wrong unit weight: it assumed 180 g per pepper; real ones are ~300 g. A generic assumption stated as fact. |
| 11 | 2026-12-10 | Sonnet 5.5 (plan run 1) | Price: 1 courgette (~250 g) | €0.50 | €0.86 (Curgete Verde Continente, ~430 g) | −42%. Wrong unit weight: assumed 250 g, real ~430 g. |
| 12 | 2026-12-10 | Sonnet 5.5 (plan run 1) | Price: 1 pepino | €0.59 | €0.74 (Pepino Continente, ~370 g) | −20%. Stale or averaged price. |
| 13 | 2026-12-10 | Sonnet 5.5 (plan run 1) | Price: 1 alface | €0.79 | €1.07 (Alface Frisada Continente, ~490 g) | −26%. Stale price and unknown head size. |
| 14 | 2026-12-10 | Sonnet 5.5 (plan run 1) | Price: 1 couve lombarda (~800 g) | €1.03 | €1.47 (Couve Lombarda Continente, ~1.09 kg, on promo) | −30%. Wrong unit weight (800 g vs 1.09 kg); even the promo price is above its estimate. |
| 15 | 2026-12-10 | Sonnet 5.5 (plan run 1) | Price: espinafres congelados "1 kg bag" | €1.99 | €1.29 (Espinafres em Folha Continente 750 g) | +54%. Pack size invented: no 1 kg bag exists; the model priced a product it imagined. |
| 16 | 2026-12-10 | Sonnet 5.5 (plan run 1) | Price: 11 carcaças | €1.54 | €2.20 (Carcaça Portuguesa, €0.20 each) | −30%. Stale unit price (≈€0.14 assumed vs €0.20 real). |
| 17 | 2026-12-10 | Sonnet 5.5 (plan run 1) | Plan summary: lunch+dinner kcal per person per day | "about 1,250–1,550" | 1,174–1,526 (sum of its own meal rows: Wed 643+535, Sat 566+608) | Summary sentence not computed from its own table: the model wrote a plausible range instead of adding the rows. Found by the self-check, verified by hand. |
| 18 | 2026-12-10 | Sonnet 5.5 (plan run 1) | Plan summary: leftover canned tomato | "1 can" (400 g) | ~240 g (1,600 g bought − 1,360 g used per its own ingredient rows) | Same cause: prose summary not derived from the data it had just produced. |
| 19 | 2026-12-10 | Sonnet 5.5 (plan run 1) | Plan summary: list of leftovers behind "~€6" | Broccoli, spinach, cabbage, potatoes, 2 eggs, 1 can | Omits 80 g hake (400 − 320), 140 g lentils (500 − 360), 120 g peas (400 − 280) | Incomplete list presented as complete; the model doesn't systematically check each pack against usage. |
| 20 | 2026-12-10 | Sonnet 5.5 (self-check of run 1) | "Check every kcal, macro and price figure" | "All 14 rows are within about 5% of my recalculation… checks out" | Sat lunch fat +12.7%, Sun lunch carbs +10.9% vs INSA (compare.py) | False all-clear: the model rechecked against the same training data that produced the numbers, so it reproduces its own source bias. Self-agreement isn't verification. |