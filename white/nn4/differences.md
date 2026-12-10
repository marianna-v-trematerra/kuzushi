# NN4: Where three Claude models differed, and why

## 1. What I tested
Opus 5.5, Sonnet 5.5 and Haiku 5.5 on claude.ai: same 10 questions, web search off, default effort (thinking always on), fresh chats, memory off. Sonnet was run twice.

## 2. They mostly agreed, even when wrong

**Evidence:** Q1 salmon was 208 kcal in all 4 runs (truth 262). Q3, Q4, Q6 and Q7 were identical across models.

**Why:** All three come from the same vendor and learned from largely the same text, so they recall the same "standard" numbers. Model size changes how well a model reasons, not which number it was taught. A number that's common in its training text wins in every model.

Check: My truth is INSA Cod 876, Salmão cru, which is raw salmon, so cooking doesn't explain the gap. The real ambiguity is which salmon and which table. INSA's sample is fattier, and the models' 208 kcal is likely from a different reference table.

## 3. Where they did differ

**Evidence:** Q2 chickpeas: Haiku 19 g vs Opus/Sonnet 20.5 g (truth 19.4). Q5 hake: Opus 18 g vs Sonnet/Haiku 17 g (truth 17.6). All within 10%.

**Why:** Differences appear where the training text doesn't agree on one value. Chickpeas and hake have many published figures: raw vs cooked vs canned, total vs available carbs, different national tables, different rounding. Each model settles on a slightly different one. Where one value dominates the text, all models give it. Where several compete, which one wins varies by model.

Finding: Size didn't predict accuracy. The smallest model, Haiku, was closest on Q2, and the largest, Opus, was closest on Q5.

## 4. A shared bias, not random noise
**Evidence:** Q6 was ~600 kcal in all models vs 564 true (+6.5%, all pass).

**Why:** When every model is off in the same direction, the error is systematic. It most likely comes from a shared source or a shared assumption, such as raw vs cooked or how much oil is counted. Random noise would scatter above and below the truth. This means that agreement between models isn't confirmation, and asking more models or averaging them won't fix it. Only an independent source catches it.

## 5. Prices: all refused
**Evidence:** Q8–10 were N/A in all runs. But in the planner, the same model gave 24 prices when asked to "estimate."

**Why:** The difference is the wording, not the knowledge. A direct question about the current price, with search off, asks for a fact the model knows it can't verify, so it declines. "Estimate" gives explicit permission to approximate and labels the result as a guess, so it answers. The underlying knowledge is the same either way: rough, dated typical prices. Neither answer is a real price.

## 6. Run 1 vs run 2 (Sonnet)
**Evidence:** The two runs gave identical answers. But the three planner runs gave three completely different weeks.

**Why:** Both are sampled, but the number of good answers differs. A short factual question has one answer that's far more likely than any other, so sampling picks it almost every time. A meal plan has thousands of equally reasonable answers. A small difference early on (a different first dish) changes everything that follows, so the outputs drift apart.

## 7. The leaderboard vs my test
**Evidence:** Opus ranks 5th and Haiku 139th; Arena cost per task is $0.08 vs $0.01. All models scored the same on my 10 questions.

**Why:** Arena ranks models by people's votes between two answers to all kinds of open-ended prompts. It rewards reasoning, writing, coding and style, not recalling a nutrition number. On my test, the limit is the shared training data, not the model's capability, so the bigger model has no advantage.

**Pick:** For recalling standard figures, Haiku: same accuracy at about 1/8 of the cost. Either way, turn search on or check against a database, since the models share the same errors. For multi-constraint planning, a larger model might do better, but this test didn't measure that.

## 8. Limits of this test
- One vendor, so shared training data makes agreement likely from the start.
- Only 10 questions, and mostly one run per model (only Sonnet was repeated).
- Thinking not adjustable; effort may differ from the leaderboard's settings.
- Results depend on which reference table I used as "truth" and which sample of a food it describes, such as INSA's fattier salmon.