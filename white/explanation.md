**1. How it's trained**

A model like Claude starts by reading an enormous amount of text: books, websites, articles. Its only task is to guess the next word, again and again, billions of times. Each time it guesses wrong, its internal numbers are nudged slightly so the next guess is a bit better. That's all "learning" means here: adjusting numbers until the predictions improve. It doesn't store a database of facts. It stores patterns, like which words tend to follow which, and which numbers tend to appear next to "salmon" and "kcal." Later training teaches it to be helpful and follow instructions, but the core is still those patterns.

**2. What it does when you ask**

When you type a question, the model doesn't look anything up. It calculates how likely each possible next word is, picks one, adds it to the text, and repeats. Word by word, the answer appears. There's a bit of randomness in each pick. That's why the same short factual question gave me the same answer twice, while three requests for a meal plan gave three completely different weeks.

**3. Why "just predicting the next word" is true and misleading**

It's true: that is literally the mechanism. But it's misleading in two directions. First, it undersells the model. To predict the next word well across millions of topics, it had to pick up grammar, reasoning and a huge amount of knowledge. Saying it "just predicts words" is like saying a chess champion "just moves pieces." Second, it hides the real catch. The model predicts what sounds right, not what is right. Those usually match, but not always.

**4. Why it invents facts**

Because a plausible answer and a true answer feel exactly the same from the inside. Three examples from my project:

- **Salmon:** Every model said 208 kcal. My INSA table says 262. The 208 is likely from a different reference table, but the model never said which source it used. It picked one silently.
- **Tuna:** My planner listed a pack of 4 × 80 g tuna with a price. Nobody checked that pack exists. It sounds like a real supermarket product, and that's enough for the model to write it.
- **Tomatoes:** The planner said I'd have "1 can" of tomatoes left over. Its own table showed I'd use 1,360 g of the 1,600 g bought, which leaves 240 g, about half a can. The sentence wasn't calculated from the table. It was written the way leftover notes usually sound.

**5. Why checking it with itself doesn't work**

The obvious fix is to ask the model to check its own work. I tried it. It caught 0 of the 15 errors. That makes sense: the checker has the same memory, the same patterns and the same blind spots as the writer. If both remember the same wrong number, they agree, and the agreement looks like confirmation. A self-check can tell you whether the numbers are consistent with each other. It can't tell you whether they're true.

**6. What to do instead**

Use something independent. For nutrition, an official table like INSA. For prices, the shop's own website. For arithmetic, a calculator or a spreadsheet, not the model's memory. That's the whole idea behind my planner. The AI does what it's good at, which is choosing meals, balancing variety and writing clearly. The numbers come from real data. The model is a good assistant, but it isn't a source of truth.