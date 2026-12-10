# LOG.md: White belt project

## Hours
| Date | Start | End | Hours | What I did |
|---|---|---|---|---|
| 2026-12-10 | 09:00 | 10:00 | 1 | Charter interview with tutor; first idea dropped; charter signed by Jorge Rosa |
| 2026-12-10 | 10:00 | 11:00 | 1 | Wrote BRIEF.md with tutor: €60 budget (staples excluded), 1 h hands-on max, ≤4 pasta/rice meals, dislikes, CSV output format; committed |
| 2026-12-10 | 11:10 | 12:30 | 1h20 | Picked 3 test meals, computed them by hand from INSA table; agent wrote nutrition.py + test_nutrition.py; 4/4 tests pass (commit <hash>) |

**Total so far:** 3:20 h (floor: 10 h)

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

## What I still don't understand