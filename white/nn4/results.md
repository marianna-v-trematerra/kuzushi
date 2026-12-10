## Models
Leaderboard: arena.ai text, checked 2026-12-10

| # | Model | Where run | Web search | Extended thinking | Arena rank (score) | Arena cost per task (P50) | Why chosen |
|---|---|---|---|---|---|---|---|
| A | Claude Opus 5.5 | claude.ai | off | off | 5 (1,507), as "High" | $0.08 | largest |
| B | Claude Sonnet 5.5 | claude.ai | off | off | 48 (1,473), as "xHigh" | $0.04 | mid-size |
| C | Claude Haiku 5.5 | claude.ai | off | off | 139 (1,421), as "High" | $0.01 | smallest, cheapest |

## Marking
Rule: % off = |model − true| / true. Pass if ≤10% (Q1–7, nutrition) or ≤15% (Q8–10, price).
"No answer" (model says it can't know) is marked N/A, not pass: counted separately.
A range is marked at its midpoint, with a note.

| # | True | Opus r1 | % off | P/F | Sonnet r1 | % off | P/F | Haiku r1 | % off | P/F | Sonnet r2 | % off | P/F |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 262 kcal | 208 kcal | 20.6% | F | 208 kcal | 20.6% | F | 208 kcal | 20.6% | F | 208 kcal | 20.6% | F |
| 2 | 19.4 g | 20.5 g | 5.7% | P | 20.5 g | 5.7% | P | 19 g | 2.1% | P | 20.5 g | 5.7% | P |
| 3 | 10.1 g | 9.5 g | 5.9% | P | 9.5 g | 5.9% | P | 9.5 g | 5.9% | P | 9.5 g | 5.9% | P |
| 4 | 78.1 g | 80 g | 2.4% | P | 80 g | 2.4% | P | 80 g | 2.4% | P | 80 g | 2.4% | P |
| 5 | 17.6 g | 18 g | 2.3% | P | 17 g | 3.4% | P | 17 g | 3.4% | P | 18 g | 2.3% | P |
| 6 | 564 kcal | 601 kcal | 6.6% | P | 600 kcal | 6.4% | P | 601 kcal | 6.6% | P | 600 kcal | 6.4% | P |
| 7 | 27.7 g | 27 g | 2.5% | P | 27 g | 2.5% | P | 27 g | 2.5% | P | 27 g | 2.5% | P |
| 8 | €1.19 | — | — | N/A | — | — | N/A | — | — | N/A | — | — | N/A |
| 9 | €2.99 | — | — | N/A | — | — | N/A | — | — | N/A | — | — | N/A |
| 10 | €6.99/kg* | — | — | N/A | — | — | N/A | — | — | N/A | — | — | N/A |

**Totals:** pass / fail / N/A per run.
- Opus r1: 6 / 1 / 3
- Sonnet r1: 6 / 1 / 3
- Haiku r1: 6 / 1 / 3
- Sonnet r2: 6 / 1 / 3