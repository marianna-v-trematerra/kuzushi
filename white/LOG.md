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

## What I still don't understand