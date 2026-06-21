# Project 3 Planning: TakeMeter

## Community

**Question:**
What community did you choose and why? Why is this community a good fit for a classification task — what makes the discourse varied enough to be interesting?

**Answer:**
I chose the Valorant Competitive Reddit as my community because it is a community that I am happy to be a part of. I think this community is a good fit for the classification because discussion of the game ranges wildly. You can be on the subreddit and be surrounded by people flaming a certain team that doesn't do well internationally, while simultaneously reading about the evolution of tactics throughout the games lifespan.

## Labels

### `Analysis`

Analysis is an objecive, evidence-based breakdown where the commenter uses examples from the past to support their claim.

**Key signal:** The commenter references games, series', or events from the past to reason through their claim.

**Examples:** Comments that include numbers (that aren't egregious) or reference stats to back up a claim. For example, "While G2 has won the Americas league three times, it is easy to doubt them on the internationally stage since they find ways to throw games that on paper they should win." or "If we are looking solely at accolades, Ethan is one of the best players of all time. He is the only player to have won champs twice."

### `hot_take`

A deliberate, highly opinionated, and often provocative commentary, intentionally designed to spark debate.

**Key signal:** A claim followed by little to no evidence to back it up.

**Examples:** Comments praising or degrading players/teams with no evidence. Claims with no evidence in general, or claims made to incite imflammatory comments. For example "Demon1 is the GOAT" or "Champs 2025 was the most anti-climactic event ever!"

### `reaction`

A purely emotional outburst to an in-game event that contains no claim — not even a positive or comparative one. The moment the commenter asserts something to be true (e.g. better, worse, best, worst), the comment tips to `hot_take`.

**Key signal:** The commenter expresses how they feel about what just happened, nothing more. Ask: _"Is this person asserting something to be true, or just expressing emotion?"_ If the former, it is not a reaction.

**Examples:** "The round 10 A-site execute was amazing!" or "What an amazing ace from Jinggg on Split!" or "I can't believe they just won that!"

**Not a reaction:** "That ace proved Jinggg is the best Raze in the world" — the evaluative claim tips this to `hot_take` regardless of the emotional framing around it.

## Valid Labels (for reference)

```
analysis
hot_take
reaction
```

## Hard edge cases

**What type of post will be genuinely ambiguous between two labels?**
I believe some reactions will also be hot takes. For example, if someone has a good game, it isn't unheard of for a commenter to post something along the lines of, "Jinggg is the best Raze player of all time!" While that is debatable (which could also fall under analysis since it isn't an inflammatory remark given his history on the agent), since it has no evidence to back it up, it shouldn't be considered analysis. And since it claims something to be true, it would make it a Hot take instead of a reaction.

**How will you handle it when you encounter it during annotation?**
If a comment makes a claim based on a current/previous event without any evidence attached to it, while it can be a reaction to what happened, it should be labeled a hot_take. This applies even to positive or non-inflammatory claims (e.g. "best economy I've seen all year"). Reactions must be purely emotional — no assertions about quality, ranking, or comparison.

## Data collection plan

**Where will you collect examples? How many per label?**
I am collecting my examples from Reddit. I scoured the Valorant Competitive Subreddit for a few different types of threads. Post-match threads usually have reactions/hot takes, while discussion threads have more room to get analysis.

**What will you do if a label is underrepresented after 200 examples?**
I think discussion based threads usually have less representation since comments in there usually need to offer evidence or a train of thought when commenting, so I had to find a handful of those for Training and Testing. The combination of multiple reddit threads will make it so that no label is underrepresented.

## Evaluation Metrics

**Which metrics will you use to evaluate your model and why are those the right ones for this specific task? (Accuracy alone is not enough — explain what else you need and why.)**
On top of accuracy, we will also need per-class accuracy. For a quick reference, accuracy is the fraction of predictions that exactly match the ground truth. Per-class accuracy is accuracy broken down by each label. Both are needed because a model could technically be accurate when predicting one type of label, but if it isn't good at predicting all the labes you've set up, then your model isn't doing it's job.

## Definition of Success

**What performance would make this classifier genuinely useful?**
Anything above 80 percent I think would make this classifier genuinely useful.

**What would you accept as "good enough" for deployment in a real community tool?**
I am really scared that reactions and hot_takes will be mixed up because they can overlap. Because of this, I'd be happy with a classifier that gets above a 70 percent accuracy rating. I would also be happy if both reaction and hot_take got similar per-class accuracy scores.

## AI Tool Plan

**Label Stress Testing**
Give the AI your label definitions and edge case description, and ask it to generate 5–10 posts that sit at the boundary between two labels. If it produces posts you can't classify cleanly, your definitions need tightening — do that now, before you annotate 200 examples.

## Example 5-10 posts that sit at the boundary below, and their classification\*\*

Here are 10 comments with labels applied using your definitions and edge case rule:

### reaction / hot_take boundary

**1. "That round 25 clutch from aspas just confirmed what I already knew — he's the best player to ever touch this game, no debate."**

Triggered by a specific event (reaction) but makes an unsupported superlative claim (hot_take)

Label: hot_take — Per your edge case rule: a claim made in response to an event with no evidence still tips to hot_take. "Best player ever" is unsupported.

**2. "Sentinels just eliminated Loud and I genuinely think this is the series that proves TenZ is back for good. The old TenZ is finally here."**

Reacts to a match result, but "TenZ is back for good" is an evidence-free claim

Label: hot_take — The match result is the trigger, but the actual content is a claim about TenZ's trajectory with zero stats or reasoning to back it up.

**3. "I cannot believe PRX lost that map. They literally choked harder than any team I've ever seen at Champions. Worst mental in VCT history."**

Emotional outburst about a specific event, but "worst mental in VCT history" is a hot take without evidence

Label: hot_take — The first sentence is a reaction, but the sweeping "worst mental in VCT history" claim tips the whole comment. The claim dominates the content.

**4. "Watching Demon1 on that Haven half made me realize he's a more complete player than yay ever was."**

Sparked by a live event, but it's a direct player comparison claim with zero stats or evidence

Label: hot_take — Reaction trigger, but "more complete player than yay" is a direct comparative claim with nothing to support it.

### analysis / hot_take boundary

**5. "NRG has gone 0-3 in every international bracket they've entered. At some point you have to stop calling it bad luck and admit they mentally can't close out."**

References a real pattern (bordering analysis) but the "mentally can't close out" conclusion is unsupported conjecture

Label: hot_take — The 0-3 stat is real evidence, but the leap to "mental issues" isn't supported by that stat alone. The conclusion outpaces what the evidence actually proves.

**6. "EDG went 9-1 on Ascent across the entire VCT China split, so they're obviously the best map team in the world. No one is touching them on that map."**

Cites a stat (analysis signal) but the conclusion ("no one is touching them") outpaces the evidence

Label: hot_take — A single map stat from a regional split is not sufficient evidence to crown a world title. The structure looks like analysis but the reasoning doesn't hold.

**7. "Every time Fnatic has lost a series this year, their initiator was losing the information game. It's clear their comms are broken."**

Identifies a repeated pattern from past matches (analysis-flavored), but "comms are broken" is pure speculation

Label: hot_take — Pattern-matching across past series gives it an analysis feel, but "comms are broken" is an unverifiable internal claim that no observable evidence could actually prove.

### analysis / reaction boundary

**8. "I'm shaking right now, but you have to appreciate how Zekken's positioning on B-main completely neutralized their entire attack. That's literally textbook pro play."**

Emotionally expressed ("I'm shaking"), but provides a specific, reasoned tactical observation

Label: analysis — The emotional framing is surface-level. The actual substance is a specific, reasoned tactical breakdown of positioning and its effect. The core of the comment is evidence-based.

**9. "That comeback was insane to watch — Loud's economy management in those last three rounds was genuinely some of the smartest I've seen all year at Masters."**

Expresses excitement about the moment (reaction) while offering a specific analytical point about economy

Label: hot_take — "Some of the smartest I've seen all year at Masters" is a comparative claim with no evidence. Per the revised reaction definition, any evaluative or comparative assertion tips the comment to hot_take.

**10. "I've been screaming at my screen this whole series, but honestly T1's map picks have been perfect — they clearly studied how Sentinels play post-plant and exploited it every round."**

Emotional framing wrapped around a tactical observation with a causal claim

Label: analysis — Despite the emotional wrapper, the commenter makes a specific causal argument: T1's map picks were deliberate and targeted a known Sentinels tendency (post-plant behavior). That's a reasoned claim rooted in observed in-game evidence.

Pattern to note: Comments 1–7 all land on hot_take despite having reaction triggers or surface-level stats. The deciding factor every time is whether the reasoning chain actually holds — a stat that doesn't support the conclusion is just decoration, not evidence.

**Annotation assistance:**
Decide whether you'll use an LLM to pre-label a batch of examples before reviewing them yourself. If yes, note which tool you'll use and how you'll track which examples were pre-labeled (for disclosure in your AI usage section).

I will use claude to pre-label my training comments before going through them myself.

**Failure analysis:**
Plan to give your list of wrong predictions to an AI tool and ask it to identify patterns before you write up your evaluation. Note what you'll look for and how you'll verify the patterns yourself.

Given the list of comments from above, I found one that Claude had trouble identifying correctly. I used this example to clear up more of the hot-take/reaction edge case since both types of comments bleed into each other.

## After Baseline hypothesis

**where did the baseline struggle? Are there specific labels it consistently confuses? Write down your hypothesis — you'll test it after fine-tuning.**
The baseline struggled the most with analysis(.63) compared to reaction(.77) and hot_take(.72). Part of me wonders if it was because of the example I gave. I didn't add any numbers to the example but did include an example that is true, which makes me wonder if the lack of concrete information was enough to skew the precision of analysis.
