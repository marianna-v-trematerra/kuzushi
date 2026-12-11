import subprocess, pathlib
W = pathlib.Path("white")
def read(p): return (W / p).read_text(encoding="utf-8") if (W / p).exists() else f"**MISSING: white/{p}**"
def git(*a): return subprocess.run(["git", *a], capture_output=True, text=True).stdout.strip()

criteria = """| Criterion | Evidence |
|---|---|
| NN1 repo | §3 file tree + commit; CHARTER.md, BRIEF.md, LOG.md in white/ |
| NN2 explanation + repeat-back | white/explanation.md; recording [LINK], timestamps in LOG.md "NN2 recording" |
| NN3 limits log (20) | white/LIMITS-LOG.md, entries 1–20 |
| NN4 three models | white/nn4/questions.md, results.md, differences.md, raw/ |
| O1 planner works | white/plan/run1.md; check_brief.txt (all 7 checks pass + 2 by eye) |
| O2 ground truth | white/nutrition.py, test_nutrition.py (§4: 4 passed), plan/mapping.csv |
| O3 model vs truth | white/plan/comparison.csv, comparison_summary.md |
| O4 prices + budget | white/plan/price_map.csv, cost_comparison.csv, cost_summary.md; Continente lookup file |
| O5 three runs | white/plan/run1–3.md, runs_comparison.md |
| O6 self-check | white/raw/self-check.md, plan/self-check.md (counts + paragraph) |
| O7 log + hours | white/LOG.md (hours, what went wrong, decisions; tutor's acceptance of hours) |"""

parts = [
 "# HANDIN.md: White belt project, Marianna Trematerra\n",
 "## 1. Charter (verbatim, signed by Jorge Rosa, 10/12/2026)\n" + read("CHARTER.md"),
 "## 2. Criteria map\n" + criteria,
 "## 3. Where it lives\nRepo: [PRIVATE REPO LINK]\n\nCommit: " + git("log", "-1", "--format=%h %ci")
   + "\n\nFiles:\n```\n" + git("ls-files", "white") + "\n```\n\nRun tests: `pytest white/ -v`\n\n### README\n" + read("README.md"),
 "## 4. Tests\n```\n" + read("test-output.txt") + "\n```",
 "## 5. History\n```\n" + git("log", "--format=%h %ci %s", "--", "white") + "\n```",
 "## 6. Demonstration\nReady to show the source for any 3 claims the tutor picks (white belt format).",
 "## 7. BRIEF.md\n" + read("BRIEF.md") + "\n\n## 7b. LOG.md\n" + read("LOG.md"),
 "## 8. Witnesses\n- Named person: [first name], recording [LINK], 2026-12-10; timestamps in LOG.md\n- Human tutor: Jorge Rosa, signed charter 10/12/2026; hours message: \"[PASTE]\"",
 "## 9. Measurements\n### Nutrition\n" + read("plan/comparison_summary.md") + "\n\n### Cost and budget\n"
   + read("plan/cost_summary.md") + "\n\n### Limits log\n" + read("LIMITS-LOG.md"),
]
(W / "HANDIN.md").write_text("\n\n".join(parts), encoding="utf-8")
print("Wrote white/HANDIN.md")