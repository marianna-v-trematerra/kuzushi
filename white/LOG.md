# LOG.md: White belt project

## Hours
| Date | Start | End | Hours | What I did |
|---|---|---|---|---|
| 2026-12-10 | 09:00 | 10:00 | 1 | Charter interview with tutor; first idea dropped; charter signed by Jorge Rosa |
| 2026-12-10 | 10:00 | 11:00 | 1 | Wrote BRIEF.md with tutor: €60 budget (staples excluded), 1 h hands-on max, ≤4 pasta/rice meals, dislikes, CSV output format; committed |
| 2026-12-10 | 11:10 | 12:30 | 1h20 | Picked 3 test meals, computed them by hand from INSA table; agent wrote nutrition.py + test_nutrition.py; 4/4 tests pass (commit <hash>) |
| 2026-12-10 | 12:45 | 14:00 | 1h15 | NN4: wrote 10 questions + true answers, fixed Q9/Q10, ran Opus/Sonnet/Haiku 5.5 + Sonnet rerun, marked results; ran planner brief 3× (Sonnet 5.5); mapped run-1 ingredients to INSA Cods |

**Total so far:** 4:35 h (floor: 10 h)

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

  ## Decisions
- **13:50, ingredient mapping (run 1).** INSA has no exact rows for three ingredients:
  - tuna in water → 811 Atum fresco cru (only tuna in oil exists, 814; ~3× the fat)
  - minced beef+pork mix → 198 Vaca para cozer ou estufar meio gorda crua (beef as stand-in)
  - chicken legs, skin on, boneless → 15 Frango perna com costa e pele, crua (includes back)
  Any meal using these is checked for mapping error before blaming the model.

## What I still don't understand